"""
SmartMoneyLab - Trend following - caricamento dati (universo lungo multi-asset + azioni singole)

Restituisce, per ogni strumento:
  - rendimenti GIORNALIERI totali (quando esistono), usati per stimare la volatilita'
  - rendimenti MENSILI totali (sempre), usati per segnali e P&L
Convenzioni (v0, dichiarate nella nota di ricerca):
  - rendimento nominale in valuta locale dello strumento (come un future: niente cambio)
  - indici di prezzo + dividendo figurato costante; S&P 500 e MSCI World total return veri; DAX e' gia' TR
  - Treasury e Bund: total return di un titolo alla pari a scadenza costante ricostruito dai rendimenti
  - valute: rendimento in USD di chi tiene la valuta estera (solo variazione del cambio, niente carry)
  - materie prime: prezzi spot (petrolio, agricole) o future continui Yahoo (argento, rame): limite dichiarato
"""
from __future__ import annotations

import importlib.util
from pathlib import Path

import numpy as np
import pandas as pd

S = Path(__file__).resolve().parent
REPO = S.parents[1]
DATA = REPO / "data"
FINE = "2026-06-30"   # ultimo mese comune a tutte le serie

_sp = importlib.util.spec_from_file_location("lev", REPO / "scripts" / "qual-e-il-livello-di-leva-piu-efficiente.py")
LEV = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(LEV)


# ------------------------------------------------------------------ lettori
def yahoo(path, col="Close") -> pd.Series:
    d = pd.read_csv(path, parse_dates=["Date"]).set_index("Date")
    s = pd.to_numeric(d[col], errors="coerce").dropna()
    s.index = pd.to_datetime(s.index).tz_localize(None)
    s = s[s > 0]
    return s[~s.index.duplicated()].sort_index()


def fred(path) -> pd.Series:
    d = pd.read_csv(path)
    d.columns = ["d", "v"]
    s = pd.to_numeric(d["v"], errors="coerce")
    s.index = pd.to_datetime(d["d"])
    return s.dropna().sort_index()


def mensile_da_giornaliero(r: pd.Series) -> pd.Series:
    m = (1 + r).groupby(r.index.to_period("M")).prod() - 1
    m.index = m.index.to_timestamp()
    return m


def mensile_da_livelli(s: pd.Series) -> pd.Series:
    s = s.copy(); s.index = s.index.to_period("M").to_timestamp()
    s = s[~s.index.duplicated(keep="last")]
    return s.pct_change().dropna()


# ------------------------------------------------------------------ obbligazioni
def _prezzo_pari(y_old, y_new, M):
    """Prezzo (per 100) di un titolo emesso alla pari al rendimento y_old, rivalutato a y_new.
    Cedola semestrale, scadenza M anni (approssimazione: scadenza residua costante)."""
    c = y_old / 2
    n = int(round(2 * M))
    k = np.arange(1, n + 1)
    disc = (1 + y_new[:, None] / 2) ** (-k[None, :])
    return 100 * (c[:, None] * disc).sum(1) + 100 * disc[:, -1]


def bond_tr(yields_pct: pd.Series, M: float, giornaliero=True) -> pd.Series:
    y = (yields_pct / 100).dropna()
    y_old, y_new = y.shift(1).values[1:], y.values[1:]
    dt = np.diff(y.index.values).astype("timedelta64[D]").astype(float) / 365.25
    prezzo = _prezzo_pari(y_old, y_new, M) / 100 - 1
    carry = y_old * dt
    return pd.Series(prezzo + carry, index=y.index[1:])


# ------------------------------------------------------------------ universo multi-asset
DIV = {  # dividendo figurato annuo per gli indici di solo prezzo (ordini di grandezza storici)
    "Nikkei 225": 0.015, "FTSE 100": 0.035, "Hang Seng": 0.030, "TSX Canada": 0.028,
    "ASX Australia": 0.040, "CAC 40": 0.030, "SMI Svizzera": 0.025, "IBEX 35": 0.035,
}
FILE_IDX = {
    "Nikkei 225": "Indici_singolo_paese/nikkei_historical.csv",
    "FTSE 100": "Indici_singolo_paese/FTSE100_historical.csv",
    "Hang Seng": "Indici_singolo_paese/HK_historical.csv",
    "TSX Canada": "Indici_singolo_paese/Canada.csv",
    "ASX Australia": "Indici_singolo_paese/AUSTRALIA.csv",
    "CAC 40": "Indici_singolo_paese/CAC40.csv",
    "SMI Svizzera": "Indici_singolo_paese/SVIZZERA.csv",
    "IBEX 35": "Indici_singolo_paese/SPAGNA.csv",
}


