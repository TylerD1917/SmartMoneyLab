"""
Scarica i 30 titoli dello studio trend following sulle singole azioni.
Uso (dal PC, nella root del repo):  python scripts/trend/scarica_azioni.py
Salva un CSV per titolo in data/Single_stocks/trend/<ticker>.csv con colonne
Date, Close (rettificato per dividendi e frazionamenti = total return lordo), Volume.
"""
from pathlib import Path
import yfinance as yf

OUT = Path(__file__).resolve().parents[2] / "data" / "Single_stocks" / "trend"
OUT.mkdir(parents=True, exist_ok=True)

TITOLI = {
    # scelti da Tyler
    "RACE": "Ferrari", "INTC": "Intel", "ASML": "ASML (Nasdaq)", "AMZN": "Amazon",
    "GOOGL": "Alphabet", "MSFT": "Microsoft", "META": "Meta Platforms",
    "VOW3.DE": "Volkswagen (priv.)", "BAYN.DE": "Bayer", "ADS.DE": "Adidas",
    # USA
    "AAPL": "Apple", "NVDA": "Nvidia", "XOM": "Exxon Mobil", "JPM": "JPMorgan Chase",
    "JNJ": "Johnson & Johnson", "KO": "Coca-Cola", "WMT": "Walmart", "GE": "General Electric",
    "BA": "Boeing", "C": "Citigroup", "PFE": "Pfizer", "IBM": "IBM",
    # Europa e Giappone
    "NESN.SW": "Nestle", "MC.PA": "LVMH", "SIE.DE": "Siemens", "ENI.MI": "Eni",
    "ISP.MI": "Intesa Sanpaolo", "NOK": "Nokia (ADR)", "DBK.DE": "Deutsche Bank",
    "7203.T": "Toyota",
    # aggiunta 4 dic 2026: storia lunga (ante 1990), mix di vincenti e ritardatari
    "MCD": "McDonald's", "CVX": "Chevron", "SLB": "Schlumberger", "BP": "BP (ADR)",
    "MRK": "Merck", "PG": "Procter & Gamble", "DIS": "Disney", "CAT": "Caterpillar",
    "F": "Ford", "XRX": "Xerox",
}

import sys
SOLO_NUOVI = "--solo-nuovi" in sys.argv   # salta i titoli gia' scaricati

riepilogo = []
for tk, nome in TITOLI.items():
    if SOLO_NUOVI and (OUT / f"{tk.replace('.', '_')}.csv").exists():
        continue
    df = yf.download(tk, period="max", interval="1d", auto_adjust=True, progress=False)
    if df is None or df.empty:
        riepilogo.append(f"{tk:9} {nome:22} NESSUN DATO"); continue
    if hasattr(df.columns, "levels"):          # yfinance recente: colonne multi-indice
        df.columns = df.columns.get_level_values(0)
    df = df[["Close", "Volume"]].dropna()
    df.index.name = "Date"
    df.to_csv(OUT / f"{tk.replace('.', '_')}.csv")
    riepilogo.append(f"{tk:9} {nome:22} {df.index[0].date()} -> {df.index[-1].date()}  {len(df)} righe")

print("\n".join(riepilogo))
(OUT / "_riepilogo_download.txt").write_text("\n".join(riepilogo), encoding="utf-8")
