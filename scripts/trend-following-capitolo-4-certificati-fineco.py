"""
SmartMoneyLab - Trend following, capitolo 4: il sistema fatto in casa con i certificati Fineco (EUR)

Motore: scripts/trend/certificati.py (esperimento A, nota di ricerca 05).
Universo replicabile: S&P 500, Nasdaq 100, DAX (leva fissa 7x); oro, argento, petrolio (leva fissa 4x);
EUR/USD, GBP/USD, EUR/JPY, EUR/GBP (turbo, leva iniziale 10x, rinnovati ogni mese); Treasury 10 anni (ETP 3x).
Riferimento: lo stesso portafoglio realizzato con future (ideale), in euro.
Periodo 2000 - giugno 2026, investitore in euro, liquidita' in ETF monetario.
Output: public/charts/<SLUG>/summary.json, csv, grafici.
"""
from __future__ import annotations

import copy
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

S = Path(__file__).resolve().parent
sys.path.insert(0, str(S / "trend"))
import certificati as C  # noqa: E402
import dati as D         # noqa: E402

SLUG = "trend-following-capitolo-4-certificati-fineco"
OUT = D.REPO / "public" / "charts" / SLUG
OUT.mkdir(parents=True, exist_ok=True)
DA, A = "2000-01-01", "2026-06-01"
VALUTE = ["EUR/USD", "GBP/USD", "EUR/JPY", "EUR/GBP"]


# ------------------------------------------------------------------ utilita'
class Varianti:
    """Modifica temporanea dei parametri del motore certificati (prodotti, costi)."""
    def __init__(self, senza=(), spread_zero=False, costi_zero=False):
        self.senza, self.spread_zero, self.costi_zero = senza, spread_zero, costi_zero

    def __enter__(self):
        self.bk = (copy.deepcopy(C.PROD), C.FEE_ETP, C.COMM_TURBO, C.COMM_LF_ECON)
        C.PROD = {k: dict(v) for k, v in C.PROD.items() if k not in self.senza}
        if self.spread_zero:
            for v in C.PROD.values():
                v["spread"] = 0.0
        if self.costi_zero:
            C.FEE_ETP, C.COMM_TURBO, C.COMM_LF_ECON = 0.0, 0.0, 0.0
        return self

    def __exit__(self, *a):
        C.PROD, C.FEE_ETP, C.COMM_TURBO, C.COMM_LF_ECON = self.bk


def mensili(nav):
    nav = nav.loc["1999-12-31":]
    R = nav.resample("ME").last().pct_change().dropna()
    R.index = R.index.to_period("M").to_timestamp()
    return R.loc[DA:A]


def metr(R, tb):
    R = R.dropna(); t = tb.reindex(R.index).ffill(); ex = R - t
    v = (1 + R).cumprod()
    return dict(cagr=float(v.iloc[-1] ** (12 / len(R)) - 1), vol=float(R.std() * np.sqrt(12)),
                sharpe=float(ex.mean() * 12 / (ex.std() * np.sqrt(12))), mdd=float((v / v.cummax() - 1).min()))


def gira(d, senza=(), spread_zero=False, costi_zero=False, capitale=None, vol=0.10, fc="prudente", orizzonti=(12,)):
    with Varianti(senza, spread_zero, costi_zero):
        W, M, cls = C.pesi(d, orizzonti=orizzonti, con_bond="Treasury 10a" in C.PROD, vol_target=vol)
        Ri = C.ideale(W, M, d).loc[DA:A]
        nav, log = C.simula(d, W, capitale=capitale, fc_mode=fc)
    anni = len(mensili(nav)) / 12
    base = capitale or 100_000
    info = dict(ordini_anno=log["ordini"] / anni, spread_anno=log["spread"] / anni / base,
                commissioni_anno=log["commissioni"] / anni / base, estinzioni=int(log["estinzioni"]),
                mesi_ridotti=int(log["scalature"]))
    return Ri, mensili(nav), info, W


def msci_eur():
    w = pd.read_csv(D.DATA / "Msci_world/MSCI_world_historical1969.csv"); w.columns = ["d", "v"]
    w.index = pd.to_datetime(w["d"], format="%m/%Y"); usd = w["v"].astype(float)
    fx = D.fred(D.DATA / "Valute/DEXUSEU (1).csv").resample("MS").last()     # USD per EUR, fine mese
    eur = (usd / fx.reindex(usd.index)).dropna()
    return eur.pct_change().loc[DA:A]


