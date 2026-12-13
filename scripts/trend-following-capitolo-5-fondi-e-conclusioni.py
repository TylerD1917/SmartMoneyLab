"""
SmartMoneyLab - Trend following, capitolo 5: il nostro modello contro i fondi e gli ETF reali, e le conclusioni (USD)

Fondi: prezzi rettificati per le distribuzioni (total return, al netto delle commissioni), data/Etf_trend/.
Nostro modello: rendimenti mensili del capitolo 2 (lordi di commissioni di gestione), anche al netto dell'1% annuo.
Portafogli: MSCI World + quota di trend following, ribilanciati ogni mese; e MSCI World 100% + trend 100% sovrapposto.
Periodo: fino a giugno 2026, in dollari.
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

SLUG = "trend-following-capitolo-5-fondi-e-conclusioni"
OUT = D.REPO / "public" / "charts" / SLUG
OUT.mkdir(parents=True, exist_ok=True)
FINE = "2026-06-01"
CAP2 = D.REPO / "public/charts/trend-following-capitolo-2-analisi-quantitativa/rendimenti_mensili_usd.csv"
FONDI = {  # ticker: (nome, tipo)
    "AQMIX": "AQR Managed Futures (AQMIX)", "ASFYX": "AlphaSimplex Managed Futures (ASFYX)",
    "WTMF": "WisdomTree Managed Futures (WTMF)", "FMF": "First Trust Managed Futures (FMF)",
    "PQTIX": "PIMCO TRENDS Managed Futures (PQTIX)", "DBMF": "iMGP DBi Managed Futures (DBMF)",
    "KMLM": "KFA Mount Lucas (KMLM)", "CTA": "Simplify Managed Futures (CTA)",
}
COMMISSIONE = 0.01
P, SM, W = "Trend following, modello preciso", "Trend following, modello semplificato", "MSCI World"


def carica():
    r = pd.read_csv(CAP2, index_col=0, parse_dates=True)
    tb = D.fred(D.DATA / "Bonds/DTB3.csv") / 100
    tb = (tb.resample("MS").mean() / 12).reindex(r.index).ffill()
    f = {}
    for tk in FONDI:
        s = pd.read_csv(D.DATA / f"Etf_trend/{tk}.csv", index_col=0, parse_dates=True)["Close"]
        m = s.resample("ME").last()
        m.index = m.index.to_period("M").to_timestamp()
        # primo mese completo: dal mese successivo al primo prezzo
        f[tk] = m.pct_change().iloc[1:].loc[:FINE]
    return r, tb, pd.DataFrame(f)


def metr(R, tb):
    R = R.dropna(); t = tb.reindex(R.index).ffill(); ex = R - t
    v = (1 + R).cumprod()
    return dict(inizio=str(R.index[0].date()), cagr=float(v.iloc[-1] ** (12 / len(R)) - 1), vol=float(R.std() * np.sqrt(12)),
                sharpe=float(ex.mean() * 12 / (ex.std() * np.sqrt(12))), mdd=float((v / v.cummax() - 1).min()))


def miscela(a, b, q):
    return (1 - q) * a + q * b


def sovrapposto(world, trend, tb):
    """100% azionario + 100% trend following: il trend contribuisce solo il rendimento in eccesso sulla liquidita'."""
    return world + (trend - tb)


# ------------------------------------------------------------------ grafici
import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import matplotlib.ticker as mt  # noqa: E402

NAVY, AZZ, ORO, GRIGIO, NERO, ROSSO, VERDE = "#1e3a8a", "#7b93d1", "#d97706", "#94a3b8", "#334155", "#dc2626", "#047857"
FONTE = "Elaborazione SmartMoneyLab su dati Yahoo Finance (fondi, al netto delle commissioni), MSCI, FRED. Valori in dollari."


def it(x, d=1):
    return f"{x:,.{d}f}".replace(",", "@").replace(".", ",").replace("@", ".")


def _stile(ax, titolo, ylab=""):
    ax.set_title(titolo, fontsize=13, fontweight="bold", color="#0f172a", loc="left", pad=12)
    ax.set_ylabel(ylab, fontsize=10, color="#475569")
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    ax.grid(axis="y", color="#e2e8f0", lw=0.8)
    ax.tick_params(labelsize=9, colors="#475569")


