"""
SmartMoneyLab - Collana trend long-only, capitolo 2: test di base senza leva.
Media mobile a 10 mesi e golden cross 50/200 su S&P 500 (dal 1928), Nasdaq Composite, MSCI World, DAX, Nikkei 225, FTSE 100
e su 39 azioni singole. Indici in valuta locale (USD per S&P, Nasdaq, MSCI World), liquidita' al tasso a breve locale.
Usa il motore scripts/media-mobile-golden-cross-esplorazione.py e i risultati in ricerca/trend-long-only/output/.
Output: public/charts/<SLUG>/*.png, summary.json
"""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import numpy as np
import pandas as pd

S = Path(__file__).resolve().parent
_sp = importlib.util.spec_from_file_location("mmgc", S / "media-mobile-golden-cross-esplorazione.py")
X = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(X)

SLUG = "media-mobile-golden-cross-capitolo-2-test-base"
OUT = X.D.REPO / "public" / "charts" / SLUG
OUT.mkdir(parents=True, exist_ok=True)
RIS = X.OUT

import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import matplotlib.ticker as mt  # noqa: E402

NAVY, AZZ, ORO, GRIGIO, NERO, ROSSO, VERDE = "#1e3a8a", "#7b93d1", "#d97706", "#94a3b8", "#334155", "#dc2626", "#047857"
FONTE_SP = "Elaborazione SmartMoneyLab su dati Yahoo Finance, Robert Shiller e FRED. Dividendi inclusi, costo 0,10% per operazione. Valori in dollari."
FONTE_IDX = "Elaborazione SmartMoneyLab su dati Yahoo Finance, MSCI e FRED. Dividendi inclusi, costo 0,10% per operazione. Valuta locale."
FONTE_AZ = "Elaborazione SmartMoneyLab su dati Yahoo Finance. Prezzi rettificati per i dividendi, costo 0,10% per operazione."
C_BH, C_MA, C_GC = GRIGIO, NAVY, ORO
L_BH, L_MA, L_GC = "Comprare e tenere", "Media mobile 10 mesi", "Golden cross 50/200"


def it(x, d=1):
    return f"{x:,.{d}f}".replace(",", "@").replace(".", ",").replace("@", ".")


def pct(d=0):
    return mt.FuncFormatter(lambda v, _: it(v, d) + "%")


def _stile(ax, titolo, ylab=""):
    ax.set_title(titolo, fontsize=13, fontweight="bold", color="#0f172a", loc="left", pad=12)
    ax.set_ylabel(ylab, fontsize=10, color="#475569")
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    ax.grid(axis="y", color="#e2e8f0", lw=0.8)
    ax.tick_params(labelsize=9, colors="#475569")
    ax.set_axisbelow(True)


def _salva(fig, nome, fonte):
    fig.text(0.01, 0.01, fonte, fontsize=7.5, color="#94a3b8")
    fig.tight_layout(rect=(0, 0.03, 1, 1)); fig.savefig(OUT / nome, dpi=160); plt.close(fig)


def serie_sp():
    idx = X.indici()
    p, r, cash = idx["S&P 500"]
    pos = X.regole(p, r, cash)
    inizio = max(pos["MA10 mesi"].first_valid_index(), pos["Golden cross 50/200"].first_valid_index())
    rr, cc = r.loc[inizio:], cash.loc[inizio:]
    out = {L_BH: rr}
    for k, lab in [("MA10 mesi", L_MA), ("Golden cross 50/200", L_GC)]:
        R, _, _ = X.strategia(pos[k].loc[inizio:], rr, cc)
        out[lab] = R
    return pd.DataFrame(out).dropna(), idx


