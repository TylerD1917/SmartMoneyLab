"""
SmartMoneyLab - Collana trend long-only, capitolo 3: media mobile a 10 mesi e golden cross con ETF a leva.
ETF a leva sintetici a reset giornaliero (L*r - (L-1)*(T-bill + 0,48%) - TER), S&P 500, Nasdaq-100, MSCI World dal 1990, USD.
Validazione su 14 indici in valuta locale. Usa i risultati di:
  scripts/media-mobile-golden-cross-leva.py 1990-01-01   -> leva_dal_1990.json
  scripts/media-mobile-golden-cross-finestre.py          -> finestre_*_1990.csv, finestre_leva_1990.json
  scripts/media-mobile-golden-cross-validazione.py       -> validazione_indici.csv
Output: public/charts/<SLUG>/*.png, summary.json
"""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

S = Path(__file__).resolve().parent
_sp = importlib.util.spec_from_file_location("fin", S / "media-mobile-golden-cross-finestre.py")
argv = sys.argv; sys.argv = [argv[0]]
F = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(F)
sys.argv = argv
X = F.X

SLUG = "media-mobile-golden-cross-capitolo-3-leva"
OUT = X.D.REPO / "public" / "charts" / SLUG
OUT.mkdir(parents=True, exist_ok=True)
RIS = X.OUT

import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import matplotlib.ticker as mt  # noqa: E402

NAVY, AZZ, ORO, GRIGIO, NERO, ROSSO, VERDE = "#1e3a8a", "#7b93d1", "#d97706", "#94a3b8", "#334155", "#dc2626", "#047857"
FONTE = ("Elaborazione SmartMoneyLab su dati Yahoo Finance, S&P, MSCI e FRED. ETF a leva simulati con costi di finanziamento e TER, "
         "costo 0,10% per operazione. Valori in dollari.")
FONTE_VAL = ("Elaborazione SmartMoneyLab su dati Yahoo Finance e FRED. ETF a leva simulati, dividendi stimati, "
             "costo 0,10% per operazione. Valuta locale.")
COL = {"Comprare e tenere 1x": GRIGIO, "Comprare e tenere 2x": ROSSO, "Media 10 mesi 1,5x": NAVY,
       "Media 10 mesi 2x": AZZ, "Golden cross 2x": ORO, "Comprare e tenere 1,5x": "#f87171"}
LAB = {"Comprare e tenere 1x": "Indice comprato e tenuto", "Comprare e tenere 1,5x": "ETF 1,5x comprato e tenuto",
       "Comprare e tenere 2x": "ETF 2x comprato e tenuto", "Media 10 mesi 1x": "Media 10 mesi, senza leva",
       "Media 10 mesi 1,5x": "Media 10 mesi con ETF 1,5x", "Media 10 mesi 2x": "Media 10 mesi con ETF 2x",
       "Golden cross 2x": "Golden cross con ETF 2x"}


def it(x, d=1):
    return f"{x:,.{d}f}".replace(",", "@").replace(".", ",").replace("@", ".")


def pct(d=0):
    return mt.FuncFormatter(lambda v, _: it(v, d) + "%")


def _stile(ax, titolo, ylab=""):
    ax.set_title(titolo, fontsize=13, fontweight="bold", color="#0f172a", loc="left", pad=12)
    ax.set_ylabel(ylab, fontsize=10, color="#475569")
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    ax.grid(axis="y", color="#e2e8f0", lw=0.8)
    ax.tick_params(labelsize=9, colors="#475569")
    ax.set_axisbelow(True)


def _salva(fig, nome, fonte=FONTE):
    fig.text(0.01, 0.01, fonte, fontsize=7, color="#94a3b8")
    fig.tight_layout(rect=(0, 0.03, 1, 1)); fig.savefig(OUT / nome, dpi=160); plt.close(fig)