def leva_giornaliera(d):
    """Costo della leva giornaliera: S&P 500 al 30% fisso, certificato a leva L contro future, dal 2007."""
    U = d["U"]["S&P 500"].loc["2007-01-01":].dropna()
    nd = d["nd"].reindex(U.index); usd = d["usd"].reindex(U.index)
    fx = d["eurusd"].reindex(U.index).ffill(); fxf = (fx.shift(1) / fx).fillna(1.0)
    rf_eur = (d["eur"].reindex(U.index).ffill() * nd / 365).fillna(0.0)
    usd = usd.ffill()
    res = {}
    for L in [1, 2, 4, 7]:
        cert = (fxf * (1 + L * U)).fillna(1.0)                    # senza componente finanziaria: solo effetto leva
        quota = 0.30 / L
        # ribilanciamento mensile della quota investita nel certificato
        nav, out = 1.0, []
        mesi = U.index.to_period("M")
        inv = nav * quota; cash = nav - inv
        for i, t in enumerate(U.index):
            inv *= cert.iloc[i]; cash *= 1 + rf_eur.iloc[i]
            nav = inv + cash; out.append(nav)
            if i + 1 < len(U) and mesi[i + 1] != mesi[i]:
                inv = nav * quota; cash = nav - inv
        Rc = pd.Series(out, index=U.index)
        # riferimento future: 30% di esposizione al rendimento in eccesso (in euro) + liquidita' in euro
        ex = (fxf * (1 + U) - 1 - usd * nd / 360).fillna(0.0)
        nav, out = 1.0, []
        for i, t in enumerate(U.index):
            nav *= 1 + rf_eur.iloc[i] + 0.30 * ex.iloc[i]
            out.append(nav)
        Rf = pd.Series(out, index=U.index)
        anni = len(U) / 261
        res[L] = float((Rc.iloc[-1] ** (1 / anni) - 1) - (Rf.iloc[-1] ** (1 / anni) - 1))
    return res


# ------------------------------------------------------------------ grafici
import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import matplotlib.ticker as mt  # noqa: E402

NAVY, AZZ, ORO, GRIGIO, NERO, ROSSO, VERDE = "#1e3a8a", "#7b93d1", "#d97706", "#94a3b8", "#334155", "#dc2626", "#047857"
FONTE = "Elaborazione SmartMoneyLab su dati FinecoBank (condizioni dei certificati), FRED, MSCI, Yahoo Finance. Valori in euro."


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


def grafico_crescita(serie):
    stili = {"Stesso modello con i future (riferimento)": (NAVY, "-", 2.2), "Con i certificati Fineco": (ROSSO, "-", 2.2),
             "Con i certificati, senza valute": (ORO, "-", 2.0), "MSCI World in euro": (GRIGIO, "--", 1.5)}
    fig, ax = plt.subplots(figsize=(11, 6.2))
    for k, R in serie.items():
        col, ls, lw = stili[k]
        v = pd.concat([pd.Series([1.0], index=[R.index[0] - pd.offsets.MonthBegin(1)]), (1 + R).cumprod()])
        ax.plot(v.index, (v - 1) * 100, color=col, ls=ls, lw=lw, label=k)
        ax.annotate(f"{'+' if v.iloc[-1] >= 1 else ''}{it((v.iloc[-1] - 1) * 100, 0)}%", (v.index[-1], (v.iloc[-1] - 1) * 100),
                    xytext=(4, 0), textcoords="offset points", fontsize=8.5, color=col, va="center")
    ax.axhline(0, color="#64748b", lw=0.8)
    ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda y, _: f"{it(y, 0)}%"))
    _stile(ax, "Rendimento cumulato in euro, gennaio 2000 - giugno 2026")
    ax.legend(fontsize=8.5, frameon=False, loc="upper left")
    _salva(fig, "01_crescita.png")