def g1_crescita(df):
    v = 100 * (1 + df).cumprod()
    fig, ax = plt.subplots(figsize=(11, 6))
    for lab, c, lw in [(L_BH, C_BH, 2.0), (L_GC, C_GC, 1.6), (L_MA, C_MA, 1.8)]:
        ax.plot(v.index, v[lab], color=c, lw=lw, label=f"{lab}: {it(v[lab].iloc[-1] / 100, 0)} volte")
    ax.set_yscale("log")
    tick = [100, 1_000, 10_000, 100_000, 1_000_000]
    ax.set_yticks(tick); ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda x, _: it(x, 0) + " $"))
    ax.yaxis.set_minor_formatter(mt.NullFormatter())
    ax.legend(frameon=False, fontsize=10, loc="upper left")
    _stile(ax, "S&P 500 dal 1928: 100 dollari investiti con le tre strategie", "Valore (scala logaritmica)")
    _salva(fig, "01_sp500_crescita_dal_1928.png", FONTE_SP)


def g2_drawdown(df):
    fig, ax = plt.subplots(figsize=(11, 6))
    for lab, c, a in [(L_BH, C_BH, 0.35), (L_MA, C_MA, 0.0)]:
        v = (1 + df[lab]).cumprod(); dd = (v / v.cummax() - 1) * 100
        if a:
            ax.fill_between(dd.index, dd, 0, color=c, alpha=a, lw=0, label=f"{lab} (peggiore {it(dd.min(), 0)}%)")
        else:
            ax.plot(dd.index, dd, color=c, lw=1.2, label=f"{lab} (peggiore {it(dd.min(), 0)}%)")
    ax.yaxis.set_major_formatter(pct()); ax.set_ylim(-90, 2)
    ax.legend(frameon=False, fontsize=10, loc="lower right")
    _stile(ax, "S&P 500 dal 1928: perdita dal massimo precedente", "Calo dal massimo")
    _salva(fig, "02_sp500_perdite_dal_massimo.png", FONTE_SP)


def g3_decenni(dec):
    nomi = list(dec)
    lab_dec = [f"Anni '{n[2:4]}" if n not in ("2000s", "2010s", "2020s") else {"2000s": "2000-09", "2010s": "2010-19", "2020s": "2020-26"}[n] for n in nomi]
    x = np.arange(len(nomi)); w = 0.27
    fig, ax = plt.subplots(figsize=(11, 6))
    for i, (k, lab, c) in enumerate([("comprare e tenere", L_BH, C_BH), ("MA10 mesi", L_MA, C_MA), ("Golden cross 50/200", L_GC, C_GC)]):
        ax.bar(x + (i - 1) * w, [dec[n][k] * 100 for n in nomi], w, color=c, label=lab)
    ax.set_xticks(x); ax.set_xticklabels(lab_dec)
    ax.axhline(0, color=NERO, lw=0.8)
    ax.yaxis.set_major_locator(mt.MultipleLocator(5)); ax.yaxis.set_major_formatter(pct()); ax.set_ylim(-3, 23); ax.legend(frameon=False, fontsize=10, ncol=3, loc="upper left")
    _stile(ax, "S&P 500: rendimento annuo per decennio", "Rendimento annuo composto")
    _salva(fig, "03_sp500_decenni.png", FONTE_SP)


def g4_indici(res):
    nomi = list(res)
    x = np.arange(len(nomi)); w = 0.27
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 6))
    for i, (k, lab, c) in enumerate([("comprare e tenere", L_BH, C_BH), ("MA10 mesi", L_MA, C_MA), ("Golden cross 50/200", L_GC, C_GC)]):
        a1.bar(x + (i - 1) * w, [res[n][k]["cagr"] * 100 for n in nomi], w, color=c, label=lab)
        a2.bar(x + (i - 1) * w, [res[n][k]["mdd"] * 100 for n in nomi], w, color=c, label=lab)
    etich = [f"{n.replace(' Composite', '').replace(' 225', '')}\ndal {res[n]['comprare e tenere']['inizio'][:4]}" for n in nomi]
    for a, t, y in [(a1, "Rendimento annuo", "Rendimento annuo composto"), (a2, "Perdita massima", "Calo massimo dal picco")]:
        a.set_xticks(x); a.set_xticklabels(etich, fontsize=8.5)
        a.yaxis.set_major_formatter(pct()); _stile(a, t, y)
    a2.axhline(0, color=NERO, lw=0.8)
    a1.legend(frameon=False, fontsize=9, loc="upper right")
    _salva(fig, "04_sei_indici.png", FONTE_IDX)


