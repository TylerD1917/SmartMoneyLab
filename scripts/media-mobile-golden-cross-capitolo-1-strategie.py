"""
SmartMoneyLab - Collana trend long-only, capitolo 1: grafici illustrativi e studio su golden cross e death cross.
S&P 500 (prezzo ^GSPC dal 1928, total return con dividendi Shiller fino al 1987 e SP500TR dopo). USD.
Output: public/charts/<SLUG>/*.png, summary.json
"""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import numpy as np
import pandas as pd

S = Path(__file__).resolve().parent
_sp = importlib.util.spec_from_file_location("mmgc", S / "media-mobile-golden-cross-esplorazione.py")
X = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(X)

SLUG = "media-mobile-golden-cross-capitolo-1-strategie"
OUT = X.D.REPO / "public" / "charts" / SLUG
OUT.mkdir(parents=True, exist_ok=True)

import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import matplotlib.ticker as mt  # noqa: E402
import matplotlib.dates as md  # noqa: E402

NAVY, AZZ, ORO, GRIGIO, NERO, ROSSO, VERDE = "#1e3a8a", "#7b93d1", "#d97706", "#94a3b8", "#334155", "#dc2626", "#047857"
FONTE = "Elaborazione SmartMoneyLab su dati Yahoo Finance (S&P 500) e Robert Shiller. Valori in dollari."


def it(x, d=1):
    return f"{x:,.{d}f}".replace(",", "@").replace(".", ",").replace("@", ".")


def _stile(ax, titolo, ylab=""):
    ax.set_title(titolo, fontsize=13, fontweight="bold", color="#0f172a", loc="left", pad=12)
    ax.set_ylabel(ylab, fontsize=10, color="#475569")
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    ax.grid(axis="y", color="#e2e8f0", lw=0.8)
    ax.tick_params(labelsize=9, colors="#475569")


def _salva(fig, nome):
    fig.text(0.01, 0.01, FONTE, fontsize=7.5, color="#94a3b8")
    fig.tight_layout(rect=(0, 0.03, 1, 1)); fig.savefig(OUT / nome, dpi=160); plt.close(fig)


def fasce(ax, pos, colore="#fee2e2"):
    """Colora i periodi fuori dal mercato (pos == 0)."""
    fuori = (pos == 0)
    inizio = None
    for t, f in fuori.items():
        if f and inizio is None:
            inizio = t
        if not f and inizio is not None:
            ax.axvspan(inizio, t, color=colore, lw=0, zorder=0); inizio = None
    if inizio is not None:
        ax.axvspan(inizio, pos.index[-1], color=colore, lw=0, zorder=0)


def grafico_media_10_mesi(p):
    m = p.resample("ME").last().loc["1998":X.FINE]
    ma = p.resample("ME").last().rolling(10).mean().loc["1998":X.FINE]
    pos = X.pos_mensile(p, 10).loc["1999":X.FINE]
    fig, ax = plt.subplots(figsize=(11, 6))
    fasce(ax, pos)
    ax.plot(m.loc["1999":].index, m.loc["1999":].values, color=NAVY, lw=1.8, label="S&P 500 (prezzo di fine mese)")
    ax.plot(ma.loc["1999":].index, ma.loc["1999":].values, color=ORO, lw=1.8, label="Media degli ultimi 10 mesi")
    ax.set_yscale("log")
    ax.set_yticks([750, 1000, 1500, 2000, 3000, 4000, 6000])
    ax.yaxis.set_minor_formatter(mt.NullFormatter())
    ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda y, _: it(y, 0)))
    ax.fill_between([], [], color="#fee2e2", label="Fuori dal mercato (in liquidità)")
    _stile(ax, "La media mobile a 10 mesi sull'S&P 500, 1999-2026 (scala logaritmica)", "punti indice")
    ax.legend(fontsize=8.5, frameon=False, loc="upper left")
    _salva(fig, "01_media_10_mesi.png")


