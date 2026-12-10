"""
SmartMoneyLab - Trend following - Esperimento A: il sistema realizzato con certificati Fineco (investitore in EUR)

Universo "replicabile Fineco" (dal 1999, in euro):
  azioni    : S&P 500 (prezzo), Nasdaq 100 (prezzo), DAX           -> certificati a leva fissa 7x long/short
  materie   : oro (GLD), argento (SLV), petrolio (USO)            -> certificati a leva fissa 4x long/short (sottostante future)
  valute    : EUR/USD, GBP/USD, EUR/JPY, EUR/GBP                   -> turbo, leva iniziale 10x, rinnovati ogni mese
  obblig.   : Treasury 10 anni (opzionale)                        -> ETP WisdomTree 3TYL / 3TYS (3x, commissione Fineco)
Formula leva fissa (Nota Informativa Fineco 2026, par. 4.8.1):
  C(N) = C(N-1) * FX(N-1)/FX(N) * [1 - (|L|-1)*FC*nd/365] * [1 + L*(U(N)/U(N-1)-1)], soglia di estinzione 0,01 EUR
  FC prudente  : (|L|-1)*FC = 13%/anno per il 7x (condizioni definitive), in proporzione per altre leve
  FC economico : long = commissione + tasso, short = commissione - tasso (tasso SOFR/Fed Funds, Euribor per il DAX)
Liquidita' non investita: ETF monetario tipo XEON (Euribor 3m - 0,15% - TER 0,10%).
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dati as D
import motore as E

RIC = D.REPO / "ricerca" / "trend-following"
INIZIO, FINE = "1999-01-04", "2026-06-30"

PROD = {  # nome: classe, tipo, leva, spread (% del prezzo, denaro-lettera), valuta del sottostante
    "S&P 500":    dict(cl="azioni", tipo="lf", L=7, spread=0.005, ccy="USD"),
    "Nasdaq 100": dict(cl="azioni", tipo="lf", L=7, spread=0.006, ccy="USD"),
    "DAX":        dict(cl="azioni", tipo="lf", L=7, spread=0.005, ccy="EUR"),
    "Oro":        dict(cl="materie_prime", tipo="lf", L=4, spread=0.015, ccy="USD"),
    "Argento":    dict(cl="materie_prime", tipo="lf", L=4, spread=0.015, ccy="USD"),
    "Petrolio":   dict(cl="materie_prime", tipo="lf", L=4, spread=0.015, ccy="USD"),
    "EUR/USD":    dict(cl="valute", tipo="turbo", L=10, spread=0.015, q="USD"),
    "GBP/USD":    dict(cl="valute", tipo="turbo", L=10, spread=0.015, q="USD"),
    "EUR/JPY":    dict(cl="valute", tipo="turbo", L=10, spread=0.030, q="JPY"),
    "EUR/GBP":    dict(cl="valute", tipo="turbo", L=10, spread=0.015, q="GBP"),
    "Treasury 10a": dict(cl="obbligazioni", tipo="etp", L=3, spread=0.004, ccy="USD"),
}
COMM_TURBO = 0.01      # costo annuo implicito del turbo (sul nozionale finanziato)
FEE_ETP = 0.0297     # 0,30% di commissione + 2,67% di costi impliciti, calibrato sui prezzi reali di 3TYL 2015-2026
COMM_LF_ECON = 0.005


# ------------------------------------------------------------------ dati giornalieri
def _calendario():
    return pd.bdate_range(INIZIO, FINE)


def _px(s, cal, limit=7):
    s = s[~s.index.duplicated()].sort_index()
    return s.reindex(s.index.union(cal)).ffill(limit=limit).reindex(cal)


def carica():
    cal = _calendario()
    nd = pd.Series(np.diff(np.r_[cal[0].value - 3 * 86400e9, cal.asi8]) / 86400e9, index=cal)  # giorni di calendario
    # tassi
    usd = D.fred(RIC / "SOFR.csv").combine_first(D.fred(RIC / "DFF (1).csv")) / 100
    usd = _px(usd, cal)
    eu = pd.read_csv(D.DATA / "mutuo-fisso-o-variabile/Euribor 3-month - Historical close, average of observations through period, Euro area, Monthly.csv")
    eu = pd.Series(pd.to_numeric(eu.iloc[:, -1], errors="coerce").values / 100, index=pd.to_datetime(eu.iloc[:, 0]))
    eur = _px(eu, cal, limit=40)
    # cambi
    eurusd = _px(D.fred(D.DATA / "Valute/DEXUSEU (1).csv"), cal)          # USD per EUR
    usdjpy = _px(D.fred(D.DATA / "Valute/DEXJPUS.csv"), cal)
    gbpusd = _px(D.fred(D.DATA / "Valute/DEXUSUK.csv"), cal)
    fx = pd.DataFrame({"EUR/USD": eurusd, "GBP/USD": gbpusd, "EUR/JPY": eurusd * usdjpy, "EUR/GBP": eurusd / gbpusd})
    # sottostanti (prezzi)
    spx = _px(D.yahoo(D.DATA / "Sp500/Sp500_daily_1927_GSPC.csv"), cal)
    ndx = _px(D.yahoo(RIC / "Nasdaq 100.csv"), cal)
    dax = _px(D.yahoo(D.DATA / "Indici_singolo_paese/DAX_historical.csv"), cal)
    rf_d = usd * nd / 360
    gld = D.yahoo(D.DATA / "Gold/yf_proxy_gld_gold.csv", "AdjClose")
    g26 = D.yahoo(D.DATA / "Gold/Gold_2025_2026.csv")
    r_gold = pd.concat([gld.pct_change().dropna(), g26.pct_change().dropna().loc["2025-12-31":]])
    r_gold = r_gold[~r_gold.index.duplicated()]
    slv = D.yahoo(RIC / "Argento(SLV).csv"); uso = D.yahoo(RIC / "Futures_petrolio(USO).csv")
    U = pd.DataFrame({
        "S&P 500": spx.pct_change(), "Nasdaq 100": ndx.pct_change(), "DAX": dax.pct_change(),
        # da ETF fisico/future a rendimento di prezzo del future: + commissione ETF - tasso a breve
        "Oro": _px((1 + r_gold).cumprod(), cal).pct_change() + 0.004 * nd / 365 - rf_d,
        "Argento": _px(slv, cal).pct_change() + 0.005 * nd / 365 - rf_d,
        "Petrolio": _px(uso, cal).pct_change() + 0.0075 * nd / 365 - rf_d,
    })
    U.loc[_px(slv, cal).isna(), "Argento"] = np.nan
    U.loc[_px(uso, cal).isna(), "Petrolio"] = np.nan
    U.loc[U.index < "2004-11-19", "Oro"] = np.nan
    for c in fx.columns:
        U[c] = fx[c].pct_change()
    # il future sul decennale ha duration ~6-7 anni: il Treasury a 7 anni lo replica meglio (validazione su 3TYL)
    tr10 = D.bond_tr(D.fred(D.DATA / "Bonds/DGS7_fred_1969.csv"), 7)
    tr10 = _px((1 + tr10).cumprod(), cal).pct_change()
    U["Treasury 10a"] = tr10
    U = U.iloc[1:]
    return dict(cal=cal[1:], nd=nd.iloc[1:], usd=usd.iloc[1:], eur=eur.iloc[1:], fx=fx.iloc[1:],
                eurusd=eurusd.iloc[1:], U=U, rf_d=rf_d.iloc[1:])


# ------------------------------------------------------------------ fattori giornalieri dei prodotti
def fattori(d, fc_mode="prudente"):
    U, nd, eurusd = d["U"], d["nd"], d["eurusd"]
    fxf_usd = eurusd.shift(1) / eurusd
    out = {}
    for n, p in PROD.items():
        if p["tipo"] == "turbo":
            continue
        u = U[n]
        fxf = fxf_usd if p["ccy"] == "USD" else 1.0
        L = p["L"]
        if p["tipo"] == "lf":
            rate = (d["usd"] if p["ccy"] == "USD" else d["eur"]).clip(lower=0)
            if fc_mode == "prudente":
                fl = fs = 0.13 * (L - 1) / 6 * nd / 365
            else:
                fl = (L - 1) * (COMM_LF_ECON + rate) * nd / 365
                fs = (L - 1) * (COMM_LF_ECON - rate) * nd / 365
            out[(n, 1)] = fxf * (1 - fl) * (1 + L * u)
            out[(n, -1)] = fxf * (1 - fs) * (1 - L * u)
        else:  # ETP 3x su future del Treasury: L*(TR - rf) + rf - commissione
            rf = d["rf_d"]; fee = FEE_ETP * nd / 365
            out[(n, 1)] = fxf * (1 + L * (u - rf) + rf - fee)
            out[(n, -1)] = fxf * (1 - L * (u - rf) + rf - fee)
    return pd.DataFrame(out)


# ------------------------------------------------------------------ segnali e pesi (sul sottostante)
def pesi(d, orizzonti=(1, 3, 12), con_bond=True, vol_target=0.10):
    U = d["U"]
    univ = {}
    for n, p in PROD.items():
        if p["cl"] == "obbligazioni" and not con_bond:
            continue
        r = U[n].dropna()
        univ.setdefault(p["cl"], {})[n] = (r, D.mensile_da_giornaliero(r))
    M, V, cls = E.pannelli(univ, fine=FINE)
    tb = (d["eur"].resample("MS").mean() / 12)
    X = M.sub(tb.reindex(M.index).ffill(), axis=0)
    s, r12 = E.segnali(M, orizzonti=orizzonti)
    W = E.scala_portafoglio(E.pesi_grezzi(s, r12, V, cls), X, V, vol_target=vol_target)
    return W, M, cls


def ideale(W, M, d):
    """Stesso portafoglio realizzato con future (riferimento): EUR a breve + somma w * rendimento in eccesso."""
    rf_usd = d["usd"].resample("MS").mean() / 12; rf_eur = d["eur"].resample("MS").mean() / 12
    div = {"S&P 500": 0.020, "Nasdaq 100": 0.008}
    X = pd.DataFrame(index=M.index)
    for n in M.columns:
        p = PROD[n]
        if p["cl"] == "azioni":
            X[n] = M[n] + div.get(n, 0) / 12 - (rf_usd if p["ccy"] == "USD" else rf_eur).reindex(M.index)
        elif p["cl"] == "obbligazioni":
            X[n] = M[n] - rf_usd.reindex(M.index)
        else:
            X[n] = M[n]          # materie prime gia' come future; valute senza carry (scelta v0)
    Wl = W.shift(1).fillna(0)
    costi = (W.diff().abs() * 0.0003).sum(1).shift(1).fillna(0)
    return rf_eur.reindex(M.index) + (Wl * X.fillna(0)).sum(1) - costi


# ------------------------------------------------------------------ simulazione del conto
def simula(d, W, capitale=None, fc_mode="prudente", roll_mese=9):
    """capitale None = nessun arrotondamento (capitale molto grande). Ritorna NAV giornaliero e log."""
    Fdf = fattori(d, fc_mode)
    F = {k: Fdf[k].values for k in Fdf.columns}
    cal = d["cal"]
    fxa = {c: d["fx"][c].values for c in d["fx"].columns}
    eurusd = d["eurusd"].values; nda = d["nd"].values
    CONV = {"USD": eurusd, "JPY": fxa["EUR/JPY"], "GBP": fxa["EUR/GBP"]}
    cash_r = ((d["eur"] - 0.0015).values - 0.0010) * d["nd"].values / 365
    nav0 = capitale or 100_000.0
    cash = nav0
    pos = {}      # nome -> dict(lato, unita, prezzo) per lf/etp ; dict(lato, q, K, val) per turbo
    fine_mese = set(pd.Series(cal, index=cal).groupby(cal.to_period("M")).max())
    navs, log = [], {"ordini": 0, "spread": 0.0, "commissioni": 0.0, "estinzioni": 0, "scalature": 0}
    Wm = W.copy(); Wm.index = Wm.index.to_period("M")

    def valore(n, p):
        return p["unita"] * p["prezzo"] if PROD[n]["tipo"] != "turbo" else p["val"]

    def costo_ordine(n, controvalore):
        c = 0.5 * PROD[n]["spread"] * controvalore
        log["spread"] += c; log["ordini"] += 1
        if PROD[n]["tipo"] == "etp":
            k = min(19.0, max(2.95, 0.0019 * controvalore)); log["commissioni"] += k; c += k
        return c

    for i, t in enumerate(cal):
        # 1) evoluzione giornaliera
        if i > 0:
            cash *= (1 + cash_r[i])
            for n, p in list(pos.items()):
                pr = PROD[n]
                if pr["tipo"] == "turbo":
                    S1 = fxa[n][i]
                    if np.isnan(S1) or p["val"] <= 0:
                        continue
                    p["K"] *= (1 + p["lato"] * COMM_TURBO * nda[i] / 365)
                    intr = p["q"] * (S1 - p["K"]) * p["lato"]            # valore in valuta di quotazione
                    conv = CONV[pr["q"]][i]
                    if intr <= 0:
                        p["val"] = 0.0; log["estinzioni"] += 1
                    else:
                        p["val"] = intr / conv
                else:
                    f = F[(n, p["lato"])][i]
                    if np.isnan(f) or p["prezzo"] <= 0.01:
                        continue
                    p["prezzo"] = max(0.01, p["prezzo"] * f)
                    if p["prezzo"] <= 0.01:
                        log["estinzioni"] += 1
        nav = cash + sum(valore(n, p) for n, p in pos.items())
        navs.append(nav)
        # 2) ribilanciamento a fine mese
        if t not in fine_mese:
            continue
        per = t.to_period("M")
        if per not in Wm.index:
            continue
        w = Wm.loc[per].fillna(0.0)
        # niente posizioni su sottostanti senza prezzo quel giorno
        w = w[[not np.isnan(fxa[n][i]) if PROD[n]["tipo"] == "turbo" else not np.isnan(F[(n, 1)][i]) for n in w.index]]
        w = w[(w != 0) & w.index.isin(PROD.keys())]
        # capitale richiesto e scala se supera il patrimonio
        req = sum(abs(w[n]) * nav / PROD[n]["L"] for n in w.index)
        k = min(1.0, 0.98 * nav / req) if req > 0 else 1.0
        if k < 1: log["scalature"] += 1
        roll = (t.month == roll_mese)
        nuove = {}
        for n in set(pos) | set(w.index):
            pr = PROD[n]
            tw = w.get(n, 0.0) * k
            lato = int(np.sign(tw))
            cap = abs(tw) * nav / pr["L"]           # capitale da mettere nel prodotto
            vecchia = pos.get(n)
            # chiusura totale se: lato cambia, turbo (scade ogni mese), rinnovo annuale, prodotto estinto, uscita
            chiudi = vecchia is not None and (lato != vecchia["lato"] or pr["tipo"] == "turbo" or (roll and pr["tipo"] == "lf")
                                              or (pr["tipo"] != "turbo" and vecchia["prezzo"] <= 0.01) or lato == 0)
            if chiudi:
                v = valore(n, vecchia); cash += v - costo_ordine(n, v); vecchia = None
            if lato == 0:
                continue
            if pr["tipo"] == "turbo":
                if capitale is not None and cap < 1.0:
                    continue
                S = fxa[n][i]
                if np.isnan(S):
                    continue
                expo = cap * pr["L"]
                conv = CONV[pr["q"]][i]
                q = expo * conv / S                    # unita' di valuta base controllate
                K = S * (1 - lato / pr["L"])
                cash -= cap + costo_ordine(n, cap)
                nuove[n] = dict(lato=lato, q=q, K=K, val=cap)
                continue
            prezzo = vecchia["prezzo"] if vecchia else (60.0 if pr["tipo"] == "etp" else 10.0)
            if capitale is None:
                unita = cap / prezzo
            else:
                unita = np.floor(cap / prezzo + 0.5)
            attuali = vecchia["unita"] if vecchia else 0.0
            delta = unita - attuali
            if abs(delta) > 1e-12:
                cv = abs(delta) * prezzo
                cash += -delta * prezzo - costo_ordine(n, cv)
            if unita > 0:
                nuove[n] = dict(lato=lato, unita=unita, prezzo=prezzo)
        pos = nuove
    nav = pd.Series(navs, index=cal)
    return nav, log


def metr(R, tb):
    return E.metriche(R.dropna(), tb)