def g1_crescita(Rd):
    v = 10_000 * (1 + Rd).cumprod()
    fig, ax = plt.subplots(figsize=(11, 6))
    for k in ["Comprare e tenere 1x", "Comprare e tenere 2x", "Golden cross 2x", "Media 10 mesi 2x", "Media 10 mesi 1,5x"]:
        ax.plot(v.index, v[k], color=COL[k], lw=2.2 if k in ("Comprare e tenere 1x", "Media 10 mesi 1,5x") else 1.4,
                label=f"{LAB[k]}: {it(v[k].iloc[-1] / 1000, 0)}.000 $")
    ax.set_yscale("log")
    tick = [5_000, 10_000, 25_000, 50_000, 100_000, 250_000, 500_000, 1_000_000]
    ax.set_yticks(tick); ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda x, _: it(x, 0) + " $"))
    ax.yaxis.set_minor_formatter(mt.NullFormatter())
    ax.legend(frameon=False, fontsize=9.5, loc="upper left")
    _stile(ax, "S&P 500 dal 1990: 10.000 dollari con e senza leva", "Valore (scala logaritmica)")
    _salva(fig, "01_sp500_crescita_leva.png")


def g2_rischio_rendimento(lv):
    fig, axs = plt.subplots(1, 3, figsize=(13, 5.6))
    nomi = {"S&P 500": "S&P 500", "Nasdaq 100": "Nasdaq-100", "MSCI World": "MSCI World"}
    for ax, (mk, tit) in zip(axs, nomi.items()):
        d = lv[mk]
        for fam, col, lab in [("comprare e tenere", ROSSO, "Indice e ETF a leva comprati e tenuti"),
                              ("Media mobile 10 mesi", NAVY, "Media 10 mesi"),
                              ("Golden cross 50/200", ORO, "Golden cross")]:
            xs, ys, ls = [], [], []
            for L in ["1.0", "1.5", "2.0", "3.0"]:
                m = d[f"{fam} {L}x"]
                xs.append(m["vol"] * 100); ys.append(m["cagr"] * 100); ls.append(L.replace(".0", "").replace(".", ",") + "x")
            ax.plot(xs, ys, "-o", color=col, lw=1.6, ms=5, label=lab)
            for x, y, l in zip(xs, ys, ls):
                ax.annotate(l, (x, y), textcoords="offset points", xytext=(5, -10 if fam == "comprare e tenere" else 5),
                            fontsize=7.5, color=col)
        ax.xaxis.set_major_formatter(pct()); ax.yaxis.set_major_formatter(pct())
        ax.set_xlabel("Volatilità annua", fontsize=9, color="#475569")
        _stile(ax, tit, "Rendimento annuo" if mk == "S&P 500" else "")
        ax.grid(axis="x", color="#e2e8f0", lw=0.8)
    axs[0].legend(frameon=False, fontsize=8.5, loc="lower right")
    _salva(fig, "02_rischio_rendimento.png")


def g3_drawdown(Rd):
    fig, ax = plt.subplots(figsize=(11, 6))
    for k, tipo in [("Comprare e tenere 2x", "area"), ("Comprare e tenere 1x", "area"), ("Media 10 mesi 1,5x", "linea"), ("Media 10 mesi 2x", "linea")]:
        v = (1 + Rd[k]).cumprod(); dd = (v / v.cummax() - 1) * 100
        lab = f"{LAB[k]} (peggiore {it(dd.min(), 0)}%)"
        if tipo == "area":
            ax.fill_between(dd.index, dd, 0, color=COL[k], alpha=0.25 if k.endswith("2x") else 0.55, lw=0, label=lab)
        else:
            ax.plot(dd.index, dd, color=COL[k], lw=1.3, label=lab)
    ax.yaxis.set_major_formatter(pct()); ax.set_ylim(-92, 2)
    ax.legend(frameon=False, fontsize=9.5, loc="lower left")
    _stile(ax, "S&P 500 dal 1990: perdita dal massimo precedente", "Calo dal massimo")
    _salva(fig, "03_sp500_perdite_leva.png")


