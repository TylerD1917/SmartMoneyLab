"""
SmartMoneyLab - Trend following - Esperimento A (certificati Fineco), runner
Uso: python scripts/trend/run_certificati.py [valida|prova|tutto]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import certificati as C
import dati as D
import motore as E

OUT = D.REPO / "ricerca" / "trend-following" / "output" / "certificati"
OUT.mkdir(parents=True, exist_ok=True)
DA = "2000-01-01"


def valida(d):
    """ETP 3x long sintetico (in EUR) contro i prezzi reali di 3TYL a Milano."""
    F = C.fattori(d)
    syn = F[("Treasury 10a", 1)].fillna(1.0).cumprod()
    real = D.yahoo(C.RIC / "3TYL.MI.csv")
    rm = real.resample("ME").last().pct_change().dropna()
    sm = syn.resample("ME").last().pct_change().reindex(rm.index).dropna()
    rm = rm.reindex(sm.index)
    yrs = len(sm) / 12
    print(f"VALIDAZIONE 3TYL ({sm.index[0]:%Y-%m} -> {sm.index[-1]:%Y-%m}, {len(sm)} mesi): "
          f"correlazione mensile {sm.corr(rm):.3f} | rend. annuo sintetico {((1+sm).prod()**(1/yrs)-1):.2%} "
          f"reale {((1+rm).prod()**(1/yrs)-1):.2%} | errore medio mensile {(sm-rm).abs().mean():.2%}")


def riga(nome, R, tb, log=None, anni=None):
    m = E.metriche(R.loc[DA:].dropna(), tb)
    s = (f"{nome:46}{m['cagr']:8.2%}{m['vol']:7.1%}{m['sharpe']:7.2f}{m['mdd']:8.1%}")
    if log:
        s += f"{log['ordini']/anni:9.0f}{log['spread']/anni:9.0f}{log['commissioni']/anni:9.0f}{log['estinzioni']:6}{log['scalature']:6}"
    print(s); return m


def esperimento(d, orizzonti, con_bond, capitali=(None, 25_000, 5_000, 1_000)):
    W, M, cls = C.pesi(d, orizzonti=orizzonti, con_bond=con_bond)
    tb = d["eur"].resample("MS").mean() / 12
    etichetta = f"{'+'.join(map(str, orizzonti))} mesi, {'CON' if con_bond else 'SENZA'} obbligazioni"
    print(f"\n=== {etichetta} === (dal 2000, EUR)")
    print(f"{'versione':46}{'rend':>8}{'vol':>7}{'Sharpe':>7}{'MDD':>8}{'ordini/a':>9}{'spread€/a':>9}{'comm€/a':>9}{'KO':>6}{'scal':>6}")
    res = {}
    R = C.ideale(W, M, d); res["future (ideale)"] = riga("future (riferimento ideale)", R, tb)
    for fc in ["economico", "prudente"]:
        for cap in capitali:
            if fc == "economico" and cap is not None:
                continue
            nav, log = C.simula(d, W, capitale=cap, fc_mode=fc)
            nav = nav.loc["1999-12-31":]
            Rm = nav.resample("ME").last().pct_change().dropna(); Rm.index = Rm.index.to_period("M").to_timestamp()
            anni = len(Rm) / 12
            scala = (cap or 100_000) / 100_000 if cap is None else 1
            nome = f"certificati FC {fc}, capitale {'illimitato' if cap is None else f'{cap:,} EUR'}"
            if cap is None:   # log in euro su 100.000 nominali: riporto in % del capitale
                log = dict(log); log["spread"] = log["spread"] / 1000; log["commissioni"] = log["commissioni"] / 1000
            res[nome] = riga(nome, Rm, tb, log, anni)
            res[nome]["log"] = log
    json.dump(res, open(OUT / f"res_{'_'.join(map(str,orizzonti))}_{'bond' if con_bond else 'nobond'}.json", "w"), indent=1, default=float)


if __name__ == "__main__":
    q = sys.argv[1] if len(sys.argv) > 1 else "prova"
    d = C.carica()
    if q in ("valida", "tutto"):
        valida(d)
    if q == "prova":
        esperimento(d, (1, 3, 12), False, capitali=(None,))
    if q == "tutto":
        for oriz in [(1, 3, 12), (12,)]:
            for cb in [False, True]:
                esperimento(d, oriz, cb)