def universo_multiasset():
    """Ritorna (classe -> {nome: (r_giornalieri or None, r_mensili)}), tbill mensile."""
    out = {"azioni": {}, "obbligazioni": {}, "valute": {}, "materie_prime": {}}

    # --- azioni
    spx = LEV.load_sp500_tr_daily(); out["azioni"]["S&P 500"] = spx
    out["azioni"]["Nasdaq Composite"] = LEV.load_nasdaq_tr_daily()
    for nome, f in FILE_IDX.items():
        r = yahoo(DATA / f).pct_change().dropna() + DIV[nome] / 252
        out["azioni"][nome] = r
    out["azioni"]["DAX"] = yahoo(DATA / "Indici_singolo_paese/DAX_historical.csv").pct_change().dropna()

    # --- obbligazioni (Treasury giornalieri, Bund mensile)
    out["obbligazioni"]["Treasury 2a"] = bond_tr(fred(DATA / "Bonds/DGS2 (1).csv"), 2)
    out["obbligazioni"]["Treasury 5a"] = bond_tr(fred(DATA / "Bonds/DGS5 (1).csv"), 5)
    out["obbligazioni"]["Treasury 10a"] = bond_tr(fred(DATA / "Bonds/DGS10.csv"), 10)
    out["obbligazioni"]["Treasury 30a"] = bond_tr(fred(DATA / "Bonds/DGS30_fred_1977.csv"), 30)
    de = fred(DATA / "Bonds/DE10Y_oecd_fred_1956.csv")
    de.index = de.index.to_period("M").to_timestamp()
    out["obbligazioni"]["Bund 10a"] = ("M", bond_tr(de, 10))

    # --- valute: rendimento in USD di chi tiene la valuta estera
    def per_usd(code):     # quotate valuta estera per 1 USD
        s = fred(DATA / f"Valute/{code}.csv"); s = s[s > 0]
        return (s.shift(1) / s - 1).dropna()

    def usd_per(code):     # quotate USD per 1 unita' estera
        s = fred(DATA / f"Valute/{code}.csv"); s = s[s > 0]
        return s.pct_change().dropna()

    out["valute"]["Yen"] = per_usd("DEXJPUS")
    out["valute"]["Franco svizzero"] = per_usd("DEXSZUS")
    out["valute"]["Dollaro canadese"] = per_usd("DEXCAUS")
    out["valute"]["Sterlina"] = usd_per("DEXUSUK")
    out["valute"]["Dollaro australiano"] = usd_per("DEXUSAL")
    dem = fred(DATA / "Valute/EXGEUS (1).csv"); dem.index = dem.index.to_period("M").to_timestamp()
    eur_pre = (dem.shift(1) / dem - 1).dropna()
    eur_pre = eur_pre[eur_pre.index < "1999-01-01"]
    eur_d = usd_per("DEXUSEU (1)")
    out["valute"]["Euro (marco prima del 1999)"] = ("MIX", eur_pre, eur_d)

    # --- materie prime
    gf = pd.read_csv(DATA / "Gold/Gold_Futures_Historical.csv", encoding="utf-8-sig")
    gf["Date"] = pd.to_datetime(gf["Date"], format="%m/%d/%Y")
    gf = gf.set_index("Date")["Price"].astype(str).str.replace(",", "").astype(float).sort_index()
    gld = yahoo(DATA / "Gold/yf_proxy_gld_gold.csv", "AdjClose")
    g26 = yahoo(DATA / "Gold/Gold_2025_2026.csv")
    gold_d = pd.concat([gf.pct_change().dropna(),
                        gld.pct_change().dropna(),
                        g26.pct_change().dropna().loc["2025-12-31":]]).sort_index()
    gold_d = gold_d[~gold_d.index.duplicated(keep="first")]
    gm = pd.read_csv(DATA / "Gold/gold_monthly.csv"); gm.index = pd.to_datetime(gm["Date"]); gm = gm["Price"]
    gold_m_gap = mensile_da_livelli(gm).loc["1994-12-01":"2004-11-01"]
    out["materie_prime"]["Oro"] = ("MIXD", gold_d, gold_m_gap)

    wti = fred(DATA / "Materie_prime/Crude Oil Prices_WTI_USD.csv")
    wti = wti.where(wti > 0).ffill()          # 20 aprile 2020: prezzo spot negativo, neutralizzato
    out["materie_prime"]["Petrolio WTI (spot)"] = wti.pct_change().dropna()
    out["materie_prime"]["Argento"] = yahoo(DATA / "Materie_prime/Silver.csv").pct_change().dropna()
    cu_d = yahoo(DATA / "Materie_prime/Copper.csv").pct_change().dropna()
    cu_m = fred(DATA / "Materie_prime/CopperHistorical.csv")
    out["materie_prime"]["Rame"] = ("MIXD", cu_d, mensile_da_livelli(cu_m).loc[:"2000-08-01"])
    for code, nome in [("PCOFFOTMUSDM", "Caffe' (spot FMI)"), ("PWHEAMTUSDM", "Grano (spot FMI)"),
                       ("PMAIZMTUSDM", "Mais (spot FMI)"), ("PSUGAISAUSDM", "Zucchero (spot FMI)")]:
        out["materie_prime"][nome] = ("M", mensile_da_livelli(fred(DATA / f"Materie_prime/{code}.csv")))

    # --- T-bill 3 mesi -> rendimento mensile
    tb = fred(DATA / "Bonds/DTB3.csv") / 100
    tb = tb.resample("MS").mean() / 12
    return _normalizza(out), tb