def grafico_perdite(voci, ideale, finale, titolo, nome):
    fig, ax = plt.subplots(figsize=(11, 5.4))
    etich = ["Stesso modello\ncon i future"] + [v[0] for v in voci] + ["Con i\ncertificati"]
    livello = ideale * 100; x = 0
    ax.bar(x, livello, 0.6, color=NAVY)
    ax.text(x, livello + 0.15, f"{it(livello, 1)}%", ha="center", fontsize=9, fontweight="bold")
    for nome_v, val in voci:
        x += 1
        ax.bar(x, val * 100, 0.6, bottom=livello, color=ROSSO)
        ax.text(x, livello + val * 50, f"{it(val * 100, 1)} punti", ha="center", va="center", fontsize=9, color="white",
                fontweight="bold")
        livello += val * 100
    x += 1
    ax.bar(x, finale * 100, 0.6, color=ORO)
    ax.text(x, max(finale * 100, 0) + 0.15, f"{it(finale * 100, 1)}%", ha="center", fontsize=9, fontweight="bold")
    ax.set_xticks(range(len(etich))); ax.set_xticklabels(etich, fontsize=8.5)
    ax.set_ylim(min(0, finale * 100) - 0.3, ideale * 100 + 1.0)
    ax.axhline(0, color="#64748b", lw=0.8)
    ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda y, _: f"{it(y, 0)}%"))
    _stile(ax, titolo, "rendimento annuo composto")
    _salva(fig, nome)


def grafico_leva(lev):
    fig, ax = plt.subplots(figsize=(11, 4.8))
    L = list(lev.keys()); v = [lev[k] * 100 for k in L]
    ax.bar([f"{k}x" for k in L], v, 0.55, color=[AZZ, AZZ, NAVY, ROSSO])
    for i, x in enumerate(v):
        ax.text(i, x - 0.02, f"{it(x, 2)}%", ha="center", va="top", fontsize=9, fontweight="bold")
    ax.set_ylim(min(v) * 1.2, 0.02)
    ax.axhline(0, color="#64748b", lw=0.8)
    ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda y, _: f"{it(y, 1)}%"))
    _stile(ax, "Il costo della sola leva giornaliera: 30% di S&P 500 con certificati a leva diversa (2007-2026)",
           "rendimento annuo rispetto al future")
    _salva(fig, "03_costo_leva_giornaliera.png")


def grafico_capitali(tab):
    fig, ax = plt.subplots(figsize=(11, 4.8))
    nomi = list(tab.keys()); v = [tab[k]["cagr"] * 100 for k in nomi]
    cols = [NAVY] + [ROSSO] * (len(nomi) - 1)
    ax.bar(nomi, v, 0.55, color=cols)
    for i, x in enumerate(v):
        ax.text(i, x + (0.12 if x >= 0 else -0.35), f"{it(x, 1)}%", ha="center", fontsize=9, fontweight="bold")
    ax.axhline(0, color="#64748b", lw=0.8)
    ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda y, _: f"{it(y, 0)}%"))
    _stile(ax, "Rendimento annuo con i certificati per capitale investito (2000-2026)", "rendimento annuo composto")
    _salva(fig, "04_capitale.png")


