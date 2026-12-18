"""
SmartMoneyLab - Collana trend long-only, capitolo 4: grafici del caso reale su Fineco (5.000 euro, EUR, costi e tasse).
Prerequisito: python scripts/media-mobile-golden-cross-capitolo-4-fineco.py   (fineco_5000.json, fineco_finestre_*.csv)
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
_sp = importlib.util.spec_from_file_location("c4", S / "media-mobile-golden-cross-capitolo-4-fineco.py")
argv = sys.argv; sys.argv = [argv[0]]
C4 = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(C4)
sys.argv = argv
X, F = C4.X, C4.F
RIS = X.OUT

SLUG = "media-mobile-golden-cross-capitolo-4-fineco"
OUT = X.D.REPO / "public" / "charts" / SLUG
OUT.mkdir(parents=True, exist_ok=True)

import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import matplotlib.ticker as mt  # noqa: E402

NAVY, AZZ, ORO, GRIGIO, NERO, ROSSO, VERDE = "#1e3a8a", "#7b93d1", "#d97706", "#94a3b8", "#334155", "#dc2626", "#047857"
FONTE = ("Elaborazione SmartMoneyLab. ETF simulati in euro, 5.000 euro iniziali, quote intere, commissioni Fineco, spread, "
         "bollo 0,2% e 26% di tasse. Liquidità non remunerata.")
COL = {"bh": GRIGIO, "ma15": AZZ, "ma2": NAVY}
LAB = {"bh": "Indice comprato e tenuto", "ma15": "Media 10 mesi 1,5x", "ma2": "Media 10 mesi 2x"}
MK = {"S&P 500": "S&P 500", "Nasdaq 100": "Nasdaq-100", "MSCI World": "MSCI World"}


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


def fw(mk, s, liq=0):
    f = pd.read_csv(RIS / f"fineco_finestre_{mk.replace(' ', '_').replace('&', '')}_{s}_liq{liq}.csv")
    f["inizio"] = pd.to_datetime(f["inizio"])
    return f


def g1_scomposizione(res):
    """Da lordo a netto: dove va il rendimento (S&P 500 e MSCI World)."""
    fig, axs = plt.subplots(1, 2, figsize=(13, 5.8), sharey=False)
    for ax, mk in zip(axs, ["S&P 500", "MSCI World"]):
        strat = ["bh", "ma15", "ma2"]
        livelli = [("lordo", "Prima di costi e tasse", "#cbd5e1"), ("costi_frazionario", "Dopo commissioni, spread e bollo", AZZ),
                   ("costi", "Dopo le quote intere", NAVY), ("netto", "Dopo le tasse", ORO)]
        x = np.arange(len(strat)); w = 0.2
        for j, (k, lab, c) in enumerate(livelli):
            v = [res[mk][f"{s}_liq0"][k]["cagr"] * 100 for s in strat]
            ax.bar(x + (j - 1.5) * w, v, w, color=c, label=lab)
            for xi, vi in zip(x, v):
                ax.text(xi + (j - 1.5) * w, vi + 0.2, it(vi, 1), ha="center", fontsize=7)
        ax.set_xticks(x); ax.set_xticklabels([LAB[s] for s in strat], fontsize=9)
        ax.yaxis.set_major_formatter(pct())
        _stile(ax, MK[mk] + ", dal 1990", "Rendimento annuo" if mk == "S&P 500" else "")
    axs[0].legend(frameon=False, fontsize=8.5, loc="upper left")
    _salva(fig, "01_da_lordo_a_netto.png")


def g2_finestre_sp():
    fig, ax = plt.subplots(figsize=(11, 6))
    for s in ["bh", "ma15", "ma2"]:
        f = fw("S&P 500", s)
        ax.plot(f.inizio, f.cagr * 100, color=COL[s], lw=2.2 if s != "ma15" else 1.4, label=LAB[s])
    ax.axhline(0, color=NERO, lw=0.8)
    ax.yaxis.set_major_formatter(pct())
    ax.legend(frameon=False, fontsize=10, loc="upper right")
    ax.set_xlabel("Anno di inizio del periodo di 10 anni", fontsize=9, color="#475569")
    _stile(ax, "S&P 500 in euro: rendimento netto di ogni periodo di 10 anni dal 1990", "Rendimento annuo netto")
    _salva(fig, "02_sp500_finestre_10_anni_netto.png")


def g3_finestre_world():
    fig, ax = plt.subplots(figsize=(11, 6))
    for s in ["bh", "ma15", "ma2"]:
        f = fw("MSCI World", s)
        ax.plot(f.inizio, f.cagr * 100, color=COL[s], lw=2.2 if s != "ma15" else 1.4, label=LAB[s])
    ax.axhline(0, color=NERO, lw=0.8)
    ax.yaxis.set_major_formatter(pct())
    ax.legend(frameon=False, fontsize=10, loc="upper right")
    ax.set_xlabel("Anno di inizio del periodo di 10 anni", fontsize=9, color="#475569")
    _stile(ax, "MSCI World in euro: rendimento netto di ogni periodo di 10 anni dal 1990", "Rendimento annuo netto")
    _salva(fig, "03_msci_world_finestre_10_anni_netto.png")


def g4_capitale_10_anni():
    """5.000 euro dopo 10 anni: peggiore, 10° percentile, mediana, 90° percentile, migliore."""
    fig, axs = plt.subplots(1, 3, figsize=(13, 6))
    for ax, mk in zip(axs, MK):
        for i, s in enumerate(["bh", "ma15", "ma2"]):
            f = fw(mk, s).finale
            ax.plot([i, i], [f.min(), f.max()], color=COL[s], lw=2, alpha=0.5)
            ax.plot([i, i], [f.quantile(0.1), f.quantile(0.9)], color=COL[s], lw=9, alpha=0.45, solid_capstyle="butt")
            ax.plot([i - 0.22, i + 0.22], [f.median()] * 2, color=COL[s], lw=2.8)
            ax.text(i + 0.26, f.median(), it(f.median() / 1000, 1) + " k", fontsize=8, va="center", color=NERO)
            ax.text(i, f.min() * 0.97, it(f.min() / 1000, 1) + " k", fontsize=7.5, ha="center", va="top",
                    color=ROSSO if f.min() < 5000 else NERO)
        ax.axhline(5000, color=ROSSO, lw=0.9, ls="--")
        ax.set_yscale("log")
        ax.set_yticks([2000, 3000, 5000, 7500, 10000, 15000, 25000, 50000, 100000])
        ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda v, _: it(v, 0) + " €"))
        ax.yaxis.set_minor_formatter(mt.NullFormatter())
        ax.set_xticks(range(3)); ax.set_xticklabels(["Indice\ntenuto", "Media\n1,5x", "Media\n2x"], fontsize=9)
        ax.set_xlim(-0.5, 2.8)
        _stile(ax, MK[mk], "Capitale dopo 10 anni, netto" if mk == "S&P 500" else "")
    fig.suptitle("5.000 euro dopo 10 anni, al netto di costi e tasse: dal periodo peggiore al migliore", x=0.01, ha="left",
                 fontsize=13, fontweight="bold", color="#0f172a")
    fig.text(0.55, 0.035, "Tacca: mediana. Barra spessa: 80% centrale dei periodi. Linea sottile: dal peggiore al migliore. "
             "Tratteggio: capitale iniziale.", fontsize=7.5, color="#475569", ha="center")
    fig.text(0.01, 0.01, FONTE, fontsize=7, color="#94a3b8")
    fig.tight_layout(rect=(0, 0.05, 1, 0.95)); fig.savefig(OUT / "04_capitale_dopo_10_anni.png", dpi=160); plt.close(fig)


def g5_cambio():
    """Rendimento del dollaro in euro nei mesi in cui la regola e' investita e in quelli in cui e' fuori (S&P 500)."""
    p, r, cd = F.mercati()["S&P 500"]
    m = C4.mercato_mensile("S&P 500", p, r, cd).loc["1990-01-01":]
    fxr = m.fx.shift(1) / m.fx - 1
    s = m.segnale.shift(1)
    righe = []
    for a, b, lab in [("1990", "1999", "Anni '90"), ("2000", "2009", "2000-2009"), ("2010", "2019", "2010-2019"), ("2020", "2026", "2020-2026")]:
        q = fxr.loc[a:b]; ss = s.loc[a:b]
        righe.append((lab, ((1 + q[ss == 1]).prod() - 1) * 100, ((1 + q[ss == 0]).prod() - 1) * 100))
    fig, ax = plt.subplots(figsize=(11, 6))
    x = np.arange(len(righe)); w = 0.36
    ax.bar(x - w / 2, [r_[1] for r_ in righe], w, color=VERDE, label="Mesi in cui la regola è investita")
    ax.bar(x + w / 2, [r_[2] for r_ in righe], w, color=ROSSO, label="Mesi in cui la regola è in liquidità")
    for i, r_ in enumerate(righe):
        ax.text(x[i] - w / 2, r_[1] + (1 if r_[1] >= 0 else -3), ("+" if r_[1] > 0 else "") + it(r_[1], 0) + "%", ha="center", fontsize=9)
        ax.text(x[i] + w / 2, r_[2] + (1 if r_[2] >= 0 else -3), ("+" if r_[2] > 0 else "") + it(r_[2], 0) + "%", ha="center", fontsize=9)
    ax.axhline(0, color=NERO, lw=0.8)
    ax.set_xticks(x); ax.set_xticklabels([r_[0] for r_ in righe])
    ax.yaxis.set_major_formatter(pct())
    ax.legend(frameon=False, fontsize=10, loc="upper right")
    _stile(ax, "Il dollaro contro l'euro, a seconda del segnale della media mobile sull'S&P 500",
           "Variazione cumulata del dollaro in euro")
    _salva(fig, "05_dollaro_e_segnale.png", "Elaborazione SmartMoneyLab su dati FRED (cambio dollaro/euro, prima del 1999 dollaro/marco) e S&P 500.")
    return righe


def main():
    res = json.load(open(RIS / "fineco_5000.json"))
    g1_scomposizione(res); g2_finestre_sp(); g3_finestre_world(); g4_capitale_10_anni()
    cambio = g5_cambio()
    summ = {"cambio_decenni": cambio, "finestre": {}}
    for mk in MK:
        b = fw(mk, "bh")
        for s in ["bh", "ma15", "ma2"]:
            for liq in (0, 1):
                f = fw(mk, s, liq); bb = fw(mk, "bh", liq)
                d = f.cagr - bb.cagr
                summ["finestre"][f"{mk}|{s}|liq{liq}"] = dict(
                    n=len(f), cagr_med=f.cagr.median(), cagr_p10=f.cagr.quantile(0.1), cagr_min=f.cagr.min(), cagr_max=f.cagr.max(),
                    neg=float((f.cagr < 0).mean()), mdd_med=f.mdd.median(), mdd_min=f.mdd.min(), fin_med=f.finale.median(),
                    fin_p10=f.finale.quantile(0.1), fin_min=f.finale.min(), fin_max=f.finale.max(), sotto_5000=float((f.finale < 5000).mean()),
                    batte=float((d > 0).mean()), diff_med=d.median(), mdd_migl=float((f.mdd > bb.mdd).mean()),
                    peggiore_inizio=str(f.loc[f.cagr.idxmin(), "inizio"].date()), batte_dal2010=float((d[f.inizio >= "2010-01-01"] > 0).mean()))
    json.dump(summ, open(OUT / "summary.json", "w"), indent=1, default=float)
    for k, v in summ["finestre"].items():
        print(k, {a: (round(b, 4) if isinstance(b, float) else b) for a, b in v.items()})


if __name__ == "__main__":
    main()