def _normalizza(out):
    """Per ogni strumento produce (daily or None, monthly)."""
    norm = {}
    for cl, d in out.items():
        norm[cl] = {}
        for nome, v in d.items():
            if isinstance(v, pd.Series):
                norm[cl][nome] = (v, mensile_da_giornaliero(v))
            elif v[0] == "M":
                norm[cl][nome] = (None, v[1])
            elif v[0] == "MIX":      # mensile prima, giornaliero dopo
                m = pd.concat([v[1], mensile_da_giornaliero(v[2])]).sort_index()
                norm[cl][nome] = (v[2], m[~m.index.duplicated(keep="last")])
            elif v[0] == "MIXD":     # giornaliero con buchi riempiti da mensile
                md = mensile_da_giornaliero(v[1])
                m = pd.concat([md, v[2][~v[2].index.isin(md.index)]]).sort_index()
                norm[cl][nome] = (v[1], m)
    return norm


SERIE_MEDIA_MENSILE = ["Bund 10a", "Caffe' (spot FMI)", "Grano (spot FMI)", "Mais (spot FMI)", "Zucchero (spot FMI)"]


def universo_pulito():
    """Universo ufficiale v0: solo serie di fine periodo (esclude le medie mensili, vedi nota 02)."""
    univ, tb = universo_multiasset()
    u = {c: {n: v for n, v in d.items() if n not in SERIE_MEDIA_MENSILE} for c, d in univ.items()}
    rd, rm = u["valute"]["Euro (marco prima del 1999)"]
    u["valute"]["Euro (marco prima del 1999)"] = (rd, rm.loc["1999-01-01":])
    rd, rm = u["materie_prime"]["Rame"]
    u["materie_prime"]["Rame"] = (rd, rm.loc["2000-09-01":])
    rd, rm = u["materie_prime"]["Oro"]
    u["materie_prime"]["Oro"] = (rd, rm[~((rm.index >= "1994-12-01") & (rm.index <= "2004-11-01"))])
    return u, tb


# ------------------------------------------------------------------ azioni singole
CORREZIONI = {  # rendimenti giornalieri riconosciuti come errori di dati Yahoo (operazioni sul capitale non rettificate)
    "ISP_MI": ["2003-04-22"], "XRX": ["2017-01-03"], "BP": ["1969-06-04"],
}
RAPPORTI_SPLIT = [-0.5, -2 / 3, -0.75, 1.0, 2.0]


def azioni_singole():
    out, log = {}, []
    for f in sorted((DATA / "Single_stocks" / "trend").glob("*.csv")):
        tk = f.stem
        r = yahoo(f).pct_change().dropna()
        for d in CORREZIONI.get(tk, []):
            if pd.Timestamp(d) in r.index:
                log.append(f"{tk} {d}: {r[d]:+.1%} neutralizzato (correzione manuale)"); r[d] = 0.0
        for d, v in r.items():
            if any(abs(v - k) < 0.01 for k in RAPPORTI_SPLIT):
                log.append(f"{tk} {d.date()}: {v:+.1%} neutralizzato (frazionamento non rettificato)"); r[d] = 0.0
        out[tk] = (r, mensile_da_giornaliero(r))
    return out, log