def _salva(fig, nome, rect=(0, 0.03, 1, 1)):
    fig.text(0.01, 0.01, FONTE, fontsize=7.5, color="#94a3b8")
    fig.tight_layout(rect=rect); fig.savefig(OUT / nome, dpi=160); plt.close(fig)


def grafico_crescita(serie, titolo, nome, stili):
    fig, ax = plt.subplots(figsize=(11, 6))
    fine = []
    for k, R in serie.items():
        col, ls, lw = stili[k]
        R = R.dropna()
        v = pd.concat([pd.Series([1.0], index=[R.index[0] - pd.offsets.MonthBegin(1)]), (1 + R).cumprod()])
        ax.plot(v.index, (v - 1) * 100, color=col, ls=ls, lw=lw, label=k)
        fine.append(((v.iloc[-1] - 1) * 100, v.index[-1], col))
    fine.sort(); ult = -1e9
    rng = max(f[0] for f in fine) - min(f[0] for f in fine)
    for y, x, col in fine:
        y2 = max(y, ult + rng * 0.045); ult = y2
        ax.annotate(f"{'+' if y >= 0 else ''}{it(y, 0)}%", (x, y2), xytext=(4, 0), textcoords="offset points",
                    fontsize=8.5, color=col, va="center")
    ax.axhline(0, color="#64748b", lw=0.8)
    ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda y, _: f"{it(y, 0)}%"))
    _stile(ax, titolo)
    ax.legend(fontsize=8.5, frameon=False, loc="upper left")
    _salva(fig, nome)


def grafico_sharpe(tab):
    nomi = list(tab.keys())
    fig, ax = plt.subplots(figsize=(11, 5.6))
    x = np.arange(len(nomi)); w = 0.27
    a = [tab[n]["fondo"]["sharpe"] for n in nomi]
    b = [tab[n]["semplificato"]["sharpe"] for n in nomi]
    c = [tab[n]["semplificato_netto"]["sharpe"] for n in nomi]
    ax.bar(x - w, a, w, color=GRIGIO, label="Fondo (al netto delle sue commissioni)")
    ax.bar(x, b, w, color=NAVY, label="Nostro modello semplificato, lordo")
    ax.bar(x + w, c, w, color=AZZ, label="Nostro modello, al netto di un 1% di commissioni")
    for xi, v in zip(x - w, a):
        ax.text(xi, v + 0.015 if v >= 0 else 0.015, it(v, 2), ha="center", fontsize=7.5)
    ax.set_xticks(x)
    ax.set_xticklabels([f"{n}\ndal {tab[n]['fondo']['inizio'][:4]}" for n in nomi], fontsize=8.5)
    ax.axhline(0, color="#64748b", lw=0.8)
    ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda y, _: it(y, 1)))
    _stile(ax, "Sharpe dei fondi di trend following e del nostro modello, ciascuno dall'avvio del fondo", "indice di Sharpe")
    ax.legend(fontsize=8, frameon=False, loc="upper left")
    _salva(fig, "02_sharpe_fondi.png")


def grafico_2022(v):
    v = pd.Series(v).sort_values()
    fig, ax = plt.subplots(figsize=(11, 5.6))
    cols = [ROSSO if k == "MSCI World" else (NAVY if "Nostro" in k else GRIGIO) for k in v.index]
    ax.barh(range(len(v)), v.values * 100, color=cols)
    for i, x in enumerate(v.values * 100):
        ax.text(x + (0.6 if x >= 0 else -0.6), i, f"{'+' if x >= 0 else ''}{it(x, 1)}%", va="center",
                ha="left" if x >= 0 else "right", fontsize=8.5)
    ax.set_yticks(range(len(v))); ax.set_yticklabels(v.index, fontsize=9)
    ax.axvline(0, color="#64748b", lw=0.8)
    ax.set_xlim(min(v.values * 100) - 8, max(v.values * 100) + 8)
    ax.xaxis.set_major_formatter(mt.FuncFormatter(lambda x, _: f"{it(x, 0)}%"))
    _stile(ax, "Il 2022, anno di azioni e obbligazioni in calo insieme: i fondi di trend following")
    ax.grid(axis="x", color="#e2e8f0", lw=0.8); ax.grid(axis="y", visible=False)
    _salva(fig, "03_anno_2022.png")