# ------------------------------------------------------------------ main
def main():
    d = C.carica()
    tb = (d["eur"].resample("MS").mean() / 12).loc[DA:A]
    summ = {"periodo": [DA, A], "valuta": "EUR", "prodotti": C.PROD, "fee_etp": C.FEE_ETP}

    # 1. versione principale: modello semplificato, con Treasury, con valute
    Ri, Rc, info = gira(d)[:3]
    summ["principale"] = {"ideale": metr(Ri, tb), "certificati": dict(metr(Rc, tb), **info)}
    # senza valute
    Ri_nv, Rc_nv, info_nv = gira(d, senza=VALUTE)[:3]
    summ["senza_valute"] = {"ideale": metr(Ri_nv, tb), "certificati": dict(metr(Rc_nv, tb), **info_nv)}
    # senza obbligazioni
    Ri_nb, Rc_nb, info_nb = gira(d, senza=("Treasury 10a",))[:3]
    summ["senza_obbligazioni"] = {"ideale": metr(Ri_nb, tb), "certificati": dict(metr(Rc_nb, tb), **info_nb)}
    # modello preciso
    Ri_p, Rc_p, info_p = gira(d, orizzonti=(1, 3, 12))[:3]
    summ["preciso"] = {"ideale": metr(Ri_p, tb), "certificati": dict(metr(Rc_p, tb), **info_p)}
    # componente finanziaria "economica"
    summ["fc_economica"] = {"con_valute": metr(gira(d, fc="economico")[1], tb),
                            "senza_valute": metr(gira(d, senza=VALUTE, fc="economico")[1], tb)}

    # 2. scomposizione della differenza
    scomp = {}
    for nome, senza in [("con_valute", ()), ("senza_valute", VALUTE)]:
        base = metr(gira(d, senza=senza)[1], tb)["cagr"]
        no_spread = metr(gira(d, senza=senza, spread_zero=True)[1], tb)["cagr"]
        no_costi = metr(gira(d, senza=senza, spread_zero=True, costi_zero=True, fc="economico")[1], tb)["cagr"]
        ide = metr(gira(d, senza=senza)[0], tb)["cagr"]
        scomp[nome] = dict(ideale=ide, certificati=base, spread=base - no_spread, costi_prodotto=no_spread - no_costi,
                           resto=no_costi - ide)
    summ["scomposizione"] = scomp

    # 3. capitale
    cap = {"Riferimento con i future": summ["principale"]["ideale"]}
    for K, et in [(None, "Capitale grande"), (25_000, "25.000 euro"), (10_000, "10.000 euro"), (5_000, "5.000 euro"),
                  (1_000, "1.000 euro")]:
        _, R, inf, _ = gira(d, capitale=K)
        cap[et] = dict(metr(R, tb), **inf)
    summ["capitale"] = cap
    cap_nv = {}
    for K in [25_000, 5_000, 1_000]:
        _, R, inf, _ = gira(d, senza=VALUTE, capitale=K)
        cap_nv[str(K)] = dict(metr(R, tb), **inf)
    summ["capitale_senza_valute"] = cap_nv

    # 4. volatilita' obiettivo piu' alta, senza valute
    vols = {}
    for v in [0.10, 0.15, 0.20, 0.30]:
        Rv_i, Rv_c, inf, _ = gira(d, senza=VALUTE, vol=v)
        vols[str(v)] = {"ideale": metr(Rv_i, tb), "certificati": dict(metr(Rv_c, tb), **inf)}
    summ["vol_obiettivo_senza_valute"] = vols

    # 5. costo della leva giornaliera
    summ["leva_giornaliera_sp500_30pct"] = leva_giornaliera(d)

    # 6. contesto: MSCI World in euro, anni peggiori
    mw = msci_eur()
    summ["msci_world_eur"] = metr(mw, tb)
    anni = pd.DataFrame({"ideale": Ri, "certificati": Rc, "senza_valute": Rc_nv, "msci": mw})
    anni = ((1 + anni).groupby(anni.index.year).prod() - 1).loc[:2025]
    anni.to_csv(OUT / "rendimenti_annuali_eur.csv")
    summ["anni_peggiori_msci"] = {str(y): anni.loc[y].round(4).to_dict() for y in anni["msci"].nsmallest(5).index}
    summ["correlazioni_mensili"] = {"certificati_vs_ideale": float(Rc.corr(Ri)), "senza_valute_vs_ideale": float(Rc_nv.corr(Ri_nv)),
                                    "certificati_vs_msci": float(Rc.corr(mw.reindex(Rc.index)))}
    pd.DataFrame({"ideale": Ri, "certificati": Rc, "ideale_senza_valute": Ri_nv, "certificati_senza_valute": Rc_nv,
                  "msci_world_eur": mw}).to_csv(OUT / "rendimenti_mensili_eur.csv")
    json.dump(summ, open(OUT / "summary.json", "w"), indent=1, default=float)

    grafico_crescita({"Stesso modello con i future (riferimento)": Ri, "Con i certificati Fineco": Rc,
                      "Con i certificati, senza valute": Rc_nv, "MSCI World in euro": mw.reindex(Ri.index)})
    s = scomp["con_valute"]
    grafico_perdite([("Spread\ndenaro-lettera", s["spread"]), ("Costi dei prodotti\n(finanziamento, ETP)", s["costi_prodotto"]),
                     ("Leva giornaliera,\ndividendi, liquidità", s["resto"])], s["ideale"], s["certificati"],
                    "Dove si perde il rendimento passando dai future ai certificati (2000-2026)", "02_dove_si_perde.png")
    grafico_leva(summ["leva_giornaliera_sp500_30pct"])
    grafico_capitali({k: v for k, v in cap.items()})
    print(json.dumps({k: summ[k] for k in ["principale", "senza_valute", "senza_obbligazioni", "preciso", "fc_economica",
                                           "scomposizione", "vol_obiettivo_senza_valute", "leva_giornaliera_sp500_30pct",
                                           "msci_world_eur", "anni_peggiori_msci", "correlazioni_mensili"]}, indent=1, default=float))
    print(json.dumps({"capitale": cap, "capitale_senza_valute": cap_nv}, indent=1, default=float))


if __name__ == "__main__":
    main()