def g4_finestre_sp(f):
    f = f.copy(); f["fine"] = pd.to_datetime(f["fine"]); f["inizio"] = pd.to_datetime(f["inizio"])
    fig, ax = plt.subplots(figsize=(11, 6))
    for k in ["Comprare e tenere 1x", "Media 10 mesi 1,5x", "Media 10 mesi 2x", "Golden cross 2x"]:
        ax.plot(f.inizio, f[f"{k}|cagr"] * 100, color=COL[k], lw=2.2 if k in ("Comprare e tenere 1x", "Media 10 mesi 1,5x") else 1.3, label=LAB[k])
    ax.axhline(0, color=NERO, lw=0.8)
    ax.yaxis.set_major_formatter(pct())
    ax.legend(frameon=False, fontsize=9.5, loc="upper right", ncol=2)
    ax.set_xlabel("Anno di inizio del periodo di 10 anni", fontsize=9, color="#475569")
    _stile(ax, "S&P 500: rendimento annuo di ogni periodo di 10 anni dal 1990", "Rendimento annuo composto")
    _salva(fig, "04_sp500_finestre_10_anni.png")


def g5_finestre_range(fw):
    strat = ["Comprare e tenere 1x", "Comprare e tenere 2x", "Media 10 mesi 1,5x", "Media 10 mesi 2x", "Golden cross 2x"]
    mercati = [("S&P 500", "S&P 500"), ("Nasdaq 100", "Nasdaq-100"), ("MSCI World", "MSCI World")]
    fig, axs = plt.subplots(1, 3, figsize=(13, 5.8), sharey=False)
    for ax, (mk, tit) in zip(axs, mercati):
        f = fw[mk]
        for i, k in enumerate(strat):
            s = f[f"{k}|cagr"] * 100
            ax.plot([i, i], [s.min(), s.max()], color=COL[k], lw=7, alpha=0.35, solid_capstyle="butt")
            ax.plot([i - 0.25, i + 0.25], [s.median()] * 2, color=COL[k], lw=2.5)
            ax.text(i + 0.28, s.median(), it(s.median(), 1), fontsize=7.5, va="center", color=NERO)
            ax.text(i, s.min() - 1.2, it(s.min(), 0), fontsize=7.5, ha="center", va="top", color=ROSSO if s.min() < 0 else NERO)
        ax.axhline(0, color=NERO, lw=0.8)
        ax.set_xticks(range(len(strat)))
        ax.set_xticklabels(["Indice\n1x", "ETF 2x\ntenuto", "Media\n1,5x", "Media\n2x", "Golden\ncross 2x"], fontsize=8)
        ax.yaxis.set_major_formatter(pct())
        _stile(ax, tit, "Rendimento annuo in 10 anni" if mk == "S&P 500" else "")
        lo = min(f[f"{k}|cagr"].min() for k in strat) * 100
        ax.set_ylim(lo - 5, None)
    fig.suptitle("Periodi di 10 anni dal 1990: dal peggiore al migliore (la tacca è la mediana)", x=0.01, ha="left",
                 fontsize=13, fontweight="bold", color="#0f172a")
    fig.text(0.01, 0.01, FONTE, fontsize=7, color="#94a3b8")
    fig.tight_layout(rect=(0, 0.03, 1, 0.95)); fig.savefig(OUT / "05_finestre_tre_indici.png", dpi=160); plt.close(fig)


def g6_beta(fl):
    c = fl["S&P 500"]["correlazioni"]
    strat = ["Comprare e tenere 2x", "Media 10 mesi 1x", "Media 10 mesi 1,5x", "Media 10 mesi 2x", "Golden cross 2x"]
    x = np.arange(len(strat)); w = 0.36
    fig, ax = plt.subplots(figsize=(11, 6))
    su = [c[k]["beta_mesi_positivi"] for k in strat]; giu = [c[k]["beta_mesi_negativi"] for k in strat]
    ax.bar(x - w / 2, su, w, color=VERDE, label="Nei mesi in cui l'indice sale")
    ax.bar(x + w / 2, giu, w, color=ROSSO, label="Nei mesi in cui l'indice scende")
    for i in range(len(strat)):
        ax.text(x[i] - w / 2, su[i] + 0.03, it(su[i], 2), ha="center", fontsize=9)
        ax.text(x[i] + w / 2, giu[i] + 0.03, it(giu[i], 2), ha="center", fontsize=9)
    ax.axhline(1, color=NERO, lw=0.8, ls="--")
    ax.text(len(strat) - 0.5, 1.03, "Indice", fontsize=8.5, ha="right", color=NERO)
    ax.set_xticks(x); ax.set_xticklabels([LAB[k] for k in strat], fontsize=8.5)
    ax.yaxis.set_major_locator(mt.MultipleLocator(0.5)); ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda v, _: it(v, 1)))
    ax.legend(frameon=False, fontsize=10, loc="upper right")
    _stile(ax, "S&P 500 dal 1990: quanto segue l'indice quando sale e quando scende",
           "Sensibilità all'indice (beta mensile)")
    _salva(fig, "06_sp500_beta_asimmetrico.png")


