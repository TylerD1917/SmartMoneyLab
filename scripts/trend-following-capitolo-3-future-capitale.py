"""
SmartMoneyLab - Trend following, capitolo 3: il modello con i future veri e il capitale minimo (USD)

Domanda: con quanti dollari si puo' replicare il modello del capitolo 2 comprando contratti future interi?
Metodo:
  1. Valore nominale (nozionale) in USD di ogni contratto al 30 giugno 2026, versione standard e versione
     piu' piccola disponibile (micro o mini). Prezzi e cambi dai dati del blog; moltiplicatori dalle borse.
  2. Ogni fine mese, 2000-2026, i pesi ideali del modello (vol 10%) vengono tradotti in numero di contratti
     interi per un dato capitale: n = arrotonda(peso x capitale / nozionale). I nozionali sono tenuti fissi ai
     valori di oggi: la domanda e' "con il capitale X, oggi, quanto ci si avvicina al modello?".
  3. Rendimento con i pesi effettivi (motore del capitolo 2, stessi costi percentuali) meno commissioni per
     contratto e costo dei rinnovi (roll).
  4. Margine iniziale stimato come 0,4 x volatilita' annua x nozionale (calibrato sui margini CME pubblicati).
  5. Universo ridotto a 12 mercati e, per controllo, 12 mercati estratti a caso (opzione --casuali, lenta).
Output: public/charts/<SLUG>/summary.json, csv, grafici.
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

SLUG = "trend-following-capitolo-3-future-capitale-minimo"
OUT = D.REPO / "public" / "charts" / SLUG
OUT.mkdir(parents=True, exist_ok=True)
INIZIO, FINE, DATA_PREZZI = "2000-01-01", "2026-06-01", "2026-06-30"
CAPITALI = [25_000, 50_000, 100_000, 250_000, 500_000, 1_000_000, 2_000_000, 5_000_000, 10_000_000]
MARGINE_K = 0.4                               # margine iniziale ~ 0,4 x vol annua x nozionale
COMM = {"standard": 2.50, "piccolo": 0.75}   # USD per contratto per lato, commissione + diritti di borsa (stima)
RIDOTTO = ["S&P 500", "DAX", "Nikkei 225", "Treasury 2a", "Treasury 5a", "Treasury 10a", "Yen", "Sterlina",
           "Dollaro australiano", "Euro (marco prima del 1999)", "Oro", "Petrolio WTI (spot)"]
QUOTA_12 = {"azioni": 3, "obbligazioni": 3, "valute": 4, "materie_prime": 2}
N_CASUALI = 70


# ------------------------------------------------------------------ contratti
def _ultimo(s):
    return float(s.loc[:DATA_PREZZI].iloc[-1])


def livelli():
    DATA = D.DATA
    lv = {n: _ultimo(D.yahoo(DATA / f)) for n, f in D.FILE_IDX.items()}
    lv["DAX"] = _ultimo(D.yahoo(DATA / "Indici_singolo_paese/DAX_historical.csv"))
    lv["SPX"] = _ultimo(D.yahoo(DATA / "Sp500/sp500_historical_USD.csv"))
    ndx = pd.read_csv(D.REPO / "ricerca/trend-following/Nasdaq 100.csv", parse_dates=["Date"]).set_index("Date")["Close"]
    lv["NDX"] = _ultimo(ndx)
    lv["TSX60"] = lv["TSX Canada"] / 17.29          # rapporto S&P/TSX 60 su Composite a febbraio 2026 (1.956 / 33.818)
    fx = {"JPY": _ultimo(D.fred(DATA / "Valute/DEXJPUS.csv")), "CHF": _ultimo(D.fred(DATA / "Valute/DEXSZUS.csv")),
          "CAD": _ultimo(D.fred(DATA / "Valute/DEXCAUS.csv")), "HKD": 7.80}
    usd = {"GBP": _ultimo(D.fred(DATA / "Valute/DEXUSUK.csv")), "AUD": _ultimo(D.fred(DATA / "Valute/DEXUSAL.csv")),
           "EUR": _ultimo(D.fred(DATA / "Valute/DEXUSEU (1).csv"))}
    a_usd = {"USD": 1.0, **usd, **{k: 1 / v for k, v in fx.items()}}      # USD per unita' di valuta
    y = {m: _ultimo(D.fred(DATA / f)) for m, f in [(2, "Bonds/DGS2 (1).csv"), (5, "Bonds/DGS5 (1).csv"),
                                                    (10, "Bonds/DGS10.csv"), (30, "Bonds/DGS30_fred_1977.csv")]}
    mp = {"Oro": _ultimo(D.yahoo(DATA / "Gold/Gold_2025_2026.csv")),
          "WTI": _ultimo(D.fred(DATA / "Materie_prime/Crude Oil Prices_WTI_USD.csv")),
          "Argento": _ultimo(D.yahoo(DATA / "Materie_prime/Silver.csv")),
          "Rame": _ultimo(D.yahoo(DATA / "Materie_prime/Copper.csv"))}
    return lv, a_usd, y, mp


def durata_mod(y, M):
    """Durata modificata di un titolo alla pari, cedola semestrale."""
    c = y / 100 / 2; n = int(M * 2); t = np.arange(1, n + 1)
    cf = np.full(n, c); cf[-1] += 1
    disc = (1 + c) ** -t
    mac = (t / 2 * cf * disc).sum() / (cf * disc).sum()
    return mac / (1 + c)


def contratti():
    """Per ogni mercato: contratto standard e nozionale USD, contratto piu' piccolo e nozionale USD, rinnovi/anno."""
    lv, u, y, mp = livelli()
    C = {}

    def idx(nome, liv, val, std, mult_s, picc, mult_p, roll=4):
        C[nome] = dict(standard=std, noz_standard=liv * mult_s * u[val], piccolo=picc,
                       noz_piccolo=(liv * mult_p * u[val]) if mult_p else np.nan, rinnovi=roll, valuta=val)

    idx("S&P 500", lv["SPX"], "USD", "E-mini S&P 500 (ES)", 50, "Micro E-mini S&P 500 (MES)", 5)
    idx("Nasdaq Composite", lv["NDX"], "USD", "E-mini Nasdaq-100 (NQ)", 20, "Micro E-mini Nasdaq-100 (MNQ)", 2)
    idx("Nikkei 225", lv["Nikkei 225"], "USD", "Nikkei in dollari (NKD)", 5, "Micro Nikkei in dollari (MNK)", 0.5)
    idx("FTSE 100", lv["FTSE 100"], "GBP", "FTSE 100 (Z)", 10, "Mini FTSE 100", 1)
    idx("Hang Seng", lv["Hang Seng"], "HKD", "Hang Seng (HSI)", 50, "Mini Hang Seng (MHI)", 10)
    idx("TSX Canada", lv["TSX60"], "CAD", "S&P/TSX 60 (SXF)", 200, "S&P/TSX 60 mini (SXM)", 50)
    idx("ASX Australia", lv["ASX Australia"], "AUD", "SPI 200 (AP)", 25, None, None)
    idx("CAC 40", lv["CAC 40"], "EUR", "CAC 40 (FCE)", 10, "Mini CAC 40 (MFC)", 1)
    idx("SMI Svizzera", lv["SMI Svizzera"], "CHF", "SMI (FSMI)", 10, "Micro SMI (FSMS)", 1)
    idx("IBEX 35", lv["IBEX 35"], "EUR", "IBEX 35", 10, "Mini IBEX 35", 1)
    idx("DAX", lv["DAX"], "EUR", "DAX (FDAX)", 25, "Micro DAX (FDXS)", 1)

    for M, nome, face, cod in [(2, "Treasury 2a", 200_000, "ZT"), (5, "Treasury 5a", 100_000, "ZF"),
                               (10, "Treasury 10a", 100_000, "ZN"), (30, "Treasury 30a", 100_000, "ZB")]:
        dm = durata_mod(y[M], M)
        C[nome] = dict(standard=f"Treasury {M} anni ({cod})", noz_standard=float(face),
                       piccolo=f"Yield future {M} anni", noz_piccolo=10 / (dm * 1e-4),
                       rinnovi=4, valuta="USD", durata_mod=dm)

    for nome, val, uni_s, uni_p, cs, cp in [
            ("Yen", "JPY", 12_500_000, 1_250_000, "6J", "MJY"), ("Franco svizzero", "CHF", 125_000, 12_500, "6S", "MSF"),
            ("Dollaro canadese", "CAD", 100_000, 10_000, "6C", "MCD"), ("Sterlina", "GBP", 62_500, 6_250, "6B", "M6B"),
            ("Dollaro australiano", "AUD", 100_000, 10_000, "6A", "M6A"),
            ("Euro (marco prima del 1999)", "EUR", 125_000, 12_500, "6E", "M6E")]:
        C[nome] = dict(standard=cs, noz_standard=uni_s * u[val], piccolo=cp, noz_piccolo=uni_p * u[val],
                       rinnovi=4, valuta=val)

    for nome, px, us, up, cs, cp, roll in [("Oro", mp["Oro"], 100, 10, "GC", "MGC", 6),
                                           ("Petrolio WTI (spot)", mp["WTI"], 1000, 100, "CL", "MCL", 12),
                                           ("Argento", mp["Argento"], 5000, 1000, "SI", "SIL", 5),
                                           ("Rame", mp["Rame"], 25000, 2500, "HG", "MHG", 5)]:
        C[nome] = dict(standard=cs, noz_standard=px * us, piccolo=cp, noz_piccolo=px * up, rinnovi=roll, valuta="USD")
    return pd.DataFrame(C).T


