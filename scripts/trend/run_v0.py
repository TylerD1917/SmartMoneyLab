"""
SmartMoneyLab - Trend following - prima prova del sistema base (v0)
Uso: python scripts/trend/run_v0.py [multi|titoli|tutto]
Output: ricerca/trend-following/output/v0/
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dati as D
import motore as E

OUT = D.REPO / "ricerca" / "trend-following" / "output" / "v0"
OUT.mkdir(parents=True, exist_ok=True)
INIZIO = "1976-01-01"


def benchmark(tb):
    w = pd.read_csv(D.DATA / "Msci_world/MSCI_world_historical1969.csv"); w.columns = ["d", "v"]
    w.index = pd.to_datetime(w["d"], format="%m/%Y"); world = w["v"].astype(float).pct_change().dropna()
    t10 = D.mensile_da_giornaliero(D.bond_tr(D.fred(D.DATA / "Bonds/DGS10.csv"), 10))
    j = pd.concat([world, t10], axis=1).dropna()
    b6040 = 0.6 * j.iloc[:, 0] + 0.4 * j.iloc[:, 1]
    return world, b6040


def fmt(m):
    keys = ["cagr", "vol", "sharpe", "mdd", "calmar", "asimmetria", "corr_azionario",
            "rend_medio_mesi_peggiori_azionario", "posizioni_medie", "leva_lorda_media", "turnover_annuo", "costi_annui"]
    pctk = {"cagr", "vol", "mdd", "rend_medio_mesi_peggiori_azionario", "costi_annui"}
    return " | ".join(f"{k} {m[k]*100:.2f}%" if k in pctk else f"{k} {m[k]:.2f}" for k in keys if k in m)


def corri(nome, W, M, tb, cls, world, risultati, serie, costo_short=0.0):
    R, info = E.backtest(W, M, tb, cls, costo_short)
    R = R.loc[INIZIO:]
    m = E.metriche(R, tb, world, info)
    m["in_campione_1976_2012"] = E.metriche(R.loc[:"2012-12-31"], tb, world)
    m["fuori_campione_2013_2026"] = E.metriche(R.loc["2013-01-01":], tb, world)
    risultati[nome] = m; serie[nome] = R
    print(f"\n[{nome}] {m['inizio']} -> {m['fine']}\n   {fmt(m)}")
    print(f"   1976-2012: CAGR {m['in_campione_1976_2012']['cagr']*100:.2f}% Sharpe {m['in_campione_1976_2012']['sharpe']:.2f}"
          f" | 2013-2026: CAGR {m['fuori_campione_2013_2026']['cagr']*100:.2f}% Sharpe {m['fuori_campione_2013_2026']['sharpe']:.2f}"
          f" corr {m['fuori_campione_2013_2026']['corr_azionario']:.2f}")
    return R, info


def multiasset():
    univ, tb = D.universo_multiasset()
    M, V, cls = E.pannelli(univ)
    tbm = tb.reindex(M.index).ffill()
    X = M.sub(tbm, axis=0)
    world, b6040 = benchmark(tb)
    print("Strumenti e primo mese disponibile:")
    for c in ["azioni", "obbligazioni", "valute", "materie_prime"]:
        print(f"  {c}: " + ", ".join(f"{n} ({M[n].first_valid_index():%Y})" for n in cls[cls == c].index))
    s, r12 = E.segnali(M)
    s12, _ = E.segnali(M, solo12=True)
    res, ser = {}, {}
    varianti = {
        "base mensile": dict(s=s),
        "filtro soglia (3 orizzonti concordi)": dict(s=s, filtro="soglia"),
        "filtro top 8": dict(s=s, filtro="topN", N=8),
        "solo 12 mesi (MOP)": dict(s=s12),
        "senza scaling per volatilita'": dict(s=s, scala_vol=False),
    }
    pesi_base = None
    for nome, kw in varianti.items():
        sv = kw.pop("s")
        W = E.pesi_grezzi(sv, r12, V, cls, **kw)
        W = E.scala_portafoglio(W, X, V)
        if nome == "base mensile":
            pesi_base = W
        R, info = corri(nome, W, M, tb, cls, world, res, ser)
        if nome == "base mensile":
            info.to_csv(OUT / "multi_base_info.csv")
    for mesi, et in [(3, "trimestrale"), (6, "semestrale")]:
        corri(f"base {et}", E.ribilancia_ogni(pesi_base, mesi), M, tb, cls, world, res, ser)
    # contributo per classe (sistema base ristretto a una classe, riscalato al 10%)
    for c in ["azioni", "obbligazioni", "valute", "materie_prime"]:
        nomi = cls[cls == c].index
        W = E.pesi_grezzi(s[nomi], r12[nomi], V[nomi], cls[nomi])
        W = E.scala_portafoglio(W, X[nomi], V[nomi])
        corri(f"solo {c}", W, M[nomi], tb, cls[nomi], world, res, ser)
    for nome, b in [("BENCH MSCI World", world), ("BENCH 60/40", b6040)]:
        bb = b.loc[INIZIO:"2026-06-30"]
        m = E.metriche(bb, tb, world); res[nome] = m; ser[nome] = bb
        print(f"\n[{nome}]\n   {fmt(m)}")
    pd.DataFrame(ser).to_csv(OUT / "multi_rendimenti_mensili.csv")
    pesi_base.to_csv(OUT / "multi_pesi_base.csv")
    json.dump(res, open(OUT / "multi_summary.json", "w"), indent=1, default=float)


def titoli():
    univ_t, log = D.azioni_singole()
    print("Correzioni dati:\n  " + "\n  ".join(log))
    tb =D.fred(D.DATA / "Bonds/DTB3.csv") / 100
    tb = tb.resample("MS").mean() / 12
    M, V, cls = E.pannelli({"titoli": univ_t})
    tbm = tb.reindex(M.index).ffill()
    X = M.sub(tbm, axis=0)
    world, _ = benchmark(tb)
    s, r12 = E.segnali(M)
    res, ser = {}, {}
    for nome, kw in {"titoli base": {}, "titoli filtro soglia": dict(filtro="soglia"),
                     "titoli filtro top 10": dict(filtro="topN", N=10)}.items():
        W = E.pesi_grezzi(s, r12, V, cls, pesi_classi=False, **kw)
        W = E.scala_portafoglio(W, X, V, g_max=3.0)
        corri(nome, W, M, tb, cls, world, res, ser, costo_short=E.COSTO_PRESTITO_SHORT_TITOLI)
    # benchmark: buy & hold equipesato dei titoli disponibili (ribilanciato mensilmente), stesso universo
    disp = M.notna() & (M.notna().cumsum() > 12)
    ew = (M.where(disp)).mean(1).loc[INIZIO:"2026-06-30"]
    m = E.metriche(ew, tb, world); res["BENCH titoli equipesati buy & hold"] = m; ser["BENCH titoli equipesati"] = ew
    print(f"\n[BENCH titoli equipesati buy & hold]\n   {fmt(m)}")
    # stesso confronto a parita' di volatilita': trend riscalato alla vol del benchmark
    rb = ser["titoli base"]; k = ew.std() / rb.std()
    tbx = tb.reindex(rb.index).ffill()
    lev = tbx + k * (rb - tbx)
    m = E.metriche(lev, tb, world); res["titoli base a parita' di volatilita'"] = m
    print(f"\n[titoli base a parita' di volatilita' col benchmark, x{k:.2f}]\n   {fmt(m)}")
    nstart = M.notna().cumsum().gt(0).sum(1)
    print("\nTitoli disponibili:", {y: int(nstart.loc[f'{y}-01-01']) for y in [1976, 1990, 2000, 2010, 2020]})
    pd.DataFrame(ser).to_csv(OUT / "titoli_rendimenti_mensili.csv")
    json.dump(res, open(OUT / "titoli_summary.json", "w"), indent=1, default=float)


if __name__ == "__main__":
    q = sys.argv[1] if len(sys.argv) > 1 else "tutto"
    if q in ("multi", "tutto"): multiasset()
    if q in ("titoli", "tutto"): titoli()
