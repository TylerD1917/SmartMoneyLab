"""
SmartMoneyLab - Trend following - motore del sistema base (SML-Trend v0)

Segnale   : media dei segni dei rendimenti nominali a 1, 3 e 12 mesi -> {-1, -1/3, +1/3, +1}
Rischio   : volatilita' EWMA (giornaliera, centro di massa 60 gg; mensile se manca il giornaliero)
Posizione : segnale x (1 / volatilita'), pesi uguali fra classi e dentro la classe
Portafoglio: scalato ex-ante a VOL_TARGET con correlazioni degli ultimi 36 mesi, leva lorda <= G_MAX
P&L       : tbill + somma_i w_i (r_i - tbill) - costi   (= liquidita' remunerata al T-bill, leva finanziata al T-bill)
Filtri    : base | soglia (solo se i tre orizzonti concordano) | topN (N trend piu' forti per r12/vol)
Tutto e' deciso a fine mese t con dati fino a t e applicato ai rendimenti del mese t+1.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

VOL_TARGET = 0.10
COSTI = {"azioni": 0.0005, "obbligazioni": 0.0002, "valute": 0.0003, "materie_prime": 0.0010, "titoli": 0.0010}
COSTO_PRESTITO_SHORT_TITOLI = 0.005   # annuo, solo azioni singole


def pannelli(univ: dict, fine="2026-06-30"):
    """univ: classe -> nome -> (daily|None, monthly). Ritorna M (rend. mensili), VOL (vol annua a fine mese), classi."""
    M, V, cls = {}, {}, {}
    for cl, d in univ.items():
        for nome, (rd, rm) in d.items():
            rm = rm.loc[:fine]
            M[nome] = rm; cls[nome] = cl
            vm = np.sqrt((rm ** 2).ewm(com=12, min_periods=12).mean() * 12)
            if rd is not None:
                rd = rd.loc[:fine]
                vd = np.sqrt((rd ** 2).ewm(com=60, min_periods=60).mean() * 261)
                # vol giornaliera nei mesi che hanno dati giornalieri, altrimenti quella mensile
                vdm = vd.groupby(vd.index.to_period("M")).last()
                vdm.index = vdm.index.to_timestamp()
                vm = vdm.dropna().combine_first(vm)
            V[nome] = vm
    M = pd.DataFrame(M).sort_index(); V = pd.DataFrame(V).reindex(M.index)
    return M, V, pd.Series(cls)


def segnali(M: pd.DataFrame, solo12=False, orizzonti=(1, 3, 12)):
    """Media dei segni dei rendimenti cumulati sugli orizzonti indicati (in mesi)."""
    L = np.log1p(M)
    if solo12:
        orizzonti = (12,)
    r12 = L.rolling(12).sum()
    s = sum(np.sign(L.rolling(h).sum()) for h in orizzonti) / len(orizzonti)
    s = s.where(L.rolling(max(orizzonti)).sum().notna() & r12.notna())
    return s, np.expm1(r12)


def conta_operazioni(W):
    """Ordini al mese: aperture, chiusure, inversioni (x2) e ridimensionamenti (ogni variazione di taglia)."""
    W = W.fillna(0.0); prev = W.shift(1).fillna(0.0)
    sp, sn = np.sign(prev), np.sign(W)
    direzione = ((sp == 0) & (sn != 0)).sum(1) + ((sp != 0) & (sn == 0)).sum(1) + 2 * ((sp != 0) & (sn != 0) & (sp != sn)).sum(1)
    ridim = ((sp != 0) & (sp == sn) & (W != prev)).sum(1)
    return pd.DataFrame({"direzione": direzione, "ridimensionamenti": ridim})


def pesi_grezzi(s, r12, V, cls, filtro="base", N=8, pesi_classi=True, scala_vol=True):
    inv = (1 / V) if scala_vol else (V * 0 + 1)
    attivo = s.notna() & V.notna() & (V > 0)
    W = pd.DataFrame(0.0, index=s.index, columns=s.columns)
    for t in s.index:
        a = attivo.loc[t]
        if a.sum() == 0:
            continue
        st = s.loc[t].where(a)
        if filtro == "soglia":
            st = st.where(st.abs() > 0.99, 0.0)
        if filtro == "topN":
            forza = (r12.loc[t] / V.loc[t]).where(a)
            scelti = forza.abs().nlargest(N).index
            st = pd.Series(0.0, index=s.columns); st[scelti] = np.sign(forza[scelti])
            w = st * inv.loc[t] / max(len(scelti), 1)
            W.loc[t] = w.fillna(0.0); continue
        if pesi_classi:
            classi_att = cls[a[a].index].unique()
            w = pd.Series(0.0, index=s.columns)
            for c in classi_att:
                nomi = [n for n in a[a].index if cls[n] == c]
                w[nomi] = st[nomi] * inv.loc[t, nomi] / len(nomi) / len(classi_att)
        else:
            nomi = a[a].index
            w = st * inv.loc[t] / len(nomi)
        W.loc[t] = w.fillna(0.0)
    return W


def scala_portafoglio(W, X, V, g_max=5.0, finestra=36, vol_target=None):
    """Porta la volatilita' ex-ante del portafoglio a vol_target (default VOL_TARGET) usando correlazioni passate."""
    target = VOL_TARGET if vol_target is None else vol_target
    out = W.copy() * 0.0
    for i, t in enumerate(W.index):
        w = W.loc[t]
        nz = w[w != 0].index
        if len(nz) == 0:
            continue
        storia = X.loc[:t, nz].iloc[-finestra:]
        C = storia.corr(min_periods=12).fillna(0.0).values
        np.fill_diagonal(C, 1.0)
        sd = V.loc[t, nz].values
        cov = C * np.outer(sd, sd)
        sp = np.sqrt(max(w[nz].values @ cov @ w[nz].values, 1e-12))
        k = target / sp
        lordo = np.abs(w[nz]).sum() * k
        if lordo > g_max:
            k *= g_max / lordo
        out.loc[t, nz] = w[nz] * k
    return out