# ------------------------------------------------------------------ simulazione
def dati_modello(colonne=None):
    u, tb = D.universo_pulito()
    M, V, cls = E.pannelli(u)
    if colonne is not None:
        M, V, cls = M[colonne], V[colonne], cls[colonne]
    tbm = tb.reindex(M.index).ffill()
    return dict(M=M, V=V, cls=cls, tb=tb, tbm=tbm, X=M.sub(tbm, axis=0))


def modello(d, orizzonti):
    s, r12 = E.segnali(d["M"], orizzonti=orizzonti)
    return E.scala_portafoglio(E.pesi_grezzi(s, r12, d["V"], d["cls"]), d["X"], d["V"])


def simula(d, W, tab, K, versione):
    """versione: 'standard' = solo contratti standard; 'piccolo' = il contratto piu' piccolo disponibile."""
    tab = tab.loc[W.columns]
    noz_s = tab["noz_standard"].astype(float)
    noz = tab["noz_piccolo"].astype(float).fillna(noz_s) if versione == "piccolo" else noz_s
    tipo = pd.Series(versione, index=tab.index)
    tipo[tab["noz_piccolo"].astype(float).isna()] = "standard"
    n = (W * K).div(noz, axis=1).round().fillna(0.0)
    Wd = n.mul(noz, axis=1) / K
    R, _ = E.backtest(Wd, d["M"], d["tb"], d["cls"])
    comm = tipo.map(COMM).astype(float)
    scambi = n.diff().abs().fillna(n.abs())
    rinnovi = n.abs().mul(tab["rinnovi"].astype(float) / 12 * 2, axis=1)
    usd = (scambi + rinnovi).mul(comm, axis=1).sum(1)
    R = R - (usd / K).shift(1).fillna(0.0)
    sl = slice(INIZIO, FINE)
    return R.loc[sl], Wd.loc[sl], n.loc[sl], (usd / K).loc[sl]


