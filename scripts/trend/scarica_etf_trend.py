"""
Scarica i prezzi storici (rettificati per distribuzioni = total return) di ETF e fondi trend following / managed futures.
Uso (dal PC, nella root del repo):  python scripts/trend/scarica_etf_trend.py
Output: data/Etf_trend/<ticker>.csv  +  _riepilogo_download.txt
"""
from pathlib import Path
import yfinance as yf

OUT = Path(__file__).resolve().parents[2] / "data" / "Etf_trend"
OUT.mkdir(parents=True, exist_ok=True)

TITOLI = {
    # ETF americani (non UCITS)
    "DBMF": "iMGP DBi Managed Futures Strategy ETF (USA, 2019)",
    "KMLM": "KFA Mount Lucas Managed Futures Index ETF (USA, 2020)",
    "CTA": "Simplify Managed Futures Strategy ETF (USA, 2022)",
    "WTMF": "WisdomTree Managed Futures Strategy Fund (USA, 2011)",
    "FMF": "First Trust Managed Futures Strategy Fund (USA, 2016)",
    # fondi comuni americani con storia piu' lunga
    "AQMIX": "AQR Managed Futures Strategy I (USA, 2010)",
    "ASFYX": "AlphaSimplex Managed Futures Strategy Y (USA)",
    "PQTIX": "PIMCO TRENDS Managed Futures Strategy Instl (USA)",
    # UCITS europei (provo piu' borse: Yahoo ne riconosce solo alcune)
    "DBMF.L": "iMGP DBi Managed Futures UCITS ETF USD (Londra)",
    "DBMF.PA": "iMGP DBi Managed Futures UCITS ETF USD (Parigi)",
    "DBMF.DE": "iMGP DBi Managed Futures UCITS ETF USD (Xetra)",
    "MAET.L": "Man Active Trend Enhanced UCITS ETF (Londra)",
}

riepilogo = []
for tk, nome in TITOLI.items():
    try:
        df = yf.download(tk, period="max", interval="1d", auto_adjust=True, progress=False)
    except Exception as e:
        riepilogo.append(f"{tk:9} {nome:55} ERRORE {e}"); continue
    if df is None or df.empty:
        riepilogo.append(f"{tk:9} {nome:55} NESSUN DATO"); continue
    if hasattr(df.columns, "levels"):
        df.columns = df.columns.get_level_values(0)
    df = df[["Close", "Volume"]].dropna()
    df.index.name = "Date"
    df.to_csv(OUT / f"{tk.replace('.', '_')}.csv")
    riepilogo.append(f"{tk:9} {nome:55} {df.index[0].date()} -> {df.index[-1].date()}  {len(df)} righe")

print("\n".join(riepilogo))
(OUT / "_riepilogo_download.txt").write_text("\n".join(riepilogo), encoding="utf-8")