def ribilancia_ogni(W, mesi=1):
    if mesi == 1:
        return W
    keep = pd.Series(np.arange(len(W)) % mesi == 0, index=W.index)
    return W.where(keep, np.nan).ffill().fillna(0.0)


def backtest(W, M, tb, cls, costo_short=0.0):
    """W a fine mese t applicati ai rendimenti di t+1."""
    tb = tb.reindex(M.index).ffill()
    X = M.sub(tb, axis=0)
    Wl = W.shift(1).fillna(0.0)
    lordo_pnl = (Wl * X.fillna(0.0)).sum(1)
    cost_vec = cls.map(COSTI).reindex(W.columns).fillna(0.001)
    turnover = W.diff().abs().fillna(W.abs())
    costi = (turnover * cost_vec).sum(1).shift(1).fillna(0.0)
    short = (-Wl.clip(upper=0)).sum(1) * costo_short / 12
    R = tb + lordo_pnl - costi - short
    info = pd.DataFrame({
        "posizioni": (Wl != 0).sum(1), "lordo": Wl.abs().sum(1), "netto": Wl.sum(1),
        "turnover_mese": turnover.sum(1).shift(1).fillna(0.0), "costi": costi,
    })
    return R, info


def metriche(R, tb, bench=None, info=None):
    R = R.dropna(); tb = tb.reindex(R.index).ffill()
    n = len(R); v = (1 + R).cumprod()
    cagr = v.iloc[-1] ** (12 / n) - 1
    vol = R.std() * np.sqrt(12)
    ex = R - tb
    sharpe = ex.mean() * 12 / (ex.std() * np.sqrt(12))
    mdd = (v / v.cummax() - 1).min()
    out = dict(inizio=str(R.index[0].date()), fine=str(R.index[-1].date()), mesi=n,
               cagr=cagr, vol=vol, sharpe=sharpe, mdd=mdd, calmar=cagr / abs(mdd), asimmetria=float(R.skew()))
    if bench is not None:
        b = bench.reindex(R.index)
        out["corr_azionario"] = float(R.corr(b))
        peggiori = b.nsmallest(max(10, n // 30)).index
        out["rend_medio_mesi_peggiori_azionario"] = float(R[peggiori].mean())
        out["azionario_mesi_peggiori"] = float(b[peggiori].mean())
    if info is not None:
        i = info.reindex(R.index)
        out["posizioni_medie"] = float(i["posizioni"].mean())
        out["leva_lorda_media"] = float(i["lordo"].mean())
        out["turnover_annuo"] = float(i["turnover_mese"].mean() * 12)
        out["costi_annui"] = float(i["costi"].mean() * 12)
    return out