def metr(R, tb):
    R = R.dropna(); t = tb.reindex(R.index).ffill(); ex = R - t
    v = (1 + R).cumprod()
    return dict(cagr=float(v.iloc[-1] ** (12 / len(R)) - 1), vol=float(R.std() * np.sqrt(12)),
                sharpe=float(ex.mean() * 12 / (ex.std() * np.sqrt(12))), mdd=float((v / v.cummax() - 1).min()))


def tabella_capitali(d, W, tab, versione, capitali):
    R_id, _ = E.backtest(W, d["M"], d["tb"], d["cls"]); R_id = R_id.loc[INIZIO:FINE]
    Wi = W.loc[INIZIO:FINE]
    out, azz = {}, {}
    for K in capitali:
        R, Wd, n, c = simula(d, W, tab, K, versione)
        attivi = Wi != 0
        z = (Wd == 0) & attivi
        azz[K] = z.sum() / attivi.sum()
        out[str(K)] = dict(metr(R, d["tbm"]), tracking_error=float((R - R_id).std() * np.sqrt(12)),
                           corr=float(R.corr(R_id)), quota_posizioni_azzerate=float(z.sum().sum() / attivi.sum().sum()),
                           commissioni_annue=float(c.mean() * 12), contratti_medi=float(n.abs().sum(1).mean()),
                           ordini_anno=float((n.diff().abs() > 0).sum(1).mean() * 12),
                           contratti_scambiati_anno=float(n.diff().abs().sum(1).mean() * 12))
    return out, pd.DataFrame(azz)


