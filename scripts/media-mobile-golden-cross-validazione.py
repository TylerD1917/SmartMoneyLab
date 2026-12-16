"""
SmartMoneyLab - Trend long-only con ETF a leva: validazione su indici meno famosi (ETF 2x fittizi).

Stesse regole e stessi costi di scripts/media-mobile-golden-cross-finestre.py. Ogni indice nella sua valuta,
liquidita' al tasso a breve locale quando disponibile (Germania per l'area euro, USA per Hong Kong, Corea,
Cina e India, dove i tassi locali non sono in casa). Dividendi stimati costanti sugli indici di prezzo.
Periodo: dal 1990 o dal primo anno disponibile + 1 anno per i segnali.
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
LV, X = F.LV, F.X
D = X.D
TS = D.DATA / "Bonds" / "Tassi a breve"
IDX = D.DATA / "Indici_singolo_paese"
RIC = D.REPO / "ricerca" / "trend-long-only"

# nome: (file, dividendo annuo stimato, tasso)
INDICI = {
    "CAC 40": (IDX / "CAC40.csv", 0.030, "DE"), "IBEX 35": (IDX / "SPAGNA.csv", 0.035, "DE"),
    "Euro Stoxx 50": (RIC / "STOXX50E.csv", 0.032, "DE"), "DAX": (IDX / "DAX_historical.csv", 0.0, "DE"),
    "SMI": (IDX / "SVIZZERA.csv", 0.025, "CH"), "FTSE 100": (IDX / "FTSE100_historical.csv", 0.035, "GB"),
    "Nikkei 225": (IDX / "nikkei_historical.csv", 0.015, "JP"), "Hang Seng": (IDX / "HK_historical.csv", 0.030, "US"),
    "ASX 200": (IDX / "AUSTRALIA.csv", 0.040, "AU"), "TSX": (IDX / "Canada.csv", 0.028, "CA"),
    "KOSPI": (IDX / "SUDKOREA_historical.csv", 0.015, "US"), "Shanghai": (IDX / "SSE_historical.csv", 0.020, "US"),
    "Sensex": (RIC / "Sensex.csv", 0.013, "US"), "Russell 2000": (D.DATA / "Smallcaps/Russel200_historical.csv", 0.013, "US"),
}


def tassi():
    usa = X.tasso_usa()
    de = X.tasso_mensile(D.fred(TS / "IR3TIB01DEM156N_fred.csv"))
    ch = X.tasso_mensile(D.fred(TS / "IR3TIB01CHM156N.csv"))
    ch = ch.combine_first(de - 0.02).clip(lower=-0.01)       # prima del 1999: tasso tedesco meno 2 punti (stima)
    return {"US": usa, "DE": de, "CH": ch,
            "GB": X.tasso_mensile(D.fred(TS / "IR3TIB01GBM156N_fred.csv")),
            "JP": X.tasso_mensile(D.fred(TS / "IRSTCI01JPM156N_fred.csv"), D.fred(TS / "INTDSRJPM193N_fred.csv")),
            "AU": X.tasso_mensile(D.fred(TS / "IR3TIB01AUM156N.csv")),
            "CA": X.tasso_mensile(D.fred(TS / "IR3TIB01CAM156N.csv"))}


def main():
    t = tassi()
    righe, autoc = [], {}
    nomi = ["Comprare e tenere 2x", "Media 10 mesi 1x", "Media 10 mesi 1,5x", "Media 10 mesi 2x", "Golden cross 2x"]
    for nome, (f, div, tk) in INDICI.items():
        p = D.yahoo(f).loc[:X.FINE]
        p = p[p > 0]
        r = p.pct_change().dropna() + div / 252
        r = r.clip(-0.5, 0.5)
        p = p.loc[r.index]
        cash = X.giornaliero(t[tk], r.index)
        autoc[nome] = float(r.loc["1990":].autocorr())
        Rd, cc = F.serie(p, r, cash)
        tot = {k: X.metr(Rd[k], cc) for k in Rd.columns}
        fw = F.finestre(Rd, cc) if len(Rd) > 252 * 11 else None
        s = F.sintesi(fw, nomi) if fw is not None else None
        riga = {"indice": nome, "dal": str(Rd.index[0].date()), "autocorr": autoc[nome]}
        for k in Rd.columns:
            riga[f"{k}|cagr"], riga[f"{k}|sharpe"], riga[f"{k}|mdd"] = tot[k]["cagr"], tot[k]["sharpe"], tot[k]["mdd"]
        if s:
            riga["n_finestre"] = s["n_finestre"]
            for k in nomi:
                riga[f"{k}|batte_10a"] = s[k]["batte_rendimento"]
                riga[f"{k}|cagr_min_10a"] = s[k]["cagr_min"]
                riga[f"{k}|mdd_migliore_10a"] = s[k]["mdd_migliore"]
            riga["Comprare e tenere 1x|cagr_min_10a"] = float(fw["Comprare e tenere 1x|cagr"].min())
        righe.append(riga)
    T = pd.DataFrame(righe).set_index("indice")
    T.to_csv(X.OUT / "validazione_indici.csv")

    pd.set_option("display.width", 250)
    print("Periodo intero, rendimento annuo / Sharpe / ribasso massimo (valuta locale):")
    for i, rw in T.iterrows():
        cell = lambda k: f"{rw[k + '|cagr']:6.1%} {rw[k + '|sharpe']:5.2f} {rw[k + '|mdd']:6.0%}"
        print(f"  {i:14} dal {rw['dal'][:4]} ac {rw['autocorr']:+.2f} | B&H1x {cell('Comprare e tenere 1x')} | B&H2x {cell('Comprare e tenere 2x')} | "
              f"MA10 1x {cell('Media 10 mesi 1x')} | MA10 1,5x {cell('Media 10 mesi 1,5x')} | MA10 2x {cell('Media 10 mesi 2x')} | GC 2x {cell('Golden cross 2x')}")
    print("\nFinestre di 10 anni: quota in cui batte il B&H 1x in rendimento / rendimento della finestra peggiore / quota con ribasso massimo migliore")
    for i, rw in T.iterrows():
        if pd.isna(rw.get("n_finestre")):
            continue
        cell = lambda k: f"{rw[k + '|batte_10a']:4.0%} {rw[k + '|cagr_min_10a']:6.1%} {rw[k + '|mdd_migliore_10a']:4.0%}"
        print(f"  {i:14} n {int(rw['n_finestre']):3} | B&H1x peggiore {rw['Comprare e tenere 1x|cagr_min_10a']:6.1%} | MA10 1,5x {cell('Media 10 mesi 1,5x')} | "
              f"MA10 2x {cell('Media 10 mesi 2x')} | GC 2x {cell('Golden cross 2x')}")
    # riepilogo
    print("\nRiepilogo su", len(T), "indici:")
    for k in nomi:
        d = T[f"{k}|cagr"] - T["Comprare e tenere 1x|cagr"]
        print(f"  {k:22} batte il B&H 1x sul periodo intero in {(d > 0).sum()}/{len(T)} indici (diff mediana {d.median():+.2%}); "
              f"Sharpe migliore in {(T[f'{k}|sharpe'] > T['Comprare e tenere 1x|sharpe']).sum()}/{len(T)}; "
              f"MDD migliore in {(T[f'{k}|mdd'] > T['Comprare e tenere 1x|mdd']).sum()}/{len(T)}; "
              f"MDD mediano {T[f'{k}|mdd'].median():.0%} (B&H {T['Comprare e tenere 1x|mdd'].median():.0%})"
              + (f"; finestre 10a vinte (mediana fra indici) {T[f'{k}|batte_10a'].median():.0%}" if f"{k}|batte_10a" in T else ""))


if __name__ == "__main__":
    main()