def grafico_miscele(mix):
    fig, axs = plt.subplots(1, 2, figsize=(12, 5))
    quote = [int(q * 100) for q in mix["1977"]["quote"]]
    for ax, chiave, tit in [(axs[0], "sharpe", "Sharpe"), (axs[1], "mdd", "Ribasso massimo")]:
        for per, col, lab in [("1977", NAVY, "1977-2026"), ("2010", ORO, "2010-2026")]:
            vals = [m[chiave] * (100 if chiave == "mdd" else 1) for m in mix[per]["metriche"]]
            ax.plot(quote, vals, color=col, lw=2.2, marker="o", ms=5, label=lab)
            for q, v in zip(quote, vals):
                ax.annotate(it(v, 2) if chiave == "sharpe" else f"{it(v, 0)}%", (q, v), xytext=(0, 7),
                            textcoords="offset points", ha="center", fontsize=7.5, color=col)
        ax.set_xticks(quote); ax.set_xticklabels([f"{q}%" for q in quote])
        ax.set_xlabel("quota di trend following nel portafoglio", fontsize=9, color="#475569")
        _stile(ax, tit)
        if chiave == "mdd":
            ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda y, _: f"{it(y, 0)}%"))
        else:
            ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda y, _: it(y, 2)))
    axs[0].legend(fontsize=8.5, frameon=False, loc="lower right")
    fig.suptitle("MSCI World più una quota di trend following (nostro modello semplificato, al netto dell'1%)",
                 fontsize=12.5, fontweight="bold", x=0.01, ha="left", color="#0f172a")
    _salva(fig, "04_portafoglio_con_trend.png", rect=(0, 0.03, 1, 0.94))