def casuali(i0=0, i1=N_CASUALI):
    """Sharpe di universi di 12 mercati estratti a caso (3 azioni, 3 bond, 4 valute, 2 materie prime).
    Estrazioni i0..i1-1 (seme = i), aggiunte al csv: si puo' lanciare a blocchi."""
    d0 = dati_modello()
    cls0 = d0["cls"]; righe = []
    f = OUT / "sottoinsiemi_12_casuali.csv"
    for i in range(i0, i1):
        rng = np.random.default_rng(1000 + i)
        cols = []
        for c, k in QUOTA_12.items():
            cols += list(rng.choice(cls0[cls0 == c].index, k, replace=False))
        d = dati_modello(cols)
        W = modello(d, (12,)); R, _ = E.backtest(W, d["M"], d["tb"], d["cls"])
        a = metr(R.loc["1977":FINE], d["tbm"]); b = metr(R.loc[INIZIO:FINE], d["tbm"])
        righe.append(dict(estrazione=i, mercati="|".join(cols), sharpe_1977=a["sharpe"], cagr_1977=a["cagr"], mdd_1977=a["mdd"],
                          sharpe_2000=b["sharpe"], cagr_2000=b["cagr"]))
        print(i, round(a["sharpe"], 3), flush=True)
    nuovo = pd.DataFrame(righe)
    if f.exists():
        nuovo = pd.concat([pd.read_csv(f), nuovo]).drop_duplicates("estrazione", keep="last")
    nuovo.sort_values("estrazione").to_csv(f, index=False)


# ------------------------------------------------------------------ grafici
import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import matplotlib.ticker as mt  # noqa: E402

NAVY, AZZ, ORO, GRIGIO, NERO, ROSSO = "#1e3a8a", "#7b93d1", "#d97706", "#94a3b8", "#334155", "#dc2626"
FONTE = "Elaborazione SmartMoneyLab su dati CME, Eurex, ICE, Euronext, JPX, HKEX, MX, ASX, MEFF, FRED, Yahoo Finance. Valori in dollari."
NOMI = {"Nasdaq Composite": "Nasdaq", "TSX Canada": "Canada (TSX 60)", "ASX Australia": "Australia (SPI 200)",
        "SMI Svizzera": "Svizzera (SMI)", "Euro (marco prima del 1999)": "Euro", "Petrolio WTI (spot)": "Petrolio WTI",
        "Treasury 2a": "Treasury 2 anni", "Treasury 5a": "Treasury 5 anni", "Treasury 10a": "Treasury 10 anni",
        "Treasury 30a": "Treasury 30 anni"}


def it(x, d=1):
    return f"{x:,.{d}f}".replace(",", "@").replace(".", ",").replace("@", ".")


def _stile(ax, titolo, ylab=""):
    ax.set_title(titolo, fontsize=13, fontweight="bold", color="#0f172a", loc="left", pad=12)
    ax.set_ylabel(ylab, fontsize=10, color="#475569")
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    ax.grid(axis="y", color="#e2e8f0", lw=0.8)
    ax.tick_params(labelsize=9, colors="#475569")


