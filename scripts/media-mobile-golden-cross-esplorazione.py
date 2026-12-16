"""
SmartMoneyLab - Trend long-only: media mobile a 10 mesi (Faber) e golden cross 50/200 giorni. Esplorazione.

Regole
  MA10   : a fine mese, se il prezzo e' sopra la media dei 10 prezzi di fine mese -> investito il mese dopo, altrimenti liquidita'.
  GC     : ogni giorno, se la media a 50 giorni e' sopra quella a 200 -> investito dal giorno dopo, altrimenti liquidita'.
  P>200  : variante giornaliera, prezzo sopra la media a 200 giorni.
Segnale sul prezzo (indice di prezzo), rendimento sul total return. Liquidita' al tasso a breve locale.
Costo: 0,10% per ogni acquisto o vendita. Valuta locale di ogni indice. Nessuna tassa (versione base).
Uso: python scripts/media-mobile-golden-cross-esplorazione.py [indici|azioni|tutto]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

S = Path(__file__).resolve().parent
sys.path.insert(0, str(S / "trend"))
import dati as D  # noqa: E402

OUT = D.REPO / "ricerca" / "trend-long-only" / "output"
OUT.mkdir(parents=True, exist_ok=True)
FINE = "2026-06-30"
COSTO = 0.001
TS = D.DATA / "Bonds" / "Tassi a breve"


# ------------------------------------------------------------------ dati
def tasso_mensile(*serie):
    """Combina serie di tassi annui % (FRED mensili): la prima ha priorita'. Ritorna serie mensile in decimali."""
    out = None
    for s in serie:
        s = s.copy(); s.index = s.index.to_period("M").to_timestamp()
        out = s if out is None else out.combine_first(s)
    return out / 100


def giornaliero(tasso_m, idx):
    """Tasso annuo mensile -> rendimento giornaliero sui giorni dell'indice."""
    t = tasso_m.reindex(idx.to_period("M").to_timestamp()).ffill().bfill().values
    return pd.Series((1 + t) ** (1 / 252) - 1, index=idx)


def tasso_usa():
    return tasso_mensile(D.fred(D.DATA / "Bonds/DTB3.csv").resample("MS").mean(),
                         D.fred(D.DATA / "Bonds/TB3MS_fred_1934.csv"),
                         D.fred(D.DATA / "Bonds/ShortTermGov_nber_1920_1934.csv"))


def sp500_dal_1928():
    """Prezzo giornaliero ^GSPC dal 1928 e total return: dividendi Shiller fino al 1987, ^SP500TR dal 1988."""
    px = pd.concat([D.yahoo(D.DATA / "Sp500/Sp500_daily_1928_1974_GSPC.csv"),
                    D.yahoo(D.DATA / "Sp500/Sp500_daily_1927_GSPC.csv")]).sort_index()
    px = px[~px.index.duplicated(keep="last")]
    sh = pd.read_csv(D.DATA / "Sp500/shiller_mirror.csv", parse_dates=["Date"]).set_index("Date")
    div, pm = pd.to_numeric(sh["Dividend"], errors="coerce"), pd.to_numeric(sh["SP500"], errors="coerce")
    y = (div / 12 / pm).where(div > 0)
    r = px.pct_change().dropna()
    key = r.index.to_period("M")
    nd = r.groupby(key).transform("size")
    ym = pd.Series(y.values, index=y.index.to_period("M"))
    dd = (pd.Series(key.map(ym).astype(float), index=r.index) / nd).fillna(0.0)
    tr88 = D.yahoo(D.DATA / "Sp500/Sp500_TotalReturn1988_USD.csv").pct_change().dropna().loc["1988-01-04":]
    rt = pd.concat([(r + dd).loc[:"1987-12-31"], tr88]).sort_index()
    return px, rt[~rt.index.duplicated(keep="last")]