def g5_finestre(df):
    m = (1 + df).resample("ME").prod() - 1
    n = 120; righe = []
    for i in range(0, len(m) - n + 1):
        w = m.iloc[i:i + n]; cg = (1 + w).prod() ** 0.1 - 1
        righe.append(dict(fine=w.index[-1], ma=(cg[L_MA] - cg[L_BH]) * 100, gc=(cg[L_GC] - cg[L_BH]) * 100))
    f = pd.DataFrame(righe).set_index("fine")
    fig, ax = plt.subplots(figsize=(11, 6))
    ax.fill_between(f.index, f.ma, 0, where=f.ma >= 0, color=VERDE, alpha=0.25, lw=0)
    ax.fill_between(f.index, f.ma, 0, where=f.ma < 0, color=ROSSO, alpha=0.2, lw=0)
    ax.plot(f.index, f.ma, color=C_MA, lw=1.6, label=L_MA)
    ax.plot(f.index, f.gc, color=C_GC, lw=1.1, alpha=0.9, label=L_GC)
    ax.axhline(0, color=NERO, lw=0.8)
    ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda v, _: ("+" if v > 0 else "") + it(v, 0) + " punti"))
    ax.legend(frameon=False, fontsize=10, loc="upper left")
    _stile(ax, "S&P 500: vantaggio annuo sul comprare e tenere in ogni periodo di 10 anni",
           "Differenza di rendimento annuo")
    ax.set_xlabel("Anno di fine del periodo di 10 anni", fontsize=9, color="#475569")
    _salva(fig, "05_sp500_finestre_10_anni.png", FONTE_SP)
    return f


def g6_sensibilita(sens, bh):
    ordine = ["MA 6 mesi", "MA 8 mesi", "MA 10 mesi", "MA 12 mesi", "MA 14 mesi", "20/100", "50/150", "50/200", "100/300", "prezzo/200"]
    etich = ["Media\n6 mesi", "Media\n8 mesi", "Media\n10 mesi", "Media\n12 mesi", "Media\n14 mesi",
             "Incrocio\n20/100", "Incrocio\n50/150", "Incrocio\n50/200", "Incrocio\n100/300", "Prezzo\nsopra 200 g"]
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(11, 7.5), sharex=True)
    col = [C_MA if o.startswith("MA") else C_GC for o in ordine]
    a1.bar(range(len(ordine)), [sens[o]["cagr"] * 100 for o in ordine], color=col)
    a1.axhline(bh["cagr"] * 100, color=NERO, ls="--", lw=1)
    a1.text(len(ordine) - 0.5, bh["cagr"] * 100 + 0.15, f"Comprare e tenere {it(bh['cagr'] * 100, 1)}%", ha="right", fontsize=9, color=NERO)
    a1.set_ylim(6, 11); a1.yaxis.set_major_formatter(pct())
    a2.bar(range(len(ordine)), [sens[o]["mdd"] * 100 for o in ordine], color=col)
    a2.axhline(bh["mdd"] * 100, color=NERO, ls="--", lw=1)
    a2.text(len(ordine) - 0.5, bh["mdd"] * 100 + 2, f"Comprare e tenere {it(bh['mdd'] * 100, 0)}%", ha="right", fontsize=9, color=NERO)
    a2.yaxis.set_major_formatter(pct()); a2.set_ylim(-90, 0)
    a2.set_xticks(range(len(ordine))); a2.set_xticklabels(etich, fontsize=8.5)
    _stile(a1, "S&P 500 dal 1928: varianti delle due regole", "Rendimento annuo")
    _stile(a2, "", "Perdita massima")
    _salva(fig, "06_sp500_varianti.png", FONTE_SP)