def _salva(fig, nome, rect=(0, 0.03, 1, 1)):
    fig.text(0.01, 0.01, FONTE, fontsize=7.5, color="#94a3b8")
    fig.tight_layout(rect=rect); fig.savefig(OUT / nome, dpi=160); plt.close(fig)


def _dollari(x, _=None):
    return f"{it(x / 1000, 0)}k $" if x < 1e6 else f"{it(x / 1e6, 0 if x % 1e6 == 0 else 1)} mln $"


def grafico_contratti(tab):
    t = tab.copy(); t["nome"] = [NOMI.get(i, i) for i in t.index]
    fig, ax = plt.subplots(figsize=(11, 8.2))
    y = np.arange(len(t))[::-1]
    ax.barh(y + 0.2, t["noz_standard"].astype(float) / 1000, 0.4, color=GRIGIO, label="Contratto standard")
    ax.barh(y - 0.2, t["noz_piccolo"].astype(float).fillna(0) / 1000, 0.4, color=NAVY, label="Versione micro o mini")
    ax.set_yticks(y); ax.set_yticklabels(t["nome"], fontsize=9)
    ax.set_xscale("log")
    ax.xaxis.set_major_formatter(mt.FuncFormatter(lambda x, _: f"{it(x, 0)}k $" if x < 1000 else "1 mln $"))
    ax.set_xlim(4, 1100)
    for yi, v in zip(y, t["noz_piccolo"].astype(float)):
        if np.isnan(v):
            ax.text(5, yi - 0.2, "nessuna versione piccola", va="center", fontsize=8, color=ROSSO)
    _stile(ax, "Quanto vale un contratto: standard contro micro o mini (giugno 2026, scala logaritmica)")
    ax.grid(axis="x", color="#e2e8f0", lw=0.8); ax.grid(axis="y", visible=False)
    ax.legend(fontsize=8.5, frameon=False, loc="lower right")
    _salva(fig, "01_valore_contratti.png")


def grafico_capitale(res_c, res_r, ideale_c, ideale_r):
    fig, axs = plt.subplots(1, 2, figsize=(12, 5.4))
    serie = [("Universo completo, solo contratti standard", res_c["standard"], GRIGIO, "--"),
             ("Universo completo, con micro e mini", res_c["piccolo"], NAVY, "-"),
             ("12 mercati, con micro e mini", res_r, ORO, "-")]
    for nome, r, col, ls in serie:
        K = [int(k) for k in r]
        axs[0].plot(K, [r[k]["corr"] for k in r], color=col, ls=ls, lw=2.2, marker="o", ms=4, label=nome)
        K2 = [x for x in K if x >= 100_000] if "standard" in nome else K      # sotto 100k quasi nessun contratto
        axs[1].plot(K2, [r[str(x)]["sharpe"] for x in K2], color=col, ls=ls, lw=2.2, marker="o", ms=4, label=nome)
    axs[1].axhline(ideale_c, color=NAVY, lw=0.9, ls=":")
    axs[1].text(9e6, ideale_c + 0.015, f"modello ideale {it(ideale_c, 2)}", fontsize=8, color=NAVY, ha="right")
    for ax, tit, yl in [(axs[0], "Correlazione con il modello ideale", "correlazione"),
                        (axs[1], "Sharpe ottenuto", "indice di Sharpe")]:
        ax.set_xscale("log"); ax.xaxis.set_major_formatter(mt.FuncFormatter(_dollari))
        ax.set_xticks([25_000, 100_000, 250_000, 1_000_000, 5_000_000])
        _stile(ax, tit, yl)
    axs[0].set_ylim(0, 1.02); axs[1].set_ylim(0, 0.75)
    axs[0].legend(fontsize=8, frameon=False, loc="lower right")
    fig.suptitle("Quanto ci si avvicina al modello con contratti interi, per capitale investito (2000-2026)",
                 fontsize=12.5, fontweight="bold", x=0.01, ha="left", color="#0f172a")
    _salva(fig, "02_capitale_e_fedelta.png", rect=(0, 0.03, 1, 0.94))