def g7_validazione(t):
    t = t.copy()
    for k in ["Media 10 mesi 1,5x", "Media 10 mesi 2x", "Golden cross 2x"]:
        t[k + "|d"] = (t[f"{k}|cagr"] - t["Comprare e tenere 1x|cagr"]) * 100
    t = t.sort_values("Media 10 mesi 1,5x|d")
    y = np.arange(len(t))
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13, 7), sharey=True)
    for k, mk in [("Media 10 mesi 1,5x", "o"), ("Media 10 mesi 2x", "s"), ("Golden cross 2x", "D")]:
        a1.scatter(t[k + "|d"], y, color=COL[k], marker=mk, s=38, label=LAB[k], zorder=3)
        a2.scatter(t[f"{k}|mdd"] * 100, y, color=COL[k], marker=mk, s=38, zorder=3)
    a2.scatter(t["Comprare e tenere 1x|mdd"] * 100, y, color=GRIGIO, marker="|", s=220, lw=2.5, label="Indice comprato e tenuto", zorder=2)
    a1.axvline(0, color=NERO, lw=0.8)
    etich = [f"{r.indice} (dal {str(r.dal)[:4]})" for r in t.itertuples()]
    a1.set_yticks(y); a1.set_yticklabels(etich, fontsize=8.5)
    a1.xaxis.set_major_formatter(mt.FuncFormatter(lambda v, _: ("+" if v > 0 else "") + it(v, 0) + " punti"))
    a2.xaxis.set_major_formatter(pct())
    for a in (a1, a2):
        a.grid(axis="x", color="#e2e8f0", lw=0.8); a.grid(axis="y", color="#f1f5f9", lw=0.6)
    _stile(a1, "Rendimento annuo in più rispetto all'indice", "")
    _stile(a2, "Perdita massima", "")
    a1.legend(frameon=False, fontsize=8.5, loc="lower right")
    a2.legend(frameon=False, fontsize=8.5, loc="upper right")
    _salva(fig, "07_validazione_14_indici.png", FONTE_VAL)


def main():
    lv = json.load(open(RIS / "leva_dal_1990.json"))
    fl = json.load(open(RIS / "finestre_leva_1990.json"))
    fw = {mk: pd.read_csv(RIS / f"finestre_{mk.replace(' ', '_').replace('&', '')}_1990.csv") for mk in ["S&P 500", "Nasdaq 100", "MSCI World"]}
    t = pd.read_csv(RIS / "validazione_indici.csv")
    p, r, cash = F.mercati()["S&P 500"]
    Rd, cc = F.serie(p, r, cash)
    g1_crescita(Rd); g2_rischio_rendimento(lv); g3_drawdown(Rd)
    g4_finestre_sp(fw["S&P 500"]); g5_finestre_range(fw); g6_beta(fl); g7_validazione(t)
    v = 10_000 * (1 + Rd).cumprod()
    summ = {"valori_finali_sp500": {k: float(v[k].iloc[-1]) for k in v}}
    summ["finestre_min_max"] = {mk: {k: [float(fw[mk][f"{k}|cagr"].min()), float(fw[mk][f"{k}|cagr"].median()), float(fw[mk][f"{k}|cagr"].max())]
                                     for k in ["Comprare e tenere 1x", "Comprare e tenere 2x", "Media 10 mesi 1,5x", "Media 10 mesi 2x", "Golden cross 2x"]}
                                for mk in fw}
    json.dump(summ, open(OUT / "summary.json", "w"), indent=1)
    print(json.dumps(summ, indent=1))


if __name__ == "__main__":
    main()
