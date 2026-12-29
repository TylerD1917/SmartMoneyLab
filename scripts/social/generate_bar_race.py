"""Reel "bar chart race" verticale 1080x1920: classifica di rendimenti da inizio
anno che corre giorno per giorno.

Input: CSV con indice di data e una colonna per asset (rendimento cumulato,
0.10 = +10%), CSV asset con colonne nome, categoria.
Il rendering e' diviso in blocchi di frame che girano in processi paralleli,
ognuno scrive un segmento MP4; alla fine i segmenti vengono uniti.

Uso:
  python scripts/social/generate_bar_race.py --dati social/fine-anno-2026/ytd_giornaliero_eur.csv \
      --asset social/fine-anno-2026/asset.csv --out social/fine-anno-2026/reel_classifica_2026.mp4 \
      --titolo "2026: chi ha vinto e chi ha perso" \
      --sottotitolo "Rendimento da inizio anno, in euro" --nota "..." [--solo-frame 900]
"""
import argparse
import os
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

W, H, DPI, FPS = 1080, 1920, 100, 60
BG = "#1e40af"
FG = "#ffffff"
WM = "#dbeafe"
COL_TOP, COL_POS, COL_NEG, COL_ULT = "#15803d", "#86efac", "#fca5a5", "#ef4444"
N_TOP, N_ULT = 3, 3
CAT_COL = {"azioni": "#fbbf24", "settori": "#86efac", "materie": "#fda4af", "crypto": "#c4b5fd"}
CAT_LAB = {"azioni": "Indici azionari", "settori": "Settori e fattori", "materie": "Materie prime", "crypto": "Cripto"}
MESI = ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio", "agosto",
        "settembre", "ottobre", "novembre", "dicembre"]

INTRO_S, CORSA_S, OUTRO_S = 0.8, 30.0, 4.0


def pct(v):
    s = f"{v * 100:+.1f}%".replace(".", ",")
    return s.replace("-", "\u2212")


def prepara(dati, asset, settimanale=True):
    df = pd.read_csv(dati, index_col=0, parse_dates=True)
    a = pd.read_csv(asset)
    df = df[a.nome.tolist()].ffill()
    if settimanale:
        ultimo = df.index[-1]
        df = df.resample("W-FRI").last()
        df.index = df.index.where(df.index <= ultimo, ultimo)   # l'ultima settimana finisce all'ultimo dato
    zero = pd.DataFrame(0.0, index=[df.index[0] - pd.Timedelta(days=1)], columns=df.columns)
    df = pd.concat([zero, df]).ffill().fillna(0.0)
    n_int, n_cor, n_out = int(INTRO_S * FPS), int(CORSA_S * FPS), int(OUTRO_S * FPS)
    tot = n_int + n_cor + n_out
    # posizione temporale (indice frazionario sulle righe) per ogni frame
    t = np.concatenate([np.zeros(n_int), np.linspace(0, len(df) - 1, n_cor), np.full(n_out, len(df) - 1)])
    V = df.to_numpy()
    i0 = np.floor(t).astype(int)
    i1 = np.minimum(i0 + 1, len(df) - 1)
    f_lin = (t - i0)[:, None]
    f = 0.5 - 0.5 * np.cos(np.pi * f_lin)          # rallenta all'inizio e alla fine di ogni passo
    # le posizioni si spostano nel primo 55% del passo e poi restano ferme:
    # la classifica resta leggibile per meta' del tempo di ogni settimana
    fy = np.clip(f_lin / 0.55, 0, 1)
    fy = 0.5 - 0.5 * np.cos(np.pi * fy)
    vals = V[i0] * (1 - fy) + V[i1] * fy          # valori e posizioni si muovono insieme
    # rango obiettivo e posizione verticale smussata (0 = in cima)
    # rango calcolato solo sui punti settimanali; tra un punto e l'altro la
    # posizione scorre con la stessa curva morbida dei valori. Cosi' ogni
    # sorpasso avviene una volta sola e dura un intero passo (~0,6 s), invece
    # di oscillare avanti e indietro tra asset quasi appaiati.
    R = np.argsort(np.argsort(-V, axis=1), axis=1).astype(float)
    y = R[i0] * (1 - fy) + R[i1] * fy
    rank = np.where(fy >= 0.5, R[i1], R[i0])          # per i colori: posizione "di arrivo"
    # asse x dinamico, smussato
    lo = np.minimum(vals.min(axis=1), 0) * 1.12
    hi = np.maximum(vals.max(axis=1), 0) * 1.32
    lo = np.minimum(lo, -0.05)
    hi = np.maximum(hi, 0.08)
    for arr in (lo, hi):
        for k in range(1, tot):
            arr[k] = arr[k - 1] + (arr[k] - arr[k - 1]) * 0.12
    date = df.index[np.round(t).astype(int)]
    return dict(vals=vals, y=y, rank=rank, lo=lo, hi=hi, date=date, nomi=df.columns.tolist(),
                cat=a.set_index("nome").categoria.reindex(df.columns).tolist(), tot=tot,
                n_out_start=n_int + n_cor)


