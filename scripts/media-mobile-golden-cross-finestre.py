"""
SmartMoneyLab - Trend long-only con ETF a leva: finestre mobili di 10 anni e correlazione con il comprare e tenere.

Strategie: media mobile 10 mesi con ETF 1,5x e 2x, golden cross 50/200 con ETF 2x (liquidita' quando fuori).
Riferimenti: comprare e tenere 1x e, per controllo, comprare e tenere 1,5x e 2x senza filtro.
Mercati: S&P 500, Nasdaq-100, MSCI World, dal 1990 (prima l'autocorrelazione giornaliera gonfia la leva).
Uso: python scripts/media-mobile-golden-cross-finestre.py [dal]   (default 1990-01-01)
"""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

S = Path(__file__).resolve().parent
_sp = importlib.util.spec_from_file_location("lev", S / "media-mobile-golden-cross-leva.py")
argv = sys.argv; sys.argv = [argv[0]]
LV = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(LV)
sys.argv = argv
X = LV.X
DAL = sys.argv[1] if len(sys.argv) > 1 else "1990-01-01"
ANNI, PASSO = 10, 3


def mercati():
    dati = X.indici()
    ndx = X.D.yahoo(X.D.REPO / "ricerca/trend-following/Nasdaq 100.csv").loc[:X.FINE]
    rn = ndx.pct_change().dropna() + 0.008 / 252
    dati["Nasdaq 100"] = (ndx.loc[rn.index], rn, X.giornaliero(X.tasso_usa(), rn.index))
    return {k: dati[k] for k in ["S&P 500", "Nasdaq 100", "MSCI World"]}


def serie(p, r, cash):
    """Rendimenti giornalieri di tutte le versioni, sullo stesso periodo."""
    reg = {"MA10": X.pos_mensile(p, 10), "GC": X.pos_incrocio(p, 50, 200)}
    inizio = max(max(x.first_valid_index() for x in reg.values()), pd.Timestamp(DAL))
    rr, cc = r.loc[inizio:], cash.loc[inizio:]
    out = {"Comprare e tenere 1x": rr,
           "Comprare e tenere 1,5x": LV.etf_leva(rr, cc, 1.5),
           "Comprare e tenere 2x": LV.etf_leva(rr, cc, 2.0)}
    for nome, k, L in [("Media 10 mesi 1x", "MA10", 1.0), ("Media 10 mesi 1,5x", "MA10", 1.5),
                       ("Media 10 mesi 2x", "MA10", 2.0), ("Golden cross 2x", "GC", 2.0)]:
        R, _, _ = LV.con_regola(reg[k].loc[inizio:], LV.etf_leva(rr, cc, L), cc)
        out[nome] = R
    return pd.DataFrame(out).dropna(), cc


def finestre(Rd, cash):
    m = (1 + Rd).resample("ME").prod() - 1
    c = (1 + cash).resample("ME").prod() - 1
    n = ANNI * 12; righe = []
    for i in range(0, len(m) - n + 1, PASSO):
        w = m.iloc[i:i + n]; cw = c.reindex(w.index)
        v = (1 + w).cumprod()
        cg = v.iloc[-1] ** (1 / ANNI) - 1
        dd = (v / v.cummax() - 1).min()
        ex = w.sub(cw, axis=0)
        sh = ex.mean() / ex.std() * np.sqrt(12)
        riga = {"inizio": w.index[0], "fine": w.index[-1]}
        for k in m.columns:
            riga[f"{k}|cagr"], riga[f"{k}|mdd"], riga[f"{k}|sharpe"] = cg[k], dd[k], sh[k]
            riga[f"{k}|corr"] = float(w[k].corr(w["Comprare e tenere 1x"]))
        righe.append(riga)
    return pd.DataFrame(righe)


def sintesi(f, nomi):
    out = {"n_finestre": len(f), "prima": str(f.inizio.iloc[0].date()), "ultima": str(f.inizio.iloc[-1].date())}
    b = "Comprare e tenere 1x"
    for k in nomi:
        d = f[f"{k}|cagr"] - f[f"{b}|cagr"]
        out[k] = {
            "cagr_mediana": float(f[f"{k}|cagr"].median()), "cagr_p5": float(f[f"{k}|cagr"].quantile(0.05)),
            "cagr_min": float(f[f"{k}|cagr"].min()), "cagr_max": float(f[f"{k}|cagr"].max()),
            "mdd_mediana": float(f[f"{k}|mdd"].median()), "mdd_peggiore": float(f[f"{k}|mdd"].min()),
            "sharpe_mediana": float(f[f"{k}|sharpe"].median()),
            "batte_rendimento": float((d > 0).mean()), "diff_mediana": float(d.median()),
            "diff_p10": float(d.quantile(0.1)), "diff_p90": float(d.quantile(0.9)),
            "mdd_migliore": float((f[f"{k}|mdd"] > f[f"{b}|mdd"]).mean()),
            "sharpe_migliore": float((f[f"{k}|sharpe"] > f[f"{b}|sharpe"]).mean()),
            "corr_mediana": float(f[f"{k}|corr"].median()),
            "finestra_peggiore_vs_bh": str(f.loc[d.idxmin(), "inizio"].date()), "diff_peggiore": float(d.min()),
        }
    return out