def grafico_azzerate(azz):
    t = azz[[100_000, 250_000, 500_000]].copy(); t.index = [NOMI.get(i, i) for i in t.index]
    fig, ax = plt.subplots(figsize=(11, 8.2))
    y = np.arange(len(t))[::-1]; h = 0.27
    for j, (K, col) in enumerate([(100_000, AZZ), (250_000, NAVY), (500_000, ORO)]):
        ax.barh(y + (1 - j) * h, t[K] * 100, h, color=col, label=f"{_dollari(K)}")
    ax.set_yticks(y); ax.set_yticklabels(t.index, fontsize=9)
    ax.xaxis.set_major_formatter(mt.FuncFormatter(lambda x, _: f"{it(x, 0)}%"))
    _stile(ax, "Quota di mesi in cui la posizione voluta si arrotonda a zero contratti (con micro e mini)")
    ax.grid(axis="x", color="#e2e8f0", lw=0.8); ax.grid(axis="y", visible=False)
    ax.legend(fontsize=8.5, frameon=False, loc="center right", title="Capitale", title_fontsize=8.5)
    _salva(fig, "03_posizioni_azzerate.png")


def grafico_casuali(cas, sharpe_completo, sharpe_ridotto):
    fig, ax = plt.subplots(figsize=(11, 5))
    ax.hist(cas["sharpe_1977"], bins=np.arange(0.34, 0.80, 0.02), color=AZZ, edgecolor="white")
    ax.axvline(sharpe_completo, color=NAVY, lw=2); ax.axvline(sharpe_ridotto, color=ORO, lw=2, ls="--")
    top = ax.get_ylim()[1]
    ax.text(sharpe_completo - 0.006, top * 0.93, f"25 mercati: {it(sharpe_completo, 2)}", color=NAVY, fontsize=9,
            ha="right", backgroundcolor="white")
    ax.text(sharpe_ridotto + 0.006, top * 0.93, f"i nostri 12: {it(sharpe_ridotto, 2)}", color=ORO, fontsize=9,
            backgroundcolor="white")
    med = cas["sharpe_1977"].median()
    ax.axvline(med, color=NERO, lw=1, ls=":")
    ax.text(med - 0.006, top * 0.80, f"mediana dei 12 a caso: {it(med, 2)}", color=NERO, fontsize=9, ha="right",
            backgroundcolor="white")
    ax.xaxis.set_major_formatter(mt.FuncFormatter(lambda x, _: it(x, 2)))
    _stile(ax, f"Sharpe 1977-2026 di {len(cas)} portafogli da 12 mercati estratti a caso", "numero di portafogli")
    ax.set_xlabel("indice di Sharpe", fontsize=10, color="#475569")
    _salva(fig, "04_dodici_mercati_a_caso.png")


def grafico_margine(marg):
    fig, ax = plt.subplots(figsize=(11, 4.8))
    ax.fill_between(marg.index, marg.values * 100, color=AZZ, alpha=0.6, lw=0)
    ax.plot(marg.index, marg.values * 100, color=NAVY, lw=1.2)
    ax.axhline(marg.mean() * 100, color=NERO, lw=0.9, ls="--")
    ax.text(marg.index[5], marg.mean() * 100 + 0.6, f"media {it(marg.mean() * 100, 0)}%", fontsize=8.5, color=NERO)
    ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda x, _: f"{it(x, 0)}%"))
    _stile(ax, "Margine iniziale stimato, in percentuale del capitale (universo completo)", "% del capitale")
    _salva(fig, "05_margine.png")