def g7_azioni(t):
    d = ((t["MA10 mesi|cagr"] - t.bh_cagr) * 100).sort_values()
    nomi = {"7203_T": "Toyota", "ADS_DE": "Adidas", "BAYN_DE": "Bayer", "DBK_DE": "Deutsche Bank", "ENI_MI": "Eni",
            "ISP_MI": "Intesa Sanpaolo", "MC_PA": "LVMH", "NESN_SW": "Nestlé", "SIE_DE": "Siemens", "VOW3_DE": "Volkswagen",
            "AAPL": "Apple", "AMZN": "Amazon", "ASML": "ASML", "BA": "Boeing", "BP": "BP", "C": "Citigroup", "CAT": "Caterpillar",
            "CVX": "Chevron", "DIS": "Disney", "F": "Ford", "GE": "General Electric", "GOOGL": "Alphabet", "IBM": "IBM",
            "INTC": "Intel", "JNJ": "Johnson & Johnson", "JPM": "JPMorgan", "KO": "Coca-Cola", "MCD": "McDonald's", "META": "Meta",
            "MRK": "Merck", "MSFT": "Microsoft", "NOK": "Nokia", "NVDA": "Nvidia", "PFE": "Pfizer", "PG": "Procter & Gamble",
            "SLB": "Schlumberger", "WMT": "Walmart", "XOM": "Exxon Mobil", "XRX": "Xerox"}
    fig, ax = plt.subplots(figsize=(11, 8.5))
    ax.barh([nomi.get(i, i) for i in d.index], d.values, color=[VERDE if v > 0 else ROSSO for v in d.values], height=0.7)
    ax.axvline(0, color=NERO, lw=0.8)
    ax.xaxis.set_major_formatter(mt.FuncFormatter(lambda v, _: ("+" if v > 0 else "") + it(v, 0) + " punti"))
    ax.tick_params(axis="y", labelsize=8)
    _stile(ax, "Media mobile a 10 mesi su 39 azioni: differenza di rendimento annuo", "")
    ax.grid(axis="y", visible=False); ax.grid(axis="x", color="#e2e8f0", lw=0.8)
    _salva(fig, "07_azioni_singole.png", FONTE_AZ)
    return d


def main():
    res = json.load(open(RIS / "indici.json"))
    df, _ = serie_sp()
    g1_crescita(df); g2_drawdown(df)
    g3_decenni(res["S&P 500"]["decenni"])
    g4_indici(res)
    f = g5_finestre(df)
    g6_sensibilita(res["S&P 500"]["sensibilita"], res["S&P 500"]["comprare e tenere"])
    t = pd.read_csv(RIS / "azioni.csv").set_index("titolo")
    d = g7_azioni(t)
    v = (1 + df).cumprod()
    summ = {
        "multipli_finali": {k: float(v[k].iloc[-1]) for k in v},
        "finestre_10a_mensili": {"n": len(f), "ma_batte": float((f.ma > 0).mean()), "gc_batte": float((f.gc > 0).mean()),
                                  "ma_min": float(f.ma.min()), "ma_max": float(f.ma.max()),
                                  "ma_min_fine": str(f.ma.idxmin().date()), "ma_max_fine": str(f.ma.idxmax().date())},
        "azioni": {"n": len(t), "ma_batte": float((d > 0).mean()), "ma_diff_mediana": float(d.median()),
                   "ma_mdd_migliore": float((t["MA10 mesi|mdd"] > t.bh_mdd).mean()),
                   "ma_mdd_mediana": float(t["MA10 mesi|mdd"].median()), "bh_mdd_mediana": float(t.bh_mdd.median()),
                   "gc_batte": float(((t["Golden cross 50/200|cagr"] - t.bh_cagr) > 0).mean()),
                   "gc_diff_mediana": float(((t["Golden cross 50/200|cagr"] - t.bh_cagr) * 100).median()),
                   "migliori": d.tail(5).round(2).to_dict(), "peggiori": d.head(5).round(2).to_dict()},
    }
    json.dump(summ, open(OUT / "summary.json", "w"), indent=1)
    print(json.dumps(summ, indent=1))


if __name__ == "__main__":
    main()
