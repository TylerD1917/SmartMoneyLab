"""
SmartMoneyLab - Lab: segnale della media mobile a 10 mesi su S&P 500, Nasdaq-100 e MSCI World.

Regola (collana "Media mobile e golden cross"): all'ultimo giorno di borsa del mese si confronta la chiusura
dell'indice di prezzo in dollari con la media delle ultime 10 chiusure di fine mese. Sopra la media: investiti
per il mese successivo. Sotto: liquidita'.

Oltre al segnale ufficiale (ultimo mese chiuso) calcola un segnale PROVVISORIO con l'ultima chiusura disponibile:
"se il mese finisse oggi". Il segnale provvisorio non e' un segnale operativo.

Dati: Yahoo Finance (^GSPC, ^NDX, ^990100-USD-STRD = MSCI World price index USD).
Output: public/tools/segnale-media-mobile.json
Uso: python scripts/lab/segnale_media_mobile.py   (GitHub Action ogni sera dopo la chiusura USA)
"""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import yfinance as yf

REPO = Path(__file__).resolve().parents[2]
OUT = REPO / "public" / "tools" / "segnale-media-mobile.json"
INDICI = [("sp500", "S&P 500", "^GSPC"), ("nasdaq100", "Nasdaq-100", "^NDX"), ("msciworld", "MSCI World", "^990100-USD-STRD")]
N = 10
DAL = "1990-01-01"
MESI_GRAFICO = 60


def scarica(ticker: str) -> pd.Series:
    d = yf.download(ticker, start="1988-01-01", progress=False, auto_adjust=False)
    s = d["Close"].squeeze().dropna()
    s.index = pd.to_datetime(s.index).tz_localize(None)
    if len(s) < 300:
        raise RuntimeError(f"dati insufficienti per {ticker}")
    return s


def mesi_chiusi(s: pd.Series) -> pd.Series:
    """Chiusure di fine mese dei soli mesi conclusi."""
    m = s.resample("ME").last().dropna()
    ultimo = s.index[-1]
    ultimo_giorno_borsa = (ultimo + pd.offsets.BMonthEnd(0)).normalize() == ultimo.normalize()
    if not ultimo_giorno_borsa:
        m = m.iloc[:-1]                      # il mese in corso non e' ancora chiuso
    # i punti mensili portano la data dell'ultimo giorno di borsa effettivo del mese
    giorni = s.groupby(s.index.to_period("M")).apply(lambda x: x.index[-1])
    m.index = [giorni[p] for p in m.index.to_period("M")]
    return m


def r(x, d=2):
    return None if x is None or pd.isna(x) else round(float(x), d)


def analizza(chiave, nome, ticker, prec):
    s = scarica(ticker)
    m = mesi_chiusi(s)
    sma = m.rolling(N).mean()
    sig = (m > sma).astype(int).where(sma.notna()).dropna().astype(int)
    sig = sig[sig.index >= DAL]

    # segnale ufficiale
    t = sig.index[-1]
    uff = int(sig.iloc[-1])
    cambi = sig[sig.diff().fillna(0) != 0]
    dal = cambi.index[-1] if len(cambi) else sig.index[0]

    # periodi (dal 1990)
    periodi = []
    blocchi = (sig != sig.shift()).cumsum()
    for _, g in sig.groupby(blocchi):
        inizio, fine = g.index[0], g.index[-1]
        prossimo = sig.index[sig.index.get_loc(fine) + 1] if fine != sig.index[-1] else None
        p_fine = m.loc[prossimo] if prossimo is not None else s.iloc[-1]
        periodi.append(dict(stato="investito" if g.iloc[0] == 1 else "liquidita", dal=str(inizio.date()),
                            al=str(prossimo.date()) if prossimo is not None else None, in_corso=prossimo is None,
                            mesi=len(g), var_indice=r((p_fine / m.loc[inizio] - 1) * 100, 1)))
    periodi = periodi[1:] if len(periodi) > 1 else periodi   # il primo blocco e' tagliato dal 1990

    # segnale provvisorio con l'ultima chiusura
    ultimo_px, ultimo_giorno = s.iloc[-1], s.index[-1]
    nel_mese_corrente = ultimo_giorno > t
    if nel_mese_corrente:
        s9 = m.iloc[-(N - 1):].sum()
        sma_prov = (s9 + ultimo_px) / N
        soglia = s9 / (N - 1)
        prov = int(ultimo_px > sma_prov)
    else:
        sma_prov, soglia, prov = sma.iloc[-1], None, uff

    # grafico: ultimi 60 mesi chiusi + punto provvisorio
    g = pd.DataFrame({"p": m, "sma": sma}).dropna().iloc[-MESI_GRAFICO:]
    grafico = [dict(d=str(i.date()), p=r(v.p), sma=r(v.sma), s=int(v.p > v.sma)) for i, v in g.iterrows()]
    if nel_mese_corrente:
        grafico.append(dict(d=str(ultimo_giorno.date()), p=r(ultimo_px), sma=r(sma_prov), s=prov, provvisorio=True))

    precedente = (prec or {}).get("ufficiale", {})
    nuovo_cambio = bool(precedente) and precedente.get("data") != str(t.date()) and precedente.get("segnale") != uff

    return dict(
        chiave=chiave, nome=nome, ticker=ticker,
        ufficiale=dict(data=str(t.date()), segnale=uff, prezzo=r(m.loc[t]), media=r(sma.loc[t]),
                       distanza=r((m.loc[t] / sma.loc[t] - 1) * 100), dal=str(dal.date())),
        provvisorio=dict(data=str(ultimo_giorno.date()), segnale=prov, prezzo=r(ultimo_px), media=r(sma_prov),
                         distanza=r((ultimo_px / sma_prov - 1) * 100), soglia=r(soglia),
                         distanza_soglia=r((ultimo_px / soglia - 1) * 100) if soglia else None,
                         nel_mese_corrente=bool(nel_mese_corrente)),
        statistiche=dict(dal=str(sig.index[0].date()), uscite=int(((sig.diff()) == -1).sum()),
                         tempo_investito=r(sig.mean() * 100, 1),
                         uscite_anno=r(((sig.diff()) == -1).sum() / (len(sig) / 12), 2)),
        nuovo_cambio=nuovo_cambio,
        periodi=periodi[::-1],
        grafico=grafico,
    )


def main():
    prec = {}
    if OUT.exists():
        try:
            prec = {x["chiave"]: x for x in json.loads(OUT.read_text(encoding="utf-8"))["indici"]}
        except Exception:
            prec = {}
    indici = [analizza(k, n, t, prec.get(k)) for k, n, t in INDICI]
    out = dict(aggiornato=datetime.now(timezone.utc).isoformat(timespec="minutes"), regola=f"media mobile {N} mesi", indici=indici)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    for x in indici:
        u, p = x["ufficiale"], x["provvisorio"]
        print(f"{x['nome']:11} ufficiale {u['data']}: {'INVESTITO' if u['segnale'] else 'LIQUIDITA'} dal {u['dal']} "
              f"(distanza {u['distanza']:+.2f}%) | provvisorio {p['data']}: {'INVESTITO' if p['segnale'] else 'LIQUIDITA'} "
              f"(distanza {p['distanza']:+.2f}%, soglia {p['soglia']}) | uscite/anno {x['statistiche']['uscite_anno']} "
              f"| nuovo cambio: {x['nuovo_cambio']}")


if __name__ == "__main__":
    main()