def disegna(fig, P, k, testi):
    fig.clf()
    fig.patch.set_facecolor(BG)
    n = len(P["nomi"])
    fig.text(0.95, 0.965, "SML", color=FG, fontsize=44, fontweight="bold", ha="right", va="center")
    fig.text(0.05, 0.925, testi["titolo"], color=FG, fontsize=33, fontweight="bold", ha="left", va="center")
    fig.text(0.05, 0.897, testi["sottotitolo"], color=WM, fontsize=19, style="italic", ha="left", va="center")
    d = P["date"][k]
    etich = "31 dicembre 2025" if k == 0 else f"{d.day} {MESI[d.month - 1]} {d.year}"
    if k >= P["n_out_start"]:
        etich = testi["fine"]
    fig.text(0.5, 0.866, etich, color=FG, fontsize=20, fontweight="bold", ha="center", va="center")

    ax = fig.add_axes([0.36, 0.13, 0.58, 0.70])
    ax.set_facecolor(BG)
    lo, hi = P["lo"][k], P["hi"][k]
    ax.set_xlim(lo, hi)
    ax.set_ylim(n - 0.4, -0.6)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_yticks([])
    ax.tick_params(axis="x", colors=WM, labelsize=14, length=0)
    passo = [0.05, 0.1, 0.2, 0.25, 0.5][np.searchsorted([0.3, 0.6, 1.2, 1.6], hi - lo)]
    ticks = np.arange(np.ceil(lo / passo) * passo, hi, passo)
    ax.set_xticks(ticks)
    ax.set_xticklabels([f"{t * 100:+.0f}%".replace("-", "\u2212") if abs(t) > 1e-9 else "0%" for t in ticks])
    ax.xaxis.tick_top()
    for t in ticks:
        ax.axvline(t, color=FG, alpha=0.12, lw=1, ls="--", zorder=0)
    ax.axvline(0, color=FG, alpha=0.7, lw=2, zorder=1)
    span = hi - lo
    for j in range(n):
        v, yy = P["vals"][k, j], P["y"][k, j]
        r = P["rank"][k, j]
        if r < N_TOP and v > 0:
            c = COL_TOP
        elif r >= n - N_ULT and v < 0:
            c = COL_ULT
        elif v < 0:
            c = COL_NEG
        else:
            c = COL_POS
        ax.barh(yy, v, height=0.72, color=c, zorder=2)
        # nome a sinistra, fuori dall'asse
        fig.text(0.345, 0.83 - (yy + 0.6) / (n + 0.2) * 0.70, P["nomi"][j], color=FG, fontsize=17,
                 ha="right", va="center", fontweight="bold" if yy < 3 else "normal")
        if v >= 0:
            ax.text(v + span * 0.01, yy, pct(v), color=FG, fontsize=16, va="center", ha="left", fontweight="bold")
        else:
            ax.text(span * 0.01, yy, pct(v), color=FG, fontsize=16, va="center", ha="left", fontweight="bold")
    # legenda colori
    xs = 0.05
    for col, lab in [(COL_TOP, "Primi 3"), (COL_POS, "In positivo"), (COL_NEG, "In negativo"), (COL_ULT, "Ultimi 3")]:
        fig.patches.append(matplotlib.patches.Rectangle((xs, 0.088), 0.022, 0.012, color=col,
                                                        transform=fig.transFigure, figure=fig))
        fig.text(xs + 0.03, 0.094, lab, color=FG, fontsize=15, va="center")
        xs += 0.07 + len(lab) * 0.0125
    fig.text(0.05, 0.062, testi["nota"], color=WM, fontsize=12.5, va="center", ha="left")
    fig.text(0.5, 0.03, "SmartMoneyLab  \u2192  smartmoneylab.it", color=WM, fontsize=17, style="italic",
             ha="center", va="center")


def blocco(args):
    P, a, b, seg, testi = args
    fig = plt.figure(figsize=(W / DPI, H / DPI), dpi=DPI)
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
           "-pix_fmt", "yuv420p", seg]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for k in range(a, b):
        disegna(fig, P, k, testi)
        fig.canvas.draw()
        p.stdin.write(fig.canvas.buffer_rgba().tobytes())
    p.stdin.close()
    p.wait()
    plt.close(fig)
    return seg


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dati", required=True)
    ap.add_argument("--asset", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--titolo", required=True)
    ap.add_argument("--sottotitolo", default="")
    ap.add_argument("--nota", default="")
    ap.add_argument("--fine", default="Classifica finale")
    ap.add_argument("--solo-frame", type=int, nargs="*", help="salva solo questi frame in PNG, per controllo")
    ap.add_argument("--blocchi", type=int, default=4)
    ap.add_argument("--parte", type=int, help="rende solo il blocco N (0..blocchi-1); senza, tutti e unisce")
    ap.add_argument("--unisci", action="store_true", help="unisce i segmenti gia' resi")
    args = ap.parse_args()
    P = prepara(args.dati, args.asset)
    testi = dict(titolo=args.titolo, sottotitolo=args.sottotitolo, nota=args.nota, fine=args.fine)
    out = Path(args.out)
    if args.solo_frame:
        fig = plt.figure(figsize=(W / DPI, H / DPI), dpi=DPI)
        for k in args.solo_frame:
            disegna(fig, P, min(k, P["tot"] - 1), testi)
            fig.savefig(out.with_name(f"_frame_{k}.png"), facecolor=BG)
        print("frame totali", P["tot"])
        return
    nb = args.blocchi
    lim = np.linspace(0, P["tot"], nb + 1).astype(int)
    segs = [str(out.with_name(f"_seg_{i}.mp4")) for i in range(nb)]
    if args.unisci:
        lst = out.with_name("_segmenti.txt")
        lst.write_text("".join(f"file '{Path(s).name}'\n" for s in segs))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst.name,
                        "-c", "copy", out.name], check=True, cwd=out.parent)
        print("scritto", out)
        return
    parti = [args.parte] if args.parte is not None else range(nb)
    lavori = [(P, lim[i], lim[i + 1], segs[i], testi) for i in parti]
    with ProcessPoolExecutor(max_workers=min(len(lavori), os.cpu_count() or 2)) as ex:
        for s in ex.map(blocco, lavori):
            print("segmento", s)


if __name__ == "__main__":
    main()