# ------------------------------------------------------------------ main
def main():
    r, tb, f = carica()
    tb = tb.loc[:FINE]
    nostro = {"preciso": r[P].loc[:FINE], "semplificato": r[SM].loc[:FINE]}
    nostro["semplificato_netto"] = nostro["semplificato"] - COMMISSIONE / 12
    world = r[W].loc[:FINE]
    summ = {"fine": FINE, "valuta": "USD", "commissione_ipotizzata": COMMISSIONE}

    # 1. ogni fondo contro il nostro modello sullo stesso periodo
    tab = {}
    for tk, nome in FONDI.items():
        Rf = f[tk].dropna(); idx = Rf.index
        riga = {"nome": nome, "fondo": metr(Rf, tb)}
        for k, R in nostro.items():
            riga[k] = metr(R.reindex(idx), tb)
            riga[f"corr_{k}"] = float(R.reindex(idx).corr(Rf))
        riga["msci"] = metr(world.reindex(idx), tb)
        riga["corr_fondo_msci"] = float(Rf.corr(world.reindex(idx)))
        tab[tk] = riga
    summ["fondi"] = tab

    # 2. media dei fondi con storia lunga, dal 2014 (AQMIX, ASFYX, WTMF, FMF, PQTIX)
    lunghi = ["AQMIX", "ASFYX", "WTMF", "FMF", "PQTIX"]
    media = f[lunghi].loc["2014-03-01":].mean(axis=1)
    summ["media_fondi_2014"] = {"fondi": lunghi, "media": metr(media, tb),
                                **{k: metr(R.reindex(media.index), tb) for k, R in nostro.items()},
                                "msci": metr(world.reindex(media.index), tb),
                                "corr_semplificato": float(media.corr(nostro["semplificato"].reindex(media.index)))}

    # 3. anni
    tutto = pd.concat([f, pd.DataFrame({"Nostro preciso": nostro["preciso"], "Nostro semplificato": nostro["semplificato"],
                                        "MSCI World": world})], axis=1).loc["2010":]
    anni = (1 + tutto).groupby(tutto.index.year).prod() - 1
    conta = tutto.notna().groupby(tutto.index.year).sum()
    anni = anni.where(conta >= 12)
    anni.to_csv(OUT / "rendimenti_annuali_usd.csv")
    summ["anni"] = {str(y): {k: (None if pd.isna(v) else float(v)) for k, v in anni.loc[y].items()} for y in [2014, 2016, 2018, 2020, 2022, 2023, 2024, 2025]}

    # 4. MSCI World + quota di trend (nostro semplificato al netto dell'1%; e AQMIX dal 2010)
    quote = [0.0, 0.1, 0.2, 0.3, 0.5]
    mix = {}
    for per, a in [("1977", "1977-01-01"), ("2010", "2010-02-01")]:
        w = world.loc[a:]; t = nostro["semplificato_netto"].loc[a:]
        mix[per] = {"quote": quote, "metriche": [metr(miscela(w, t, q), tb) for q in quote]}
    w10 = world.loc["2010-02-01":]; aq = f["AQMIX"].loc["2010-02-01":]
    mix["2010_aqmix"] = {"quote": quote, "metriche": [metr(miscela(w10, aq.reindex(w10.index), q), tb) for q in quote]}
    summ["miscele"] = mix

    # 5. sovrapposizione 100% + 100% (stile "trend enhanced")
    summ["sovrapposto"] = {}
    for per, a in [("1977", "1977-01-01"), ("2010", "2010-02-01")]:
        w = world.loc[a:]; t = nostro["semplificato_netto"].loc[a:]
        summ["sovrapposto"][per] = {"msci": metr(w, tb), "msci_piu_trend": metr(sovrapposto(w, t, tb.loc[a:]), tb),
                                    "corr": float(w.corr(t))}

    # 6. effetto delle commissioni sul nostro modello, 1977-2026
    summ["commissioni_1977"] = {str(c): metr(nostro["semplificato"] - c / 12, tb) for c in [0, 0.005, 0.01, 0.015, 0.02]}

    pd.concat([f, pd.DataFrame(nostro), world.rename("MSCI World")], axis=1).to_csv(OUT / "rendimenti_mensili_usd.csv")
    json.dump(summ, open(OUT / "summary.json", "w"), indent=1, default=float)

    stili = {"AQR (AQMIX)": (GRIGIO, "-", 1.6), "AlphaSimplex (ASFYX)": (AZZ, "-", 1.6),
             "Nostro modello semplificato, lordo": (NAVY, "-", 2.2),
             "Nostro modello, al netto dell'1%": (NAVY, "--", 1.8), "MSCI World": (ORO, "-", 1.6)}
    a = "2010-11-01"
    grafico_crescita({"AQR (AQMIX)": f["AQMIX"].loc[a:], "AlphaSimplex (ASFYX)": f["ASFYX"].loc[a:],
                      "Nostro modello semplificato, lordo": nostro["semplificato"].loc[a:],
                      "Nostro modello, al netto dell'1%": nostro["semplificato_netto"].loc[a:],
                      "MSCI World": world.loc[a:]},
                     "Rendimento cumulato da novembre 2010 a giugno 2026: due fondi storici e il nostro modello",
                     "01_crescita_fondi.png", stili)
    grafico_sharpe({tk.replace("", ""): v for tk, v in tab.items()})
    v22 = {FONDI[tk].split(" (")[0] + f" ({tk})": anni.loc[2022, tk] for tk in FONDI if pd.notna(anni.loc[2022, tk])}
    v22 = {k.replace(f" ({k.split('(')[-1]}", f" ({k.split('(')[-1]}"): x for k, x in v22.items()}
    v22["Nostro modello semplificato"] = anni.loc[2022, "Nostro semplificato"]
    v22["MSCI World"] = anni.loc[2022, "MSCI World"]
    grafico_2022(v22)
    grafico_miscele(mix)
    print(json.dumps({k: summ[k] for k in ["media_fondi_2014", "miscele", "sovrapposto", "commissioni_1977"]}, indent=1, default=float)[:6000])
    for tk, v in tab.items():
        print(tk, v["fondo"]["inizio"], {k: (round(v[k]["cagr"], 4), round(v[k]["sharpe"], 2), round(v[k]["mdd"], 3)) for k in ["fondo", "preciso", "semplificato", "semplificato_netto", "msci"]},
              "corr", round(v["corr_semplificato"], 2), round(v["corr_preciso"], 2), "fondo-msci", round(v["corr_fondo_msci"], 2))
    print((anni.loc[[2014, 2016, 2018, 2020, 2022, 2023, 2024, 2025]] * 100).round(1).to_string())


if __name__ == "__main__":
    main()