# ------------------------------------------------------------------ main
def main():
    tab = contratti()
    d = dati_modello()
    tab["vol_oggi"] = d["V"].loc[:DATA_PREZZI].iloc[-1].reindex(tab.index)
    summ = {"data_prezzi": DATA_PREZZI, "periodo": [INIZIO, FINE], "valuta": "USD", "contratti": {}}
    for k, r in tab.iterrows():
        summ["contratti"][k] = {c: (r[c] if isinstance(r[c], str) else (None if pd.isna(r[c]) else float(r[c])))
                                for c in ["standard", "noz_standard", "piccolo", "noz_piccolo", "rinnovi", "vol_oggi"]}
    tab[["standard", "noz_standard", "piccolo", "noz_piccolo", "rinnovi", "vol_oggi"]].to_csv(OUT / "contratti_giugno_2026.csv")

    res_mod = {}
    for nome_mod, oriz in [("semplificato", (12,)), ("preciso", (1, 3, 12))]:
        W = modello(d, oriz).loc[:FINE]
        R_id, info = E.backtest(W, d["M"], d["tb"], d["cls"])
        marg = (W.abs() * d["V"] * MARGINE_K).sum(1).loc[INIZIO:FINE]
        res = {"ideale": dict(metr(R_id.loc[INIZIO:FINE], d["tbm"]), margine_medio=float(marg.mean()),
                              margine_max=float(marg.max()), margine_oggi=float(marg.iloc[-1]),
                              leva_lorda_media=float(info["lordo"].loc[INIZIO:FINE].mean()))}
        res["standard"], _ = tabella_capitali(d, W, tab, "standard", CAPITALI)
        res["piccolo"], azz = tabella_capitali(d, W, tab, "piccolo", CAPITALI)
        res_mod[nome_mod] = (res, azz, marg)
        summ[nome_mod] = res
    res_c, azz_c, marg_c = res_mod["semplificato"]
    azz_c.to_csv(OUT / "posizioni_azzerate_per_mercato.csv")
    summ["semplificato"]["posizioni_azzerate"] = {str(K): azz_c[K].round(3).to_dict() for K in [100_000, 250_000, 500_000]}

    # universo ridotto a 12 mercati
    dr = dati_modello(RIDOTTO)
    Wr = modello(dr, (12,)).loc[:FINE]
    Rr, _ = E.backtest(Wr, dr["M"], dr["tb"], dr["cls"])
    res_r, azz_r = tabella_capitali(dr, Wr, tab, "piccolo", CAPITALI[:7])
    summ["ridotto_12"] = {"mercati": RIDOTTO, "ideale_2000": metr(Rr.loc[INIZIO:FINE], dr["tbm"]),
                          "ideale_1977": metr(Rr.loc["1977":FINE], dr["tbm"]), "piccolo": res_r}
    Rc_full, _ = E.backtest(modello(d, (12,)), d["M"], d["tb"], d["cls"])
    summ["completo_1977"] = metr(Rc_full.loc["1977":FINE], d["tbm"])

    f = OUT / "sottoinsiemi_12_casuali.csv"
    if f.exists():
        cas = pd.read_csv(f)
        summ["casuali_12"] = {"n": len(cas), **{f"sharpe_1977_{q}": float(cas["sharpe_1977"].quantile(q)) for q in [0.1, 0.25, 0.5, 0.75, 0.9]},
                              "sharpe_1977_min": float(cas["sharpe_1977"].min()), "sharpe_1977_max": float(cas["sharpe_1977"].max()),
                              "quota_sotto_completo": float((cas["sharpe_1977"] < summ["completo_1977"]["sharpe"]).mean()),
                              "mdd_1977_mediana": float(cas["mdd_1977"].median())}
        grafico_casuali(cas, summ["completo_1977"]["sharpe"], summ["ridotto_12"]["ideale_1977"]["sharpe"])

    json.dump(summ, open(OUT / "summary.json", "w"), indent=1, default=float)
    grafico_contratti(tab)
    grafico_capitale(res_c, res_r, res_c["ideale"]["sharpe"], summ["ridotto_12"]["ideale_2000"]["sharpe"])
    grafico_azzerate(azz_c)
    grafico_margine(marg_c)
    print("ok", OUT)


if __name__ == "__main__":
    if "--casuali" in sys.argv:
        a = sys.argv[sys.argv.index("--casuali") + 1:]
        casuali(*(int(x) for x in a[:2]))
    else:
        main()