def correlazioni(Rd):
    m = (1 + Rd).resample("ME").prod() - 1
    b = m["Comprare e tenere 1x"]
    su, giu = b > 0, b < 0
    out = {}
    for k in m.columns:
        if k == "Comprare e tenere 1x":
            continue
        s = m[k]
        out[k] = {"corr": float(s.corr(b)),
                  "beta_mesi_positivi": float(np.polyfit(b[su], s[su], 1)[0]),
                  "beta_mesi_negativi": float(np.polyfit(b[giu], s[giu], 1)[0]),
                  "media_nei_10pct_mesi_peggiori": float(s[b <= b.quantile(0.1)].mean()),
                  "bh_nei_10pct_mesi_peggiori": float(b[b <= b.quantile(0.1)].mean()),
                  "media_nei_10pct_mesi_migliori": float(s[b >= b.quantile(0.9)].mean()),
                  "bh_nei_10pct_mesi_migliori": float(b[b >= b.quantile(0.9)].mean()),
                  "corr_36m_min": float(s.rolling(36).corr(b).min()), "corr_36m_max": float(s.rolling(36).corr(b).max())}
    return out


def main():
    res = {"dal": DAL, "anni_finestra": ANNI}
    nomi = ["Comprare e tenere 1,5x", "Comprare e tenere 2x", "Media 10 mesi 1x", "Media 10 mesi 1,5x",
            "Media 10 mesi 2x", "Golden cross 2x"]
    for mk, (p, r, cash) in mercati().items():
        Rd, cc = serie(p, r, cash)
        f = finestre(Rd, cc)
        f.to_csv(X.OUT / f"finestre_{mk.replace(' ', '_').replace('&', '')}_{DAL[:4]}.csv", index=False)
        s = sintesi(f, nomi)
        c = correlazioni(Rd)
        tot = {k: X.metr(Rd[k], cc) for k in Rd.columns}
        res[mk] = {"periodo_intero": tot, "finestre": s, "correlazioni": c}
        b = s
        print(f"\n=== {mk}: {s['n_finestre']} finestre di 10 anni, inizio da {s['prima']} a {s['ultima']} ===")
        x0 = f["Comprare e tenere 1x|cagr"]
        print(f"  {'Comprare e tenere 1x':24} rend mediano {x0.median():6.2%}  p5 {x0.quantile(.05):6.2%}  min {x0.min():6.2%}  "
              f"mdd mediano {f['Comprare e tenere 1x|mdd'].median():6.1%}  peggiore {f['Comprare e tenere 1x|mdd'].min():6.1%}  "
              f"sharpe med {f['Comprare e tenere 1x|sharpe'].median():.2f}")
        for k in nomi:
            z = s[k]
            print(f"  {k:24} rend mediano {z['cagr_mediana']:6.2%}  p5 {z['cagr_p5']:6.2%}  min {z['cagr_min']:6.2%}  "
                  f"mdd mediano {z['mdd_mediana']:6.1%}  peggiore {z['mdd_peggiore']:6.1%}  sharpe med {z['sharpe_mediana']:.2f} | "
                  f"batte B&H {z['batte_rendimento']:4.0%} (diff med {z['diff_mediana']:+.2%}, p10 {z['diff_p10']:+.2%}, p90 {z['diff_p90']:+.2%}), "
                  f"mdd migliore {z['mdd_migliore']:4.0%}, sharpe migliore {z['sharpe_migliore']:4.0%}, "
                  f"peggiore finestra dal {z['finestra_peggiore_vs_bh']} ({z['diff_peggiore']:+.2%})")
        print("  correlazione mensile con il B&H 1x:")
        for k, z in c.items():
            print(f"    {k:24} corr {z['corr']:.2f}  beta mesi + {z['beta_mesi_positivi']:.2f}  beta mesi - {z['beta_mesi_negativi']:.2f}  "
                  f"10% mesi peggiori {z['media_nei_10pct_mesi_peggiori']:+.2%} (B&H {z['bh_nei_10pct_mesi_peggiori']:+.2%})  "
                  f"10% migliori {z['media_nei_10pct_mesi_migliori']:+.2%} (B&H {z['bh_nei_10pct_mesi_migliori']:+.2%})  "
                  f"corr 36m {z['corr_36m_min']:.2f}..{z['corr_36m_max']:.2f}")
        # finestre per anno di inizio (gennaio)
        g = f[f.inizio.dt.month == 1].set_index(f[f.inizio.dt.month == 1].inizio.dt.year)
        cols = ["Comprare e tenere 1x", "Media 10 mesi 1,5x", "Media 10 mesi 2x", "Golden cross 2x"]
        print("  rendimento annuo per finestra che inizia a gennaio di:")
        print((g[[f"{k}|cagr" for k in cols]] * 100).round(1).rename(columns=lambda x: x.split("|")[0]).to_string())
    json.dump(res, open(X.OUT / f"finestre_leva_{DAL[:4]}.json", "w"), indent=1, default=str)


if __name__ == "__main__":
    main()