def indici():
    """nome -> (prezzo per il segnale, rendimenti giornalieri total return, liquidita' giornaliera)."""
    D.LEV.START = "1927-12-01"
    usa = tasso_usa()
    out = {}
    out["S&P 500"] = (*sp500_dal_1928(), usa)
    pxn = D.yahoo(D.DATA / "Nasdaq/Nasdaq_composite1971.csv")
    out["Nasdaq Composite"] = (pxn, pxn.pct_change().dropna() + 0.0075 / 252, usa)
    pxw = D.yahoo(D.DATA / "Msci_world/MSCI WORLD_USD_daily_1972.csv")
    trw, _ = D.LEV.load_msci_world_tr_daily()
    out["MSCI World"] = (pxw, trw, usa)
    de = tasso_mensile(D.fred(TS / "IR3TIB01DEM156N_fred.csv"))
    dax = D.yahoo(D.DATA / "Indici_singolo_paese/DAX_historical.csv")       # gia' total return
    out["DAX"] = (dax, dax.pct_change().dropna(), de)
    jp = tasso_mensile(D.fred(TS / "IRSTCI01JPM156N_fred.csv"), D.fred(TS / "INTDSRJPM193N_fred.csv"))
    nk = D.yahoo(D.DATA / "Indici_singolo_paese/nikkei_historical.csv")
    out["Nikkei 225"] = (nk, nk.pct_change().dropna() + D.DIV["Nikkei 225"] / 252, jp)
    gb = tasso_mensile(D.fred(TS / "IR3TIB01GBM156N_fred.csv"))
    ft = D.yahoo(D.DATA / "Indici_singolo_paese/FTSE100_historical.csv")
    out["FTSE 100"] = (ft, ft.pct_change().dropna() + D.DIV["FTSE 100"] / 252, gb)
    res = {}
    for k, (p, r, t) in out.items():
        p = p.loc[:FINE]; r = r.loc[:FINE]
        idx = p.index.intersection(r.index)
        res[k] = (p.loc[idx], r.loc[idx], giornaliero(t, idx))
    return res


# ------------------------------------------------------------------ regole
def pos_mensile(p, n=10):
    m = p.resample("ME").last()
    sig = (m > m.rolling(n).mean()).astype(float).where(m.rolling(n).mean().notna())
    sig.index = sig.index.to_period("M")
    nxt = sig.shift(1)                       # segnale di fine mese t vale per il mese t+1
    return pd.Series(p.index.to_period("M").map(nxt).values, index=p.index).astype(float)


def pos_incrocio(p, breve=50, lunga=200):
    a = p.rolling(breve).mean() if breve > 1 else p
    b = p.rolling(lunga).mean()
    sig = (a > b).astype(float).where(b.notna())
    return sig.shift(1)                      # segnale alla chiusura di t, posizione da t+1


def strategia(pos, r, cash):
    pos = pos.reindex(r.index)
    valido = pos.notna()
    pos = pos.fillna(0.0)
    cambi = pos.diff().abs().fillna(0.0)
    R = pos * r + (1 - pos) * cash - cambi * COSTO
    return R[valido], pos[valido], cambi[valido]


def metr(R, cash, pos=None, cambi=None):
    R = R.dropna(); c = cash.reindex(R.index)
    anni = len(R) / 252
    v = (1 + R).cumprod()
    ex = R - c
    out = dict(inizio=str(R.index[0].date()), cagr=float(v.iloc[-1] ** (1 / anni) - 1), vol=float(R.std() * np.sqrt(252)),
               sharpe=float(ex.mean() / ex.std() * np.sqrt(252)), mdd=float((v / v.cummax() - 1).min()))
    if pos is not None:
        out["tempo_investito"] = float(pos.mean())
        out["operazioni_anno"] = float(cambi.sum() / anni)
    return out


