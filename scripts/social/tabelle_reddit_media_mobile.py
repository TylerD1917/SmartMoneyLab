"""Tabelle in PNG per il post Reddit sulla media mobile a 10 mesi.

Uso: python scripts/social/tabelle_reddit_media_mobile.py
Output: social/reddit-media-mobile/tabella_1.png ... tabella_4.png
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parents[2] / "social" / "reddit-media-mobile"
OUT.mkdir(parents=True, exist_ok=True)

NAVY = "#1e3a8a"
NAVY_SCURO = "#172554"
GIALLO = "#fbbf24"
GRIGIO = "#64748b"
RIGA_ALT = "#f1f5f9"
VERDE = "#15803d"
SFONDO = "white"


def tabella(nome, numero, titolo, sottotitolo, gruppi, colonne, righe, note,
            larghezze, evidenzia=None, separatori=(), grassetto_righe=()):
    """gruppi: lista di (etichetta, col_inizio, col_fine) per l'intestazione superiore.
    evidenzia: funzione (riga, col) -> True se la cella va evidenziata in verde."""
    n = len(righe)
    h_riga = 0.42
    h_testa = 1.55 + (0.42 if gruppi else 0) + 0.45
    h_piede = 0.35 + 0.30 * len(note)
    W = sum(larghezze) + 0.6
    H = h_testa + h_riga * n + h_piede
    fig = plt.figure(figsize=(W, H), dpi=200)
    fig.patch.set_facecolor(SFONDO)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(H, 0)
    ax.axis("off")

    x0 = 0.3
    # banda titolo
    ax.add_patch(plt.Rectangle((0, 0), W, 1.35, color=NAVY))
    ax.text(x0, 0.52, f"Tabella {numero}", color=GIALLO, fontsize=13, fontweight="bold", va="center")
    ax.text(x0, 0.98, titolo, color="white", fontsize=15, fontweight="bold", va="center")
    ax.text(W - x0, 0.52, sottotitolo, color="#cbd5e1", fontsize=10, va="center", ha="right")

    xs = [x0]
    for w in larghezze:
        xs.append(xs[-1] + w)

    y = 1.55
    if gruppi:
        for etich, a, b in gruppi:
            ax.text((xs[a] + xs[b + 1]) / 2, y + 0.2, etich, ha="center", va="center",
                    fontsize=10.5, fontweight="bold", color=NAVY)
            ax.plot([xs[a] + 0.08, xs[b + 1] - 0.08], [y + 0.38, y + 0.38], color=NAVY, lw=1.2)
        y += 0.42
    for i, c in enumerate(colonne):
        ha = "left" if i == 0 else "right"
        xx = xs[i] + 0.08 if i == 0 else xs[i + 1] - 0.08
        ax.text(xx, y + 0.22, c, ha=ha, va="center", fontsize=9.5, color=GRIGIO, fontweight="bold")
    y += 0.45
    ax.plot([x0, xs[-1]], [y, y], color=NAVY_SCURO, lw=1.5)

    for r, riga in enumerate(righe):
        if r % 2 == 1:
            ax.add_patch(plt.Rectangle((x0, y), xs[-1] - x0, h_riga, color=RIGA_ALT, lw=0))
        if r in separatori:
            ax.plot([x0, xs[-1]], [y, y], color=NAVY, lw=1.0)
        for i, v in enumerate(riga):
            ha = "left" if i == 0 else "right"
            xx = xs[i] + 0.08 if i == 0 else xs[i + 1] - 0.08
            col = "#0f172a"
            peso = "bold" if (i == 0 and r in grassetto_righe) else "normal"
            if evidenzia and i > 0 and evidenzia(r, i):
                col, peso = VERDE, "bold"
            ax.text(xx, y + h_riga / 2, v, ha=ha, va="center", fontsize=10.5, color=col, fontweight=peso)
        y += h_riga
    ax.plot([x0, xs[-1]], [y, y], color=NAVY_SCURO, lw=1.5)

    y += 0.3
    for nt in note:
        ax.text(x0, y + 0.08, nt, fontsize=8.5, color=GRIGIO, va="center")
        y += 0.30
    ax.text(W - x0, H - 0.2, "smartmoneylab.it", fontsize=8.5, color=GRIGIO, ha="right", va="center",
            style="italic")
    fig.savefig(OUT / nome, facecolor=SFONDO)
    plt.close(fig)


def num(s):
    return float(s.replace("%", "").replace(",", ".").replace("+", ""))


# ---------- Tabella 1: senza leva, 17 indici ----------
dati1 = [
    ("S&P 500", "USD", "1990", "10,9%", "0,52", "-55%", "9,5%", "0,59", "-24%"),
    ("Nasdaq-100", "USD", "1990", "15,3%", "0,57", "-83%", "13,8%", "0,63", "-36%"),
    ("MSCI World", "USD", "1990", "7,9%", "0,39", "-58%", "7,7%", "0,53", "-25%"),
    ("Russell 2000", "USD", "1990", "9,7%", "0,41", "-59%", "7,0%", "0,36", "-40%"),
    ("CAC 40", "EUR", "1991", "8,1%", "0,36", "-63%", "7,2%", "0,39", "-30%"),
    ("IBEX 35", "EUR", "1994", "9,2%", "0,42", "-56%", "8,9%", "0,55", "-31%"),
    ("Euro Stoxx 50", "EUR", "2008", "6,2%", "0,34", "-52%", "3,8%", "0,28", "-25%"),
    ("DAX", "EUR", "1990", "7,5%", "0,32", "-73%", "8,1%", "0,42", "-31%"),
    ("SMI", "CHF", "1991", "8,9%", "0,52", "-53%", "8,1%", "0,66", "-32%"),
    ("FTSE 100", "GBP", "1990", "7,8%", "0,29", "-47%", "7,0%", "0,31", "-18%"),
    ("Nikkei 225", "JPY", "1990", "3,2%", "0,22", "-76%", "4,1%", "0,29", "-40%"),
    ("Hang Seng", "HKD", "1990", "9,2%", "0,37", "-64%", "8,0%", "0,38", "-45%"),
    ("ASX 200", "AUD", "1990", "9,0%", "0,35", "-52%", "7,2%", "0,28", "-23%"),
    ("TSX", "CAD", "1990", "9,2%", "0,43", "-49%", "9,1%", "0,59", "-18%"),
    ("KOSPI", "KRW", "1997", "11,5%", "0,46", "-55%", "12,4%", "0,63", "-40%"),
    ("Shanghai", "CNY", "1998", "6,3%", "0,29", "-71%", "7,7%", "0,41", "-43%"),
    ("Sensex", "INR", "1998", "12,8%", "0,56", "-60%", "12,4%", "0,66", "-42%"),
]


def ev1(r, i):
    if i < 6:
        return False
    return num(dati1[r][i]) > num(dati1[r][i - 3])


tabella(
    "tabella_1.png", 1, "Media mobile a 10 mesi senza leva, 17 indici",
    "dal 1990 o dalla prima data disponibile, a giugno 2026",
    [("Comprare e tenere", 3, 5), ("Media mobile 10 mesi", 6, 8)],
    ["Indice", "Valuta", "Dal", "Rend. annuo", "Sharpe", "Perdita max", "Rend. annuo", "Sharpe", "Perdita max"],
    dati1,
    ["In verde i valori della media mobile migliori del comprare e tenere.",
     "Dividendi reinvestiti, liquidità al tasso a breve locale, costo 0,10% per operazione, senza tasse.",
     "Valuta locale. Per gli indici europei, la liquidità rende il tasso a breve tedesco."],
    [1.9, 0.85, 0.75, 1.3, 1.0, 1.3, 1.3, 1.0, 1.3],
    evidenzia=ev1,
)

# ---------- Tabella 2: con leva, 3 indici ----------
dati2 = [
    ("S&P 500, comprare e tenere 1x", "10,9%", "18,0%", "0,52", "-55%"),
    ("ETF 2x, comprare e tenere", "14,8%", "36,0%", "0,49", "-88%"),
    ("Media 10 mesi con ETF 1,5x", "11,9%", "18,3%", "0,56", "-36%"),
    ("Media 10 mesi con ETF 2x", "14,2%", "24,4%", "0,56", "-45%"),
    ("Nasdaq-100, comprare e tenere 1x", "15,3%", "26,4%", "0,57", "-83%"),
    ("ETF 2x, comprare e tenere", "19,5%", "52,8%", "0,55", "-99%"),
    ("Media 10 mesi con ETF 1,5x", "17,6%", "28,9%", "0,61", "-50%"),
    ("Media 10 mesi con ETF 2x", "20,6%", "38,5%", "0,61", "-63%"),
    ("MSCI World, comprare e tenere 1x", "7,9%", "15,8%", "0,39", "-58%"),
    ("ETF 2x, comprare e tenere", "9,3%", "31,6%", "0,35", "-85%"),
    ("Media 10 mesi con ETF 1,5x", "9,4%", "14,7%", "0,50", "-41%"),
    ("Media 10 mesi con ETF 2x", "11,1%", "19,6%", "0,50", "-53%"),
]
tabella(
    "tabella_2.png", 2, "La media mobile con gli ETF a leva",
    "1990 - giugno 2026, USD, senza tasse",
    None,
    ["", "Rend. annuo", "Volatilità", "Sharpe", "Perdita max"],
    dati2,
    ["ETF a leva simulati con reset giornaliero: leva x rendimento - (leva - 1) x (T-bill + 0,48%) - TER (0,45% per 1,5x, 0,60% per 2x).",
     "Fuori dal mercato: liquidità al tasso dei T-bill. Costo 0,10% per operazione."],
    [3.6, 1.35, 1.3, 1.0, 1.35],
    separatori=(4, 8), grassetto_righe=(0, 4, 8),
)

# ---------- Tabella 3: periodi di 10 anni ----------
dati3 = [
    ("Comprare e tenere 1x: rendimento annuo mediano", "9,5%", "13,5%", "7,3%"),
    ("periodo peggiore", "-3,0%", "-7,0%", "-2,2%"),
    ("perdita massima mediana", "-45%", "-50%", "-47%"),
    ("Media 10 mesi con ETF 2x: rendimento annuo mediano", "16,3%", "21,4%", "13,5%"),
    ("periodo peggiore", "+6,7%", "+1,0%", "+7,1%"),
    ("perdita massima mediana", "-30%", "-46%", "-25%"),
    ("quota di periodi in cui batte l'indice", "89%", "77%", "93%"),
]
tabella(
    "tabella_3.png", 3, "Tutti i periodi di 10 anni dal 1990",
    "107 periodi, uno ogni 3 mesi, USD, senza tasse",
    None,
    ["", "S&P 500", "Nasdaq-100", "MSCI World"],
    dati3,
    ["Stesso modello della tabella 2. Nessun periodo di 10 anni in perdita con la media mobile."],
    [5.4, 1.4, 1.5, 1.5],
    separatori=(3,), grassetto_righe=(0, 3),
)

# ---------- Tabella 4: in euro, con tasse italiane ----------
dati4 = [
    ("S&P 500", "9,8% / -61%", "8,5% / -38%", "11,1% / -45%"),
    ("Nasdaq-100", "14,5% / -82%", "14,3% / -56%", "16,9% / -69%"),
    ("MSCI World", "7,0% / -58%", "6,9% / -36%", "8,3% / -47%"),
]
tabella(
    "tabella_4.png", 4, "In euro, con costi reali e tasse italiane",
    "1990 - giugno 2026, 5.000 € su Fineco",
    None,
    ["Rendimento annuo netto / perdita max", "Comprare e tenere", "Media 10 mesi 1,5x", "Media 10 mesi 2x"],
    dati4,
    ["Commissioni Fineco, quote intere, 26% su plusvalenze e dividendi, bollo 0,2%.",
     "Le minusvalenze da ETF (redditi diversi) non si compensano con le plusvalenze da ETF (redditi di capitale).",
     "Le tasse costano 3-5 punti l'anno alla strategia, circa 1 punto al comprare e tenere."],
    [3.6, 2.0, 2.1, 2.0],
)
print("ok", sorted(p.name for p in OUT.glob("tabella_*.png")))
