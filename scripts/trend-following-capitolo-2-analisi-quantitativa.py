"""
SmartMoneyLab - Trend following, capitolo 2: la nostra analisi quantitativa (versione ideale, in USD)

Modelli (motore in scripts/trend/):
  preciso      : segnale = media dei segni dei rendimenti a 1, 3 e 12 mesi
  semplificato : segnale = segno del rendimento a 12 mesi
Universo: 25 strumenti di fine periodo (dati.universo_pulito), dal 1976. Vol obiettivo 10%.
Benchmark: MSCI World total return USD; 60/40 = 60% MSCI World + 40% Treasury 10 anni, ribilanciato ogni mese.
Periodo di analisi: gennaio 1977 - giugno 2026. Finestre mobili di 10 anni, passo 3 mesi.
Output: public/charts/<SLUG>/*.png, summary.json, rendimenti_mensili_usd.csv, rolling_10y.csv
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

S = Path(__file__).resolve().parent
sys.path.insert(0, str(S / "trend"))
import dati as D      # noqa: E402
import motore as E    # noqa: E402

SLUG = "trend-following-capitolo-2-analisi-quantitativa"
OUT = D.REPO / "public" / "charts" / SLUG
OUT.mkdir(parents=True, exist_ok=True)
INIZIO, FINE = "1977-01-01", "2026-06-01"
FINESTRA, PASSO = 120, 3

TF_P, TF_S, WORLD, B6040 = "Trend following, modello preciso", "Trend following, modello semplificato", "MSCI World", "60/40 (MSCI World + Treasury 10 anni)"


# ------------------------------------------------------------------ dati e modelli
def costruisci():
    u, tb = D.universo_pulito()
    M, V, cls = E.pannelli(u)
    tbm = tb.reindex(M.index).ffill()
    X = M.sub(tbm, axis=0)
    w = pd.read_csv(D.DATA / "Msci_world/MSCI_world_historical1969.csv"); w.columns = ["d", "v"]
    w.index = pd.to_datetime(w["d"], format="%m/%Y"); world = w["v"].astype(float).pct_change()
    t10 = D.mensile_da_giornaliero(D.bond_tr(D.fred(D.DATA / "Bonds/DGS10.csv"), 10))
    b6040 = 0.6 * world + 0.4 * t10.reindex(world.index)
    return dict(u=u, tb=tb, tbm=tbm, M=M, V=V, cls=cls, X=X, world=world, b6040=b6040)


def modello(d, orizzonti, vol=0.10, scala_vol=True, solo=None):
    M, V, cls, X = d["M"], d["V"], d["cls"], d["X"]
    if solo:
        nomi = cls[cls == solo].index
        M, V, cls, X = M[nomi], V[nomi], cls[nomi], X[nomi]
    s, r12 = E.segnali(M, orizzonti=orizzonti)
    W = E.scala_portafoglio(E.pesi_grezzi(s, r12, V, cls, scala_vol=scala_vol), X, V, vol_target=vol)
    R, info = E.backtest(W, M, d["tb"], cls)
    return R.loc[INIZIO:FINE], info.loc[INIZIO:FINE], W


# ------------------------------------------------------------------ metriche
def metr(R, tb):
    R = R.dropna(); t = tb.reindex(R.index).ffill()
    v = (1 + R).cumprod(); n = len(R)
    ex = R - t
    giu = np.sqrt((np.minimum(ex, 0) ** 2).mean()) * np.sqrt(12)
    cagr = v.iloc[-1] ** (12 / n) - 1
    mdd = (v / v.cummax() - 1).min()
    return dict(cagr=cagr, vol=R.std() * np.sqrt(12), sharpe=ex.mean() * 12 / (ex.std() * np.sqrt(12)),
                sortino=ex.mean() * 12 / giu, mdd=mdd, calmar=cagr / abs(mdd), asimmetria=float(R.skew()),
                mesi=n, inizio=str(R.index[0].date()), fine=str(R.index[-1].date()))


def finestre(serie, tb):
    idx = serie[TF_P].index
    righe = []
    for s0 in range(0, len(idx) - FINESTRA + 1, PASSO):
        sl = idx[s0:s0 + FINESTRA]
        r = {"inizio": sl[0], "fine": sl[-1]}
        for k, R in serie.items():
            m = metr(R.loc[sl], tb)
            r[f"{k}|cagr"], r[f"{k}|sharpe"], r[f"{k}|mdd"] = m["cagr"], m["sharpe"], m["mdd"]
        righe.append(r)
    return pd.DataFrame(righe)


# ------------------------------------------------------------------ grafici
import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import matplotlib.ticker as mt  # noqa: E402

NAVY, AZZ, ORO, GRIGIO, NERO, VERDE = "#1e3a8a", "#7b93d1", "#d97706", "#94a3b8", "#334155", "#047857"
STILI = {TF_P: (NAVY, "-", 2.2), TF_S: (ORO, "-", 2.0), WORLD: (NERO, "-", 1.5), B6040: (GRIGIO, "--", 1.5)}
FONTE = "Elaborazione SmartMoneyLab su dati MSCI, FRED, Yahoo Finance, FMI. Rendimenti lordi total return in dollari."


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


def grafico_crescita(serie):
    fig, ax = plt.subplots(figsize=(11, 6.2))
    finali = []
    for k, R in serie.items():
        col, ls, lw = STILI[k]
        v = (1 + R).cumprod()
        v = pd.concat([pd.Series([1.0], index=[R.index[0] - pd.offsets.MonthBegin(1)]), v])
        ax.plot(v.index, v.values, color=col, ls=ls, lw=lw, label=k)
        finali.append((np.log(v.iloc[-1]), v.iloc[-1], col))
    finali.sort(); ult = -9
    for ly, val, col in finali:
        ly2 = max(ly, ult + 0.15); ult = ly2
        ax.annotate(f"+{it((val - 1) * 100, 0)}%", (v.index[-1], np.exp(ly2)), xytext=(4, 0),
                    textcoords="offset points", fontsize=8, color=col, va="center")
    ax.set_yscale("log")
    ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda y, _: f"{it((y - 1) * 100, 0)}%"))
    _stile(ax, "Rendimento cumulato, gennaio 1977 - giugno 2026 (scala logaritmica)")
    ax.legend(fontsize=8.5, frameon=False, loc="upper left")
    _salva(fig, "01_crescita.png")


def grafico_rolling(roll):
    fig, ax = plt.subplots(figsize=(11, 5.6))
    for k in [TF_P, TF_S, WORLD, B6040]:
        col, ls, lw = STILI[k]
        ax.plot(roll["fine"], roll[f"{k}|cagr"] * 100, color=col, ls=ls, lw=lw, label=k)
    ax.axhline(0, color="#64748b", lw=0.8)
    ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda y, _: f"{it(y, 0)}%"))
    _stile(ax, "Rendimento annuo su ogni finestra di 10 anni (data di fine della finestra)", "rendimento annuo composto")
    ax.legend(fontsize=8.5, frameon=False, loc="upper right")
    _salva(fig, "02_finestre_10_anni.png")


def grafico_crisi(anni, k_tf):
    peggiori = anni[WORLD].nsmallest(8).sort_values()
    fig, ax = plt.subplots(figsize=(11, 5.4))
    x = np.arange(len(peggiori)); w = 0.38
    a = peggiori.values * 100; b = anni.loc[peggiori.index, k_tf].values * 100
    ax.bar(x - w / 2, a, w, color=NERO, label=WORLD)
    ax.bar(x + w / 2, b, w, color=NAVY, label=k_tf)
    for xi, va, vb in zip(x, a, b):
        ax.text(xi - w / 2, va - 2.5 if va < 0 else va + 0.8, f"{it(va, 1)}%", ha="center", fontsize=8)
        ax.text(xi + w / 2, vb + 0.8 if vb >= 0 else vb - 2.5, f"{it(vb, 1)}%", ha="center", fontsize=8, color=NAVY, fontweight="bold")
    ax.axhline(0, color="#64748b", lw=0.8)
    ax.set_xticks(x); ax.set_xticklabels([str(i) for i in peggiori.index], fontsize=9)
    ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda y, _: f"{it(y, 0)}%"))
    _stile(ax, "Gli otto anni peggiori dell'MSCI World dal 1977 e il trend following (modello preciso)")
    ax.legend(fontsize=8.5, frameon=False, loc="lower right")
    _salva(fig, "03_anni_peggiori.png")


def grafico_correlazione(serie, world):
    fig, ax = plt.subplots(figsize=(11, 5))
    for k in [TF_P, TF_S]:
        col, ls, lw = STILI[k]
        c = serie[k].rolling(36).corr(world.reindex(serie[k].index))
        ax.plot(c.index, c.values, color=col, lw=lw, label=k)
    ax.axhline(0, color="#64748b", lw=0.8)
    ax.set_ylim(-1, 1)
    _stile(ax, "Correlazione con l'MSCI World su 36 mesi mobili", "correlazione")
    ax.legend(fontsize=8.5, frameon=False, loc="lower left")
    _salva(fig, "04_correlazione_36_mesi.png")


def grafico_scomposizione(scomp):
    fig, axs = plt.subplots(1, 2, figsize=(12, 5), sharey=True)
    for ax, k in zip(axs, [TF_P, TF_S]):
        per = list(scomp[k].keys())
        tb = np.array([scomp[k][p]["tbill"] for p in per]) * 100
        tr = np.array([scomp[k][p]["trend_netto"] for p in per]) * 100
        x = np.arange(len(per))
        ax.bar(x, tb, 0.55, color=GRIGIO, label="Liquidità (T-bill)")
        ax.bar(x, tr, 0.55, bottom=tb, color=STILI[k][0], label="Trend al netto della liquidità")
        for xi, a, b in zip(x, tb, tr):
            ax.text(xi, a + b + 0.3, f"{it(a + b, 1)}%", ha="center", fontsize=9, fontweight="bold")
        ax.set_xticks(x); ax.set_xticklabels(per, fontsize=9)
        _stile(ax, k.replace("Trend following, ", "").capitalize())
        ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda y, _: f"{it(y, 0)}%"))
    axs[0].legend(fontsize=8.5, frameon=False, loc="upper right")
    fig.suptitle("Da dove viene il rendimento: liquidità e trend, per periodo (media annua)",
                 fontsize=12.5, fontweight="bold", x=0.01, ha="left", color="#0f172a")
    fig.text(0.01, 0.01, FONTE, fontsize=7.5, color="#94a3b8")
    fig.tight_layout(rect=(0, 0.03, 1, 0.94)); fig.savefig(OUT / "05_liquidita_e_trend.png", dpi=160); plt.close(fig)


def grafico_classi(classi):
    nomi = {"azioni": "Indici azionari", "obbligazioni": "Titoli di Stato", "valute": "Valute",
            "materie_prime": "Materie prime", "tutte": "Tutte insieme"}
    ordine = ["azioni", "obbligazioni", "valute", "materie_prime", "tutte"]
    fig, ax = plt.subplots(figsize=(11, 5))
    x = np.arange(len(ordine)); w = 0.38
    a = [classi[TF_P][c]["sharpe"] for c in ordine]; b = [classi[TF_S][c]["sharpe"] for c in ordine]
    ax.bar(x - w / 2, a, w, color=NAVY, label="Modello preciso")
    ax.bar(x + w / 2, b, w, color=ORO, label="Modello semplificato")
    for xi, va, vb in zip(x, a, b):
        ax.text(xi - w / 2, va + 0.02, it(va, 2), ha="center", fontsize=8)
        ax.text(xi + w / 2, vb + 0.02, it(vb, 2), ha="center", fontsize=8)
    ax.set_xticks(x); ax.set_xticklabels([nomi[c] for c in ordine], fontsize=9)
    _stile(ax, "Sharpe del trend following applicato a una sola classe di attivi, e a tutte insieme", "indice di Sharpe")
    ax.legend(fontsize=8.5, frameon=False, loc="upper left")
    _salva(fig, "06_classi_di_attivi.png")


# ------------------------------------------------------------------ main
def main():
    d = costruisci(); tb = d["tbm"]
    R_p, info_p, W_p = modello(d, (1, 3, 12))
    R_s, info_s, W_s = modello(d, (12,))
    idx = R_p.index
    serie = {TF_P: R_p, TF_S: R_s.reindex(idx), WORLD: d["world"].reindex(idx), B6040: d["b6040"].reindex(idx)}
    pd.DataFrame(serie).to_csv(OUT / "rendimenti_mensili_usd.csv")
    summ = {"periodo": [str(idx[0].date()), str(idx[-1].date())], "valuta": "USD"}

    # 1. periodo intero
    summ["periodo_intero"] = {k: metr(R, tb) for k, R in serie.items()}
    for k in serie:
        summ["periodo_intero"][k]["corr_msci"] = float(serie[k].corr(serie[WORLD]))
    summ["posizioni_e_leva"] = {
        TF_P: {"posizioni_medie": float(info_p["posizioni"].mean()), "leva_lorda_media": float(info_p["lordo"].mean()),
               "costi_annui": float(info_p["costi"].mean() * 12)},
        TF_S: {"posizioni_medie": float(info_s["posizioni"].mean()), "leva_lorda_media": float(info_s["lordo"].mean()),
               "costi_annui": float(info_s["costi"].mean() * 12)},
    }

    # 2. finestre mobili 10 anni
    roll = finestre(serie, tb); roll.to_csv(OUT / "rolling_10y.csv", index=False)
    rr = {"n_finestre": len(roll)}
    for k in serie:
        c = roll[f"{k}|cagr"]
        rr[k] = {"cagr_p5": c.quantile(0.05), "cagr_p25": c.quantile(0.25), "cagr_mediana": c.median(),
                 "cagr_p75": c.quantile(0.75), "cagr_p95": c.quantile(0.95), "cagr_min": c.min(), "cagr_max": c.max(),
                 "quota_negative": float((c < 0).mean()), "sharpe_mediano": roll[f"{k}|sharpe"].median(),
                 "mdd_mediano": roll[f"{k}|mdd"].median(), "mdd_peggiore": roll[f"{k}|mdd"].min()}
    for k in [TF_P, TF_S]:
        for b in [WORLD, B6040]:
            rr[f"{k} vs {b}"] = {
                "batte_rendimento": float((roll[f"{k}|cagr"] > roll[f"{b}|cagr"]).mean()),
                "batte_sharpe": float((roll[f"{k}|sharpe"] > roll[f"{b}|sharpe"]).mean()),
                "mdd_migliore": float((roll[f"{k}|mdd"] > roll[f"{b}|mdd"]).mean())}
    summ["finestre_10_anni"] = rr

    # 3. sensibilita' all'anno di partenza
    summ["anno_di_partenza"] = {
        str(y): {k: {"cagr": metr(R.loc[f"{y}-01-01":], tb)["cagr"], "sharpe": metr(R.loc[f"{y}-01-01":], tb)["sharpe"]}
                 for k, R in serie.items()} for y in [1977, 1980, 1985, 1990, 1995, 2000, 2005, 2010, 2013, 2016, 2020]}

    # 4. crisi
    anni = pd.DataFrame({k: (1 + R).groupby(R.index.year).prod() - 1 for k, R in serie.items()})
    anni = anni.loc[:2025]       # 2026 parziale escluso dagli anni di calendario
    anni.to_csv(OUT / "rendimenti_annuali_usd.csv")
    summ["anni_peggiori_msci"] = {str(y): {k: float(anni.loc[y, k]) for k in serie} for y in anni[WORLD].nsmallest(8).index}
    peggiori_mesi = serie[WORLD].nsmallest(int(len(idx) * 0.05)).index
    summ["mesi_peggiori_msci_5pct"] = {k: float(R[peggiori_mesi].mean()) for k, R in serie.items()}
    summ["anni_negativi"] = {k: int((anni[k] < 0).sum()) for k in serie}
    summ["n_anni"] = len(anni)

    # 5. correlazione per periodo
    per = {"1977-1999": ("1977", "1999"), "2000-2012": ("2000", "2012"), "2013-2026": ("2013", "2026")}
    summ["correlazione_per_periodo"] = {k: {p: float(serie[k].loc[a:b].corr(serie[WORLD].loc[a:b])) for p, (a, b) in per.items()}
                                        for k in [TF_P, TF_S, B6040]}
    summ["correlazione_36m_range"] = {k: [float(c.min()), float(c.max())] for k in [TF_P, TF_S]
                                      for c in [serie[k].rolling(36).corr(serie[WORLD]).dropna()]}

    # 6. scomposizione liquidita' + trend
    scomp = {}
    for k in [TF_P, TF_S]:
        scomp[k] = {}
        for p, (a, b) in per.items():
            r = serie[k].loc[a:b]; t = tb.loc[r.index]
            ex = r - t
            scomp[k][p] = {"tbill": float(t.mean() * 12), "totale": float(r.mean() * 12),
                           "trend_netto": float(ex.mean() * 12), "sharpe": float(ex.mean() / ex.std() * np.sqrt(12)),
                           "cagr": metr(r, tb)["cagr"]}
    summ["scomposizione"] = scomp

    # 7. classi di attivi, senza scaling per volatilita', volatilita' 15%
    classi = {}
    for k, oriz in [(TF_P, (1, 3, 12)), (TF_S, (12,))]:
        classi[k] = {"tutte": metr(serie[k], tb)}
        for c in ["azioni", "obbligazioni", "valute", "materie_prime"]:
            Rc, _, _ = modello(d, oriz, solo=c)
            classi[k][c] = metr(Rc.loc[INIZIO:], tb)
    summ["classi"] = classi
    varianti = {}
    for k, oriz in [(TF_P, (1, 3, 12)), (TF_S, (12,))]:
        Rn, _, _ = modello(d, oriz, scala_vol=False)
        R15, i15, _ = modello(d, oriz, vol=0.15)
        varianti[k] = {"senza_scaling_volatilita": metr(Rn, tb), "vol_15": dict(metr(R15, tb), leva_lorda_media=float(i15["lordo"].mean()))}
    summ["varianti"] = varianti

    json.dump(summ, open(OUT / "summary.json", "w"), indent=1, default=float)

    grafico_crescita(serie); grafico_rolling(roll); grafico_crisi(anni, TF_P)
    grafico_correlazione(serie, serie[WORLD]); grafico_scomposizione(scomp); grafico_classi(classi)
    print("ok", OUT)


if __name__ == "__main__":
    main()