def finestre(Rs, R_bh, cash, anni=10, passo=3):
    """Quota di finestre (fine mese, passo 3 mesi) in cui la strategia batte il comprare e tenere."""
    m = (1 + pd.DataFrame({"s": Rs, "b": R_bh})).resample("ME").prod() - 1
    m = m.dropna()
    n = anni * 12; righe = []
    for i in range(0, len(m) - n + 1, passo):
        w = m.iloc[i:i + n]; v = (1 + w).cumprod()
        cg = v.iloc[-1] ** (1 / anni) - 1
        dd = (v / v.cummax() - 1).min()
        righe.append(dict(fine=w.index[-1], s=cg["s"], b=cg["b"], ds=dd["s"], db=dd["b"]))
    f = pd.DataFrame(righe)
    return dict(n=len(f), batte_rendimento=float((f.s > f.b).mean()), ddmax_migliore=float((f.ds > f.db).mean()),
                diff_mediana=float((f.s - f.b).median()), diff_p10=float((f.s - f.b).quantile(0.1)),
                diff_p90=float((f.s - f.b).quantile(0.9)))


def studio_eventi(p, r):
    """Rendimento (total return) nei 21/63/126/252 giorni dopo golden e death cross, contro un giorno qualsiasi."""
    a, b = p.rolling(50).mean(), p.rolling(200).mean()
    st = (a > b).astype(int).where(b.notna())
    gc = st[(st == 1) & (st.shift(1) == 0)].index
    dc = st[(st == 0) & (st.shift(1) == 1)].index
    v = (1 + r.reindex(p.index).fillna(0)).cumprod()
    out = {"golden_cross": len(gc), "death_cross": len(dc)}
    for h in [21, 63, 126, 252]:
        fwd = v.shift(-h) / v - 1
        out[f"{h}g"] = dict(dopo_golden=float(fwd.reindex(gc).mean()), dopo_golden_pos=float((fwd.reindex(gc) > 0).mean()),
                            dopo_death=float(fwd.reindex(dc).mean()), dopo_death_pos=float((fwd.reindex(dc) > 0).mean()),
                            qualsiasi=float(fwd.mean()), qualsiasi_pos=float((fwd.dropna() > 0).mean()))
    return out


def regole(p, r, cash):
    return {"MA10 mesi": pos_mensile(p, 10), "Golden cross 50/200": pos_incrocio(p, 50, 200),
            "Prezzo sopra media 200 giorni": pos_incrocio(p, 1, 200)}


# ------------------------------------------------------------------ analisi
def analisi_indici():
    res = {}
    for nome, (p, r, cash) in indici().items():
        pos = regole(p, r, cash)
        inizio = max(x.first_valid_index() for x in pos.values())
        rr, cc = r.loc[inizio:], cash.loc[inizio:]
        bh = metr(rr, cc)
        out = {"comprare e tenere": bh}
        for k, ps in pos.items():
            R, pp, ch = strategia(ps.loc[inizio:], rr, cc)
            out[k] = metr(R, cc, pp, ch)
            out[k]["finestre_10a"] = finestre(R, rr, cc)
            out[k]["senza_costi_cagr"] = metr(pp * rr + (1 - pp) * cc, cc)["cagr"]
        # sensibilita'
        sens = {}
        for n in [6, 8, 10, 12, 14]:
            R, pp, ch = strategia(pos_mensile(p, n).loc[inizio:], rr, cc); sens[f"MA {n} mesi"] = metr(R, cc, pp, ch)
        for b_, l_ in [(20, 100), (50, 150), (50, 200), (100, 300), (1, 100), (1, 200)]:
            R, pp, ch = strategia(pos_incrocio(p, b_, l_).loc[inizio:], rr, cc)
            sens[f"{'prezzo' if b_ == 1 else b_}/{l_}"] = metr(R, cc, pp, ch)
        out["sensibilita"] = sens
        if nome == "S&P 500":
            out["eventi"] = studio_eventi(p, r)
            # decenni
            dec = {}
            for d0 in range(1930, 2030, 10):
                sl = slice(f"{d0}", f"{d0 + 9}")
                if len(rr.loc[sl]) < 500:
                    continue
                row = {"comprare e tenere": metr(rr.loc[sl], cc.loc[sl])["cagr"]}
                for k, ps in pos.items():
                    R, pp, ch = strategia(ps.loc[inizio:], rr, cc)
                    row[k] = metr(R.loc[sl], cc.loc[sl])["cagr"]
                    row[k + " mdd"] = metr(R.loc[sl], cc.loc[sl])["mdd"]
                row["bh mdd"] = metr(rr.loc[sl], cc.loc[sl])["mdd"]
                dec[f"{d0}s"] = row
            out["decenni"] = dec
        res[nome] = out
        print(f"\n=== {nome} (dal {inizio.date()}, valuta locale) ===")
        for k in ["comprare e tenere"] + list(pos):
            x = out[k]
            extra = (f" | investito {x['tempo_investito']:.0%}, operazioni/anno {x['operazioni_anno']:.1f}, "
                     f"finestre 10a batte {x['finestre_10a']['batte_rendimento']:.0%}, ddmax migliore {x['finestre_10a']['ddmax_migliore']:.0%}"
                     if k != "comprare e tenere" else "")
            print(f"  {k:32} cagr {x['cagr']:6.2%} vol {x['vol']:5.1%} sharpe {x['sharpe']:5.2f} mdd {x['mdd']:6.1%}{extra}")
        print("  sensibilita':", {k: (round(v['cagr'] * 100, 2), round(v['sharpe'], 2), round(v['mdd'] * 100, 1)) for k, v in out["sensibilita"].items()})
    json.dump(res, open(OUT / "indici.json", "w"), indent=1, default=str)
    return res