def grafico_golden_cross(p):
    a, b = p.rolling(50).mean(), p.rolling(200).mean()
    sl = slice("2018-01-01", "2023-12-31")
    fig, ax = plt.subplots(figsize=(11, 6))
    ax.plot(p.loc[sl].index, p.loc[sl].values, color=GRIGIO, lw=1.0, label="S&P 500")
    ax.plot(a.loc[sl].index, a.loc[sl].values, color=NAVY, lw=1.8, label="Media a 50 giorni")
    ax.plot(b.loc[sl].index, b.loc[sl].values, color=ORO, lw=1.8, label="Media a 200 giorni")
    st = (a > b).astype(int).where(b.notna()).loc[sl]
    gc = st[(st == 1) & (st.shift(1) == 0)].index
    dc = st[(st == 0) & (st.shift(1) == 1)].index
    ax.scatter(gc, a.reindex(gc), s=90, color=VERDE, zorder=5, marker="^", label="Golden cross")
    ax.scatter(dc, a.reindex(dc), s=90, color=ROSSO, zorder=5, marker="v", label="Death cross")
    for t in list(gc) + list(dc):
        ax.annotate(t.strftime("%b %Y").replace("Jan", "gen").replace("Feb", "feb").replace("Mar", "mar").replace("Apr", "apr").replace("Nov", "nov").replace("May", "mag").replace("Jun", "giu").replace("Jul", "lug")
                    .replace("Aug", "ago").replace("Sep", "set").replace("Oct", "ott").replace("Dec", "dic"),
                    (t, a[t]), xytext=(0, -18 if t in dc else 12), textcoords="offset points", ha="center", fontsize=7.5,
                    color=ROSSO if t in dc else VERDE)
    ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda y, _: it(y, 0)))
    _stile(ax, "Golden cross e death cross sull'S&P 500, 2018-2023", "punti indice")
    ax.legend(fontsize=8.5, frameon=False, loc="upper left")
    _salva(fig, "02_golden_cross_esempio.png")
    return [str(t.date()) for t in gc], [str(t.date()) for t in dc]


def grafico_eventi(ev):
    oriz = [("21g", "1 mese"), ("63g", "3 mesi"), ("126g", "6 mesi"), ("252g", "12 mesi")]
    fig, axs = plt.subplots(1, 2, figsize=(12, 5))
    x = np.arange(len(oriz)); w = 0.27
    for ax, chiave, tit in [(axs[0], "", "Rendimento medio nei mesi successivi"), (axs[1], "_pos", "Quota di casi con rendimento positivo")]:
        for j, (lab, k, col) in enumerate([("Dopo una golden cross", "dopo_golden", VERDE), ("Un giorno qualsiasi", "qualsiasi", GRIGIO),
                                           ("Dopo una death cross", "dopo_death", ROSSO)]):
            v = [ev[o][k + chiave] * 100 for o, _ in oriz]
            ax.bar(x + (j - 1) * w, v, w, color=col, label=lab)
            for xi, vi in zip(x + (j - 1) * w, v):
                ax.text(xi, vi + (0.3 if chiave == "" else 1), f"{it(vi, 1 if chiave == '' else 0)}%", ha="center", fontsize=7.5)
        ax.set_xticks(x); ax.set_xticklabels([n for _, n in oriz])
        ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda y, _: f"{it(y, 0)}%"))
        _stile(ax, tit)
    axs[1].set_ylim(0, 100)
    axs[0].legend(fontsize=8.5, frameon=False, loc="upper left")
    fig.suptitle(f"S&P 500 dal 1928: cosa è successo dopo le {ev['golden_cross']} golden cross e le {ev['death_cross']} death cross",
                 fontsize=12.5, fontweight="bold", x=0.01, ha="left", color="#0f172a")
    fig.text(0.01, 0.01, FONTE + " Rendimenti con dividendi.", fontsize=7.5, color="#94a3b8")
    fig.tight_layout(rect=(0, 0.03, 1, 0.93)); fig.savefig(OUT / "03_dopo_golden_e_death_cross.png", dpi=160); plt.close(fig)


def main():
    p, r = X.sp500_dal_1928()
    p, r = p.loc[:X.FINE], r.loc[:X.FINE]
    ev = X.studio_eventi(p, r)
    # quante death cross sono state seguite da un calo ulteriore di almeno il 10% entro 12 mesi
    a, b = p.rolling(50).mean(), p.rolling(200).mean()
    st = (a > b).astype(int).where(b.notna())
    dc = st[(st == 0) & (st.shift(1) == 1)].index
    v = (1 + r.reindex(p.index).fillna(0)).cumprod()
    min12 = [(v.loc[t:].iloc[:253].min() / v[t] - 1) for t in dc]
    ev["death_cross_calo_ulteriore_10pct_12m"] = float(np.mean([m <= -0.10 for m in min12]))
    ev["death_cross_calo_ulteriore_mediano_12m"] = float(np.median(min12))
    grafico_media_10_mesi(p)
    gc, dcs = grafico_golden_cross(p)
    grafico_eventi(ev)
    ev["esempio_2018_2023"] = {"golden_cross": gc, "death_cross": dcs}
    pos = X.pos_mensile(p, 10).loc["1999":X.FINE]
    ev["media10_uscite_1999_2026"] = int((pos.diff() == -1).sum())
    json.dump(ev, open(OUT / "summary.json", "w"), indent=1)
    print(json.dumps(ev, indent=1))


if __name__ == "__main__":
    main()
