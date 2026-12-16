"""
SmartMoneyLab - Trend long-only con la leva: media mobile 10 mesi e golden cross 50/200 applicate a ETF a leva
e a certificati a leva fissa. Esplorazione.

ETF a leva sintetici (reset giornaliero): r_L = L*r - (L-1)*(liquidita' + 0,48%) - TER   (spread calibrato su SSO,
articolo sul livello di leva efficiente). TER: 2x 0,60%, 3x 0,75%, 1,5x 0,45%.
Certificato a leva fissa 7x (formula Fineco, prudente): ogni giorno C *= (1 - 13%/365*gg) * (1 + 7*r_prezzo),
estinto se perde tutto (ribasso giornaliero oltre il 14,3%); per avere un'esposizione E si investe E/7 del capitale
nel certificato, ribilanciato ogni mese; spread 0,5% per operazione.
Regole come nell'esplorazione: segnale sul prezzo, liquidita' quando fuori, costo 0,10% per operazione (ETF).
Valuta: USD (S&P 500 dal 1928, Nasdaq e MSCI World dal 1975). Senza tasse.
"""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

S = Path(__file__).resolve().parent
_sp = importlib.util.spec_from_file_location("mmgc", S / "media-mobile-golden-cross-esplorazione.py")
X = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(X)

OUT = X.OUT
SPREAD_FIN = 0.0048
TER = {1.0: 0.0, 1.5: 0.0045, 2.0: 0.0060, 3.0: 0.0075}
COSTO = 0.001


def etf_leva(r, cash, L):
    if L == 1.0:
        return r
    return L * r - (L - 1) * (cash + SPREAD_FIN / 252) - TER[L] / 252


def con_regola(pos, rL, cash):
    pos = pos.reindex(rL.index)
    ok = pos.notna(); pos = pos.fillna(0.0)
    cambi = pos.diff().abs().fillna(0.0)
    R = pos * rL + (1 - pos) * cash - cambi * COSTO
    return R[ok], pos[ok], cambi[ok]


def certificato(pos, p, cash, esposizione=2.0, L=7, fc=0.13, spread=0.005):
    """Esposizione 'esposizione' ottenuta con un certificato 7x long sull'indice di prezzo; resto in liquidita'.
    Ribilanciamento a fine mese e a ogni cambio di segnale."""
    rp = p.pct_change().reindex(pos.index).fillna(0.0).values
    gg = np.r_[1, np.diff(pos.index.values).astype("timedelta64[D]").astype(int)]
    c = cash.reindex(pos.index).values
    ps = pos.values
    fine_mese = pos.index.to_series().groupby(pos.index.to_period("M")).transform("max").values == pos.index.values
    nav, cert, liq = 1.0, 0.0, 1.0
    out, estinzioni = [], 0
    for i in range(len(ps)):
        if i > 0:
            if cert > 0:
                nuovo = cert * (1 - fc * gg[i] / 365) * (1 + L * rp[i])
                if nuovo <= 0:
                    nuovo = 0.0; estinzioni += 1
                cert = nuovo
            liq *= 1 + c[i]
        nav = cert + liq
        out.append(nav)
        prossimo = ps[i + 1] if i + 1 < len(ps) else ps[i]
        if np.isnan(prossimo):
            continue
        target = (esposizione / L) * nav * prossimo
        if fine_mese[i] or (prossimo != (ps[i] if not np.isnan(ps[i]) else 0)):
            delta = target - cert
            liq -= delta + abs(delta) * spread / 2
            cert = target
    R = pd.Series(out, index=pos.index).pct_change().fillna(0.0)
    return R[pos.notna()], estinzioni


def metr(R, cash):
    m = X.metr(R, cash)
    a = (1 + R).groupby(R.index.year).prod() - 1
    m["anno_peggiore"] = float(a.min()); m["anno_peggiore_quale"] = int(a.idxmin())
    return m


DAL = sys.argv[1] if len(sys.argv) > 1 else None   # es. 1990-01-01: prima del 1990 gli indici hanno autocorrelazione
                                                    # giornaliera alta (prezzi non aggiornati) che gonfia la leva giornaliera


def main():
    dati = X.indici()
    ndx = X.D.yahoo(X.D.REPO / "ricerca/trend-following/Nasdaq 100.csv").loc[:X.FINE]
    usa = dati["S&P 500"][2]
    rn = ndx.pct_change().dropna() + 0.008 / 252
    dati["Nasdaq 100"] = (ndx.loc[rn.index], rn, X.giornaliero(X.tasso_usa(), rn.index))
    res = {}
    for nome in ["S&P 500", "Nasdaq 100", "MSCI World"]:
        p, r, cash = dati[nome]
        reg = {"Media mobile 10 mesi": X.pos_mensile(p, 10), "Golden cross 50/200": X.pos_incrocio(p, 50, 200)}
        inizio = max(x.first_valid_index() for x in reg.values())
        if DAL:
            inizio = max(inizio, pd.Timestamp(DAL))
        rr, cc, pp = r.loc[inizio:], cash.loc[inizio:], p.loc[inizio:]
        out = {}
        print(f"\n=== {nome}, dal {inizio.date()}, USD ===")
        print(f"  {'':44}{'rend':>8}{'vol':>7}{'Sharpe':>8}{'MDD':>8}{'anno peggiore':>16}{'batte B&H 10a':>15}")
        for L in [1.0, 1.5, 2.0, 3.0]:
            rL = etf_leva(rr, cc, L)
            m = metr(rL, cc); out[f"comprare e tenere {L}x"] = m
            print(f"  {'Comprare e tenere ' + str(L) + 'x':44}{m['cagr']:8.2%}{m['vol']:7.1%}{m['sharpe']:8.2f}{m['mdd']:8.1%}"
                  f"{m['anno_peggiore']:9.1%} ({m['anno_peggiore_quale']})")
            for k, pos in reg.items():
                R, ps, ch = con_regola(pos.loc[inizio:], rL, cc)
                m = metr(R, cc); f = X.finestre(R, rr, cc)
                m["finestre_vs_bh1x"] = f; out[f"{k} {L}x"] = m
                print(f"  {k + ' ' + str(L) + 'x':44}{m['cagr']:8.2%}{m['vol']:7.1%}{m['sharpe']:8.2f}{m['mdd']:8.1%}"
                      f"{m['anno_peggiore']:9.1%} ({m['anno_peggiore_quale']}){f['batte_rendimento']:12.0%}")
        if nome in ("S&P 500", "Nasdaq 100"):
            for k, pos in reg.items():
                for E in [2.0, 3.0]:
                    R, est = certificato(pos.loc[inizio:], pp, cc, esposizione=E)
                    m = metr(R, cc); m["estinzioni"] = est; f = X.finestre(R, rr, cc); m["finestre_vs_bh1x"] = f
                    out[f"{k}, certificato 7x per {E}x"] = m
                    print(f"  {k + ', cert. 7x per ' + str(E) + 'x':44}{m['cagr']:8.2%}{m['vol']:7.1%}{m['sharpe']:8.2f}{m['mdd']:8.1%}"
                          f"{m['anno_peggiore']:9.1%} ({m['anno_peggiore_quale']}){f['batte_rendimento']:12.0%}  estinzioni {est}")
        res[nome] = out
    json.dump(res, open(OUT / f"leva{'_dal_' + DAL[:4] if DAL else ''}.json", "w"), indent=1, default=str)


if __name__ == "__main__":
    main()