def analisi_azioni():
    az, _ = D.azioni_singole()
    usa = tasso_usa()
    righe = []
    for tk, (r, _) in az.items():
        r = r.loc[:FINE]
        p = (1 + r).cumprod()                    # prezzo rettificato (dividendi inclusi) come segnale
        cash = giornaliero(usa, r.index)
        pos = regole(p, r, cash)
        inizio = max(x.first_valid_index() for x in pos.values())
        inizio = max(inizio, pd.Timestamp("1976-01-01"))
        rr, cc = r.loc[inizio:], cash.loc[inizio:]
        if len(rr) < 252 * 10:
            continue
        bh = metr(rr, cc)
        row = {"titolo": tk, "dal": str(inizio.date()), "bh_cagr": bh["cagr"], "bh_sharpe": bh["sharpe"], "bh_mdd": bh["mdd"]}
        for k, ps in pos.items():
            R, pp, ch = strategia(ps.loc[inizio:], rr, cc)
            m = metr(R, cc, pp, ch)
            row[f"{k}|cagr"], row[f"{k}|sharpe"], row[f"{k}|mdd"], row[f"{k}|oper"] = m["cagr"], m["sharpe"], m["mdd"], m["operazioni_anno"]
        righe.append(row)
    t = pd.DataFrame(righe).set_index("titolo")
    t.to_csv(OUT / "azioni.csv")
    print(f"\n=== Azioni singole ({len(t)} titoli con almeno 10 anni, dal 1976 o dalla quotazione) ===")
    print(f"  comprare e tenere: cagr mediano {t.bh_cagr.median():.2%}, sharpe mediano {t.bh_sharpe.median():.2f}, mdd mediano {t.bh_mdd.median():.1%}")
    for k in ["MA10 mesi", "Golden cross 50/200", "Prezzo sopra media 200 giorni"]:
        d = t[f"{k}|cagr"] - t.bh_cagr
        print(f"  {k:32} cagr mediano {t[f'{k}|cagr'].median():.2%} | batte in rendimento {(d > 0).mean():.0%} dei titoli, "
              f"diff mediana {d.median():+.2%} | sharpe migliore {(t[f'{k}|sharpe'] > t.bh_sharpe).mean():.0%} | "
              f"mdd migliore {(t[f'{k}|mdd'] > t.bh_mdd).mean():.0%}, mdd mediano {t[f'{k}|mdd'].median():.1%} | operazioni/anno {t[f'{k}|oper'].median():.1f}")
    return t


if __name__ == "__main__":
    q = sys.argv[1] if len(sys.argv) > 1 else "tutto"
    if q in ("indici", "tutto"):
        analisi_indici()
    if q in ("azioni", "tutto"):
        analisi_azioni()
