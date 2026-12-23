"""
SmartMoneyLab — Generatore di reel animati per Instagram
=========================================================

Genera un reel verticale 9:16 (1080×1920) animato a partire da un CSV di
equity curve. Le curve crescono frame-by-frame da sinistra a destra,
con titolo, etichette finali e watermark SmartMoneyLab.

Pensato come template riusabile su tutti gli articoli del blog (Tipo A
"test di strategia", Tipo B "curiosità data-driven", Tipo C "test di
portafogli reali"). Ogni articolo produce un equity_curves_*.csv:
puntando questo script al CSV giusto otteniamo il reel in pochi secondi.

Dipendenze:
- matplotlib (per FuncAnimation)
- pandas (per leggere il CSV)
- ffmpeg installato sul sistema (per export MP4)
  Windows: winget install ffmpeg  oppure  https://www.gyan.dev/ffmpeg/builds/
  Mac:     brew install ffmpeg
  Linux:   apt install ffmpeg
- Fallback automatico a GIF tramite Pillow se ffmpeg non e' disponibile.

Uso da linea di comando:
  python scripts/social/generate_reel.py \\
    --csv public/charts/<slug>/equity_curves_full.csv \\
    --slug <slug> \\
    --title "Una strategia LEAPS batte il mercato?" \\
    --columns leaps_nav,bh_nav \\
    --labels "Strategia LEAPS,Buy & Hold S&P 500" \\
    --duration 15

Uso programmatico (vedi la sezione __main__ dello script):
  from generate_reel import generate_reel
  generate_reel(
      csv_path="public/charts/strategia-leaps-vs-buy-and-hold/equity_curve_full.csv",
      out_path="social/strategia-leaps-vs-buy-and-hold/reel_animato.mp4",
      columns=["leaps_nav", "bh_nav"],
      labels=["Strategia LEAPS 70/30", "Buy & Hold S&P 500"],
      title="Una strategia LEAPS batte il mercato?",
      subtitle="49 anni di backtest, 1977-2025",
      duration_seconds=15,
  )

Autore: SmartMoneyLab — 2026.
"""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.animation as animation
import matplotlib.dates as mdates
import numpy as np
import pandas as pd
from matplotlib.ticker import FuncFormatter, MaxNLocator

# Reel Instagram: 9:16 verticale @ 30fps
WIDTH_PX = 1080
HEIGHT_PX = 1920
FPS = 30
DPI = 100  # 10.8 x 19.2 inches @ 100 dpi = 1080 x 1920

# Palette SmartMoneyLab — versione per BG royal blue (slide IG SML)
# Tutti i colori scelti per garantire buon contrasto su royal blue
# #1e40af, evitando ROSSO (semantica "perdita" in finanza) e NERO
# (contrasto insufficiente). Il navy SML #1e3a8a sparirebbe sullo sfondo
# blu, quindi NON usarlo come colore curva nel reel.
# Palette estesa a 8 colori (decisione 2026-06-14) per supportare
# articoli con molte curve simultanee.
COLORS = [
    "#fbbf24",   # ambra brillante (strategia / portafoglio testato)
    "#ffffff",   # bianco (benchmark principale)
    "#86efac",   # verde lime
    "#fda4af",   # rosa
    "#fde047",   # giallo limone (piu' freddo dell'ambra)
    "#c4b5fd",   # lavanda (viola chiaro)
    "#fb923c",   # arancione acceso (Tailwind orange-400)
    "#9a3412",   # marrone bruciato (Tailwind orange-800, terra di Siena)
]

# Background royal blue tipico delle slide SmartMoneyLab
BG_COLOR = "#1e40af"        # royal blue (Tailwind blue-800)
FG_COLOR = "#ffffff"        # bianco puro
GRID_COLOR = "#ffffff"      # bianco con alpha basso (vedi sotto)
GRID_ALPHA = 0.15
WATERMARK_COLOR = "#dbeafe"  # bianco molto leggermente bluastro
LOGO_COLOR = "#ffffff"


VALUTA = "€"   # cambiabile da riga di comando con --valuta (es. "$" per titoli americani)


def _format_eur(value: float) -> str:
    """Formatta un valore monetario 'pretty' nella valuta VALUTA."""
    if abs(value) >= 1_000_000:
        return f"{VALUTA}{value/1_000_000:.1f}M".replace(".", ",")
    if abs(value) >= 1_000:
        return f"{VALUTA}{value/1_000:.0f}k"
    return f"{VALUTA}{value:.0f}"


def _format_multiplo(value: float) -> str:
    """Formatta una crescita come multiplo del capitale iniziale ("499x").

    Si usa con --absolute quando la serie parte da 1: su orizzonti lunghi il
    multiplo e' molto piu' leggibile della percentuale ("499x" invece di
    "+49.848%") e, a differenza della percentuale, convive con la scala
    logaritmica, che e' quella che fa vedere le differenze anche nei primi
    decenni invece di schiacciarle sullo zero.
    """
    if abs(value) >= 1000:
        return f"{value:,.0f}x".replace(",", ".")
    if abs(value) >= 10 or float(value).is_integer():
        return f"{value:.0f}x"
    return f"{value:.1f}x".replace(".", ",")


MESI_IT = ["gen", "feb", "mar", "apr", "mag", "giu",
           "lug", "ago", "set", "ott", "nov", "dic"]


def _data_breve(d, giorni_totali: int) -> str:
    """Etichetta di data compatta e in italiano.

    Sotto i tre mesi serve il giorno ("12 set"), fino a tre anni basta il
    mese ("set 2026"), oltre basta l'anno.
    """
    mese = MESI_IT[d.month - 1]
    if giorni_totali <= 95:
        return f"{d.day} {mese}"
    if giorni_totali <= 1100:
        return f"{mese} {d.year}"
    return str(d.year)


def _format_pct(value: float, decimali: int = 0) -> str:
    """Formatta come '+X%' / '-X%'.

    Usato in modalita' --percentage: le curve rappresentano variazioni
    rispetto al punto iniziale (base 0). I decimali non sono fissi: su un
    backtest di trent'anni l'intero basta e avanza (+251%), ma su un mese di
    esperimento l'intero schiaccerebbe tutto il racconto in "-2%" contro
    "+0%". Li sceglie _decimali_pct guardando l'escursione della serie.
    """
    sign = "+" if value >= 0 else ""
    testo = f"{sign}{value:.{decimali}f}%"
    return testo.replace(".", ",") if decimali else testo


def _decimali_pct(span: float) -> int:
    """Quanti decimali servono alle etichette, data l'escursione in punti."""
    return 1 if span < 25 else 0


def _spread(ys, gap, lo, hi):
    """Distanzia verticalmente le etichette finali di almeno `gap`.

    Quando due curve arrivano allo stesso valore (es. -1,0% e -1,2%) le due
    etichette si sovrappongono e diventano illeggibili. Qui si tengono i dot
    sul punto vero e si spostano solo i testi: passata dal basso verso l'alto
    per imporre la distanza minima, poi rientro nel riquadro.
    """
    ordine = sorted(range(len(ys)), key=lambda i: ys[i])
    out = list(ys)
    for k, i in enumerate(ordine):
        if k == 0:
            continue
        prec = out[ordine[k - 1]]
        if out[i] - prec < gap:
            out[i] = prec + gap
    # se la pila sfonda il bordo alto, la si riabbassa in blocco
    eccesso = out[ordine[-1]] - hi
    if eccesso > 0:
        for i in ordine:
            out[i] -= eccesso
    for k, i in enumerate(ordine):
        if out[i] < lo:
            out[i] = lo + k * gap
    return out


def _pchip_upsample(y, n_out):
    """Interpola y (valori a passo uniforme) su n_out punti con spline cubica di
    Hermite MONOTONA (Fritsch-Carlson): curve morbide 'chart-race' senza picchi
    artificiali fra i punti (niente overshoot su dati finanziari)."""
    y = np.asarray(y, dtype=float)
    validi = np.flatnonzero(~np.isnan(y))
    if len(validi) == 0:
        return np.full(max(n_out, len(y)), np.nan)
    # Coda di NaN (serie che finisce prima): interpolo solo il tratto valido
    # e lascio NaN dopo, cosi' la curva si ferma dove finiscono i dati.
    ultimo = int(validi[-1])
    if ultimo < len(y) - 1:
        quota = ultimo / (len(y) - 1)
        n_val = max(int(round(n_out * quota)) + 1, 2)
        testa = _pchip_upsample(y[: ultimo + 1], n_val)
        return np.concatenate([testa, np.full(n_out - len(testa), np.nan)])[:n_out]
    n = len(y)
    if n < 3 or n_out <= n:
        return np.interp(np.linspace(0, n - 1, max(n_out, n)), np.arange(n), y)
    d = np.diff(y)  # passo unitario -> pendenze dei segmenti = differenze
    m = np.zeros(n)
    for k in range(1, n - 1):
        if d[k - 1] * d[k] <= 0:      # estremo locale -> pendenza 0 (no overshoot)
            m[k] = 0.0
        else:                          # media armonica pesata (Fritsch-Carlson, h=1)
            m[k] = 2.0 / (1.0 / d[k - 1] + 1.0 / d[k])
    m[0], m[-1] = d[0], d[-1]
    xd = np.linspace(0, n - 1, n_out)
    out = np.empty(n_out)
    for j, xx in enumerate(xd):
        k = min(int(np.floor(xx)), n - 2)
        t = xx - k
        h00 = 2 * t**3 - 3 * t**2 + 1
        h10 = t**3 - 2 * t**2 + t
        h01 = -2 * t**3 + 3 * t**2
        h11 = t**3 - t**2
        out[j] = h00 * y[k] + h10 * m[k] + h01 * y[k + 1] + h11 * m[k + 1]
    return out


def generate_reel(
    csv_path: str | Path,
    out_path: str | Path,
    columns: list[str],
    labels: list[str],
    title: str,
    subtitle: str = "",
    title_color: str | None = None,
    colors: list[str] | None = None,
    duration_seconds: int = 15,
    log_scale: bool = True,
    initial_capital: float | None = None,
    from_returns: bool = False,
    return_seed_value: float = 1000.0,
    percentage: bool = True,
    come_multiplo: bool = False,
    drawdown_panel: bool = False,
    rebase: bool = True,
    elapsed: bool = False,
    counter_label: str = "",
    counter_step_months: int = 1,
    fps: int | None = 60,
    smooth: bool = True,
    upsample: bool = True,
) -> Path:
    """
    Genera un reel animato MP4 (o GIF fallback) dal CSV.

    Parametri:
      csv_path:         path al CSV equity curve (prima colonna = Date)
      out_path:         path output (.mp4 o .gif)
      columns:          lista colonne del CSV da animare
      labels:           label da mostrare in legenda (stessa lunghezza di columns)
      title:            titolo principale del reel (1 riga)
      colors:           palette curve, una voce per colonna. Serve quando
                        due colonne vicine nella palette di default sono
                        troppo simili (es. ambra e giallo limone).
      title_color:      colore del titolo (default: bianco). Usa "#fbbf24"
                        (ambra/oro) per i titoli di serie ricorrenti.
      subtitle:         sottotitolo opzionale (1 riga, sotto titolo)
      duration_seconds: durata target del reel (default 15s)
      log_scale:        scala log su asse Y (default True, raccomandato per equity)
      initial_capital:  capitale iniziale per il "ticker numerico" (None = lo deduce)
      rebase:           in modalita' percentuale, riporta le curve a base 0 sul primo
                        punto (variazione % dall'inizio). False quando le colonne SONO
                        gia' percentuali di per se' (es. rendimento annuo a 10 anni per
                        mese di acquisto): si tengono i livelli e si formatta in %.
      counter_step_months: granularita' del contatore-data, in mesi (default 1).
                        Su cinquant'anni in diciotto secondi il mese cambia dodici
                        volte al secondo e non si legge: a 3 il contatore scatta di
                        trimestre in trimestre e resta fermo abbastanza da leggerlo.
      counter_label:    prefisso del contatore in alto, che diventa "<label> mese anno"
                        (es. "Compri a set 1981"). Serve ai reel in cui l'asse del tempo
                        e' la data di ACQUISTO e non la detenzione.
      fps:              framerate di export (None = FPS globale, 30). Alzarlo a 60
                        raddoppia i frame e rende il tratto molto piu' continuo.
      smooth:           modalita' "disegno continuo" (default False = comportamento
                        storico). Quando True:
                        - la punta della curva avanza per FRAZIONI di segmento
                          (interpolazione lineare fra due punti consecutivi) invece
                          di saltare da un punto al successivo. E' questa la causa
                          principale dell'effetto "a gradini" quando i frame sono
                          molti piu' dei punti del CSV (es. 450 frame su 30 punti
                          annuali = 15 frame fermi per ogni gradino).
                        - il progresso segue un easing smoothstep p^2*(3-2p):
                          ingresso morbido, accelerazione centrale, chiusura dolce.

    Restituisce il path effettivo del file generato.
    """
    csv_path = Path(csv_path)
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    if len(columns) != len(labels):
        raise ValueError("columns e labels devono avere stessa lunghezza")
    # Il tetto vale sulla palette di default. Se i colori sono passati a mano
    # (es. una rampa ordinata per una scala di leva) il limite e' quanti ne
    # sono stati forniti, non quanti ne ha la palette.
    disponibili = len(colors) if colors else len(COLORS)
    if len(columns) > disponibili:
        raise ValueError(
            f"Massimo {disponibili} curve supportate "
            f"({'colori passati con --colors' if colors else 'palette di default'})"
        )

    # ---- Carico il CSV ---- #
    df = pd.read_csv(csv_path, parse_dates=[0], index_col=0)
    # pandas recenti leggono le date in secondi: l'interpolazione piu' sotto lavora in nanosecondi
    df.index = pd.DatetimeIndex(df.index).as_unit("ns")
    # dropna(how="all") e non how="any": una serie puo' finire prima delle
    # altre (una coorte che esaurisce il capitale, un concorrente che esce).
    # In quel caso la curva si interrompe invece di troncare tutto il reel.
    df = df[columns].dropna(how="all")
    if len(df) == 0:
        raise ValueError("CSV vuoto dopo dropna sulle colonne richieste")

    # Se le colonne contengono rendimenti periodali (es. mensili) invece
    # di NAV cumulati, le converto cumulando da return_seed_value.
    if from_returns:
        nav = (1 + df).cumprod() * return_seed_value
        # Inserisco una riga "zero" coi seed iniziali per partire dal seed
        seed_row = pd.DataFrame({c: [return_seed_value] for c in df.columns},
                                 index=[df.index[0] - pd.DateOffset(months=1)])
        df = pd.concat([seed_row, nav]).sort_index()

    if initial_capital is None:
        initial_capital = float(df.iloc[0].max())

    # NAV conservato prima dell'eventuale conversione in percentuale: il
    # drawdown va calcolato sul capitale, non sulla variazione dal primo punto.
    df_nav = df.copy()

    # Modalita' percentuale: converte i NAV in variazione % dal primo punto.
    # Utile per reel dove il "quanto" e' meglio raccontato dal cambio (+251%)
    # che dal moltiplicatore assoluto (3.51x). Forza log_scale=False perche'
    # la scala log non gestisce valori negativi (es. -7% del bucket <$40).
    if percentage:
        if rebase:
            first = df.iloc[0]
            df = df.divide(first).subtract(1).multiply(100)
        log_scale = False

    # ---- Upsampling per curve morbide (look 'chart-race') ---- #
    # Interpola i punti (spesso mensili) su una griglia fitta con spline monotona:
    # il tratto risulta continuo e curvo, senza inventare picchi tra i dati reali.
    if upsample and len(df) >= 3:
        n_out = max(len(df), 360)
        xi = np.arange(len(df))
        xd = np.linspace(0, len(df) - 1, n_out)
        t_ns = df.index.astype("int64").to_numpy().astype("float64")
        new_index = pd.to_datetime(np.interp(xd, xi, t_ns).astype("int64"))
        df = pd.DataFrame({c: _pchip_upsample(df[c].values, n_out) for c in columns},
                          index=new_index)
        df_nav = pd.DataFrame({c: _pchip_upsample(df_nav[c].values, n_out) for c in columns},
                              index=new_index)

    # ---- Setup figura ---- #
    fig = plt.figure(figsize=(WIDTH_PX / DPI, HEIGHT_PX / DPI), dpi=DPI,
                      facecolor=BG_COLOR)
    # Forzo le dimensioni esatte per evitare arrotondamenti che cambiano
    # il rapporto 9:16 quando matplotlib genera i frame.
    fig.set_size_inches(WIDTH_PX / DPI, HEIGHT_PX / DPI, forward=True)
    # Layout: titolo in alto, grafico al centro, watermark in basso.
    # Lascio piu' margine a destra (era 5%, ora 14%) per ospitare le
    # etichette dei valori finali animati che seguono ogni curva.
    if drawdown_panel:
        # Il 9:16 lascia molto sfondo sotto al grafico: ci sta un pannello
        # "underwater" con la perdita dal massimo precedente, sincronizzato
        # con la curva principale. Serve nei confronti dove il punto non e'
        # solo quanto si guadagna ma quanto si scende per arrivarci.
        ax = fig.add_axes([0.10, 0.395, 0.76, 0.335])
        ax_dd = fig.add_axes([0.10, 0.165, 0.76, 0.175])
        ax_dd.set_facecolor(BG_COLOR)
    else:
        ax = fig.add_axes([0.10, 0.22, 0.76, 0.50])
        ax_dd = None
    ax.set_facecolor(BG_COLOR)

    # Logo "SML" in alto a destra (come slide IG)
    fig.text(0.93, 0.96, "SML", ha="right", va="top",
             color=LOGO_COLOR, fontsize=44, fontweight="bold",
             family="DejaVu Sans")

    # Titolo + sottotitolo (testi statici)
    palette = list(colors) if colors else COLORS

    fig.text(0.5, 0.85, title, ha="center", va="top",
             color=title_color or FG_COLOR, fontsize=30, fontweight="bold",
             wrap=True)
    if subtitle:
        fig.text(0.5, 0.79, subtitle, ha="center", va="top",
                 color=FG_COLOR, fontsize=22, fontweight="bold")

    # Watermark in basso, stile italic come la slide IG
    fig.text(0.5, 0.03, "SmartMoneyLab  →  smartmoneylab.it",
             ha="center", va="bottom", color=WATERMARK_COLOR,
             fontsize=15, fontstyle="italic")

    # Asse
    if log_scale:
        ax.set_yscale("log")
    ax.set_xlim(df.index[0], df.index[-1])
    # Margini Y piu' ampi (era 0.7/1.4, ora 0.55/1.8) per dare aria
    # alle etichette finali in alto e al pavimento in basso.
    # Non solo in modalita' percentuale: anche una serie in euro su scala
    # lineare puo' andare sotto zero (una differenza fra due strategie), e
    # il ramo moltiplicativo la taglierebbe via azzerando il minimo.
    if not log_scale:
        # Range simmetrico attorno a 0; gestisce valori negativi.
        _lo = float(df[columns].min().min())
        _hi = float(df[columns].max().max())
        # I minimi fissi (15 e 10 punti) erano tarati sui backtest decennali,
        # dove la curva arriva a +250%. Su un esperimento di un mese, con
        # escursione di dieci punti, schiacciavano il racconto in mezzo a un
        # asse da -20% a +15%. Proporzionali all'escursione reale, con un
        # pavimento piccolo perche' le etichette finali abbiano comunque aria.
        _span = max(_hi - _lo, 1e-9)
        pad_top = max(abs(_hi) * 0.20, _span * 0.22, 2.0)
        pad_bot = max(abs(_lo) * 0.40, _span * 0.18, 1.5)
        y_min = _lo - pad_bot
        y_max = _hi + pad_top
    else:
        y_min = max(df[columns].min().min() * 0.55, 1e-6)
        y_max = df[columns].max().max() * 1.8
    ax.set_ylim(y_min, y_max)
    ax.tick_params(colors=FG_COLOR, labelsize=13)
    for spine_name, spine in ax.spines.items():
        spine.set_visible(spine_name in ("left", "bottom"))
        spine.set_color(WATERMARK_COLOR)
        spine.set_alpha(0.7)
    ax.grid(True, color=GRID_COLOR, linestyle="--", linewidth=0.7,
            alpha=GRID_ALPHA)
    if elapsed:
        # In modalita' 'anni trascorsi' le date sull'asse x sono fittizie:
        # nascondo le etichette per non far leggere anni di calendario fuorvianti.
        ax.tick_params(axis="x", labelbottom=False)
        if ax_dd is not None:
            ax_dd.tick_params(axis="x", labelbottom=False)
    else:
        # Le date ISO per esteso si sovrapponevano fra loro su una serie
        # breve: poche tacche e formato corto, scelto in base alla durata.
        _giorni = (df.index[-1] - df.index[0]).days
        # Con il pannello drawdown le date stanno sotto a quello, non in mezzo.
        _ax_date = ax_dd if ax_dd is not None else ax
        _ax_date.xaxis.set_major_locator(MaxNLocator(nbins=4, prune="both"))
        _ax_date.xaxis.set_major_formatter(FuncFormatter(
            lambda v, _: _data_breve(mdates.num2date(v), _giorni)))
        if ax_dd is not None:
            ax.tick_params(axis="x", labelbottom=False)
    _dec = _decimali_pct(float(df[columns].max().max()) - float(df[columns].min().min())) \
        if percentage else 0
    if percentage:
        _y_formatter = lambda v: _format_pct(v, _dec)
    elif come_multiplo:
        _y_formatter = _format_multiplo
    else:
        _y_formatter = _format_eur
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: _y_formatter(v)))
    if percentage:
        # Linea 0% di riferimento (piu' visibile della griglia)
        ax.axhline(0, color=FG_COLOR, lw=1.0, alpha=0.5)

    # Linee (vuote inizialmente). Spessore ridotto a 3.0 (era 4.5) per
    # un look piu' pulito sui 49 anni di dati.
    lines = []
    end_labels = []
    for i, col in enumerate(columns):
        line, = ax.plot([], [], color=palette[i % len(palette)], lw=3.0,
                        solid_capstyle="round", solid_joinstyle="round")
        lines.append(line)
        # Etichetta animata alla fine della curva (mostra NAV corrente)
        txt = ax.text(0, 0, "", color=palette[i % len(palette)], fontsize=15, fontweight="bold",
                      ha="left", va="center")
        end_labels.append(txt)

    # Dot mobile sulla punta di ogni curva (look 'chart-race')
    dots = []
    for i in range(len(columns)):
        dot, = ax.plot([], [], marker="o", markersize=11, color=palette[i % len(palette)],
                       markeredgecolor=BG_COLOR, markeredgewidth=2.0,
                       linestyle="None", zorder=6)
        dots.append(dot)

    # ---- Pannello drawdown ---- #
    dd_lines = []
    dd_df = None
    if ax_dd is not None:
        dd_df = (df_nav[columns] / df_nav[columns].cummax() - 1.0) * 100.0
        ax_dd.set_xlim(df.index[0], df.index[-1])
        _dd_min = float(dd_df.min().min())
        ax_dd.set_ylim(_dd_min * 1.15 if _dd_min < 0 else -1.0, 3.0)
        ax_dd.axhline(0, color=FG_COLOR, lw=1.0, alpha=0.5)
        ax_dd.tick_params(colors=FG_COLOR, labelsize=12)
        for _sn, _sp in ax_dd.spines.items():
            _sp.set_visible(_sn in ("left", "bottom"))
            _sp.set_color(WATERMARK_COLOR)
            _sp.set_alpha(0.7)
        ax_dd.grid(True, color=GRID_COLOR, linestyle="--", linewidth=0.7,
                   alpha=GRID_ALPHA)
        ax_dd.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:.0f}%"))
        ax_dd.yaxis.set_major_locator(MaxNLocator(nbins=3))
        ax_dd.text(0.0, 1.04, "perdita dal massimo precedente",
                   transform=ax_dd.transAxes, color=FG_COLOR, fontsize=15,
                   fontweight="bold", ha="left", va="bottom")
        for i, col in enumerate(columns):
            _dl, = ax_dd.plot([], [], color=palette[i % len(palette)], lw=2.2,
                              solid_capstyle="round")
            dd_lines.append(_dl)

    # Legenda statica in basso al grafico
    handles = [plt.Line2D([], [], color=palette[i % len(palette)], lw=5, label=labels[i])
               for i in range(len(columns))]
    legend = ax.legend(handles=handles, loc="upper left",
                        facecolor=BG_COLOR, edgecolor=WATERMARK_COLOR,
                        labelcolor=FG_COLOR, fontsize=16, framealpha=0.0)
    for txt in legend.get_texts():
        txt.set_color(FG_COLOR)
    legend.get_frame().set_linewidth(0)

    # Anno corrente (sotto al sottotitolo, centrato sopra al grafico)
    year_txt = fig.text(0.5, 0.755, "", ha="center", va="top",
                         color=WATERMARK_COLOR, fontsize=22, fontweight="bold")

    # ---- Animation logic ---- #
    n_points = len(df)
    out_fps = int(fps) if fps else FPS
    n_frames = duration_seconds * out_fps
    # easing: un piccolo "intro" fermo + crescita + "outro" fermo
    intro_frames = int(out_fps * 0.5)
    outro_frames = int(out_fps * 1.5)
    growth_frames = n_frames - intro_frames - outro_frames

    # Asse x in unita' numeriche matplotlib: serve per poter interpolare la
    # posizione della punta della curva fra due punti consecutivi.
    x_num = mdates.date2num(df.index.to_pydatetime())
    y_cols = {col: df[col].values.astype(float) for col in columns}
    dd_cols = ({col: dd_df[col].values.astype(float) for col in columns}
               if dd_df is not None else {})
    # Ultimo punto valido di ogni serie: dopo quello la curva si ferma
    # invece di inseguire la testa su valori inesistenti.
    ultimi_validi = {c: int(np.flatnonzero(~np.isnan(v))[-1])
                     for c, v in y_cols.items() if np.any(~np.isnan(v))}
    t0 = pd.Timestamp(df.index[0])

    def _ease(p: float) -> float:
        """smoothstep: ingresso e uscita morbidi, centro piu' veloce."""
        p = min(max(p, 0.0), 1.0)
        return p * p * (3.0 - 2.0 * p)

    def progress_at_frame(f: int) -> float:
        """Progresso in [0,1] lungo la serie (frazionario in modalita' smooth)."""
        if f < intro_frames:
            return 0.0
        if f >= intro_frames + growth_frames:
            return 1.0
        raw = (f - intro_frames) / growth_frames
        return _ease(raw) if smooth else raw

    # distanza minima fra due etichette finali, in unita' dell'asse y
    # Il distanziamento delle etichette va fatto nello spazio in cui l'occhio
    # misura le distanze. Su scala logaritmica uno scarto lineare fisso e'
    # enorme in basso e invisibile in alto: con nove curve ravvicinate (es. una
    # scala di leva) le etichette dei valori alti finivano una sull'altra.
    _log_labels = bool(log_scale) and y_min > 0
    if _log_labels:
        _lo_lbl, _hi_lbl = np.log10(y_min), np.log10(y_max)
    else:
        _lo_lbl, _hi_lbl = y_min, y_max
    gap_etichette = (_hi_lbl - _lo_lbl) * 0.038

    def animate(frame: int):
        p = progress_at_frame(frame)
        teste: list[tuple[float, float]] = []
        if smooth:
            # Posizione frazionaria lungo la serie: i punti interi gia'
            # "disegnati" + un punto interpolato che scivola sul segmento
            # corrente. Il tratto avanza in modo continuo anche quando i
            # frame sono molti piu' dei punti del CSV.
            pos = p * (n_points - 1)
            i0 = int(np.floor(pos))
            i0 = min(max(i0, 0), n_points - 1)
            frac = pos - i0
            x_head = x_num[i0]
            if frac > 0 and i0 < n_points - 1:
                x_head = x_num[i0] + (x_num[i0 + 1] - x_num[i0]) * frac
            for i, col in enumerate(columns):
                yv = y_cols[col]
                fine = ultimi_validi[col]
                if i0 >= fine:
                    # La serie e' gia' finita: congelo testa, pallino ed
                    # etichetta sull'ultimo valore disponibile.
                    xs = x_num[: fine + 1]
                    ys = yv[: fine + 1]
                    x_t, y_head = x_num[fine], yv[fine]
                else:
                    xs = np.append(x_num[: i0 + 1], x_head)
                    y_head = yv[i0]
                    if frac > 0 and i0 < n_points - 1:
                        y_head = yv[i0] + (yv[i0 + 1] - yv[i0]) * frac
                    ys = np.append(yv[: i0 + 1], y_head)
                    x_t = x_head
                lines[i].set_data(xs, ys)
                teste.append((x_t, y_head))
                dots[i].set_data([x_t], [y_head])
                if dd_lines:
                    dv = dd_cols[col]
                    if i0 >= fine:
                        dd_lines[i].set_data(x_num[: fine + 1], dv[: fine + 1])
                    else:
                        d_head = dv[i0]
                        if frac > 0 and i0 < n_points - 1:
                            d_head = dv[i0] + (dv[i0 + 1] - dv[i0]) * frac
                        dd_lines[i].set_data(np.append(x_num[: i0 + 1], x_head),
                                             np.append(dv[: i0 + 1], d_head))
            head_ts = pd.Timestamp(mdates.num2date(x_head)).tz_localize(None)
        else:
            k = max(1, min(n_points, int(p * n_points))) if p < 1 else n_points
            x = df.index[:k]
            for i, col in enumerate(columns):
                y = df[col].values[:k]
                lines[i].set_data(x, y)
                if dd_lines:
                    dd_lines[i].set_data(df.index[:k], dd_df[col].values[:k])
                buoni = np.flatnonzero(~np.isnan(y))
                if len(buoni):
                    j = int(buoni[-1]); x, y = x[: j + 1], y[: j + 1]
                # Etichetta al punto finale
                if len(y) > 0:
                    teste.append((mdates.date2num(x[-1]), float(y[-1])))
                    dots[i].set_data([x[-1]], [y[-1]])
            head_ts = pd.Timestamp(x[-1])
        # Etichette finali: testo sul valore vero, posizione distanziata.
        if teste:
            _vals = [t[1] for t in teste]
            if _log_labels:
                _sicuri = [v if v > 0 else y_min for v in _vals]
                y_testi = [10 ** v for v in _spread(
                    [np.log10(v) for v in _sicuri], gap_etichette, _lo_lbl, _hi_lbl)]
            else:
                y_testi = _spread(_vals, gap_etichette, _lo_lbl, _hi_lbl)
            for i, (x_t, y_t) in enumerate(teste):
                end_labels[i].set_position((x_t, y_testi[i]))
                end_labels[i].set_text(f"  {_y_formatter(y_t)}")
        # Etichetta temporale: anno di calendario, oppure anni trascorsi
        # dall'inizio (modalita' elapsed, per reel 'forward da evento').
        if counter_label:
            # L'asse del tempo e' la data di acquisto: il contatore la legge
            # per esteso ("Compri a set 1981"), non come anno di detenzione.
            # Con passo > 1 il mese viene arrotondato in giu' al blocco
            # (trimestre, semestre) cosi' l'etichetta sta ferma e si legge.
            if counter_step_months >= 12:
                # Un mese in etichetta, con passo annuale, darebbe una
                # precisione che il contatore non ha: resta il solo anno.
                year_txt.set_text(f"{counter_label} {head_ts.year}")
            else:
                _m = head_ts.month - 1
                if counter_step_months > 1:
                    _m -= _m % counter_step_months
                year_txt.set_text(f"{counter_label} {MESI_IT[_m]} {head_ts.year}")
        elif elapsed:
            yrs = (head_ts - t0).days / 365.25
            year_txt.set_text(f"Anno {yrs:.0f}")
        elif (df.index[-1] - df.index[0]).days < 400:
            # Su una serie breve l'anno resta fermo per tutto il reel e non
            # dice niente: meglio far correre il giorno.
            year_txt.set_text(_data_breve(head_ts, 0))
        else:
            year_txt.set_text(str(head_ts.year))
        return lines + dd_lines + end_labels + dots + [year_txt]

    print(f"[reel] Generazione {n_frames} frame ({duration_seconds}s @ {out_fps}fps"
          f"{', smooth' if smooth else ''})…")
    anim = animation.FuncAnimation(
        fig, animate, frames=n_frames, interval=1000 / out_fps, blit=False,
    )

    # ---- Export ---- #
    ffmpeg_available = shutil.which("ffmpeg") is not None
    # savefig_kwargs forza dimensioni esatte 9:16 senza crop automatici
    # di matplotlib (bbox_inches='tight' implicito altrimenti puo' sballare
    # il rapporto del video finale).
    savefig_kwargs = {
        "facecolor": BG_COLOR,
        "bbox_inches": None,
        "pad_inches": 0,
    }

    if out_path.suffix.lower() == ".mp4" and ffmpeg_available:
        writer = animation.FFMpegWriter(
            fps=out_fps, bitrate=4500,
            metadata={"artist": "SmartMoneyLab", "title": title},
            extra_args=["-pix_fmt", "yuv420p"],  # compat IG
        )
        print(f"[reel] Export MP4 via ffmpeg -> {out_path}")
        anim.save(str(out_path), writer=writer, dpi=DPI,
                  savefig_kwargs=savefig_kwargs)
    else:
        if out_path.suffix.lower() == ".mp4":
            print("[reel] ffmpeg non trovato, fallback a GIF (file piu' grande)")
            out_path = out_path.with_suffix(".gif")
        print(f"[reel] Export GIF via Pillow -> {out_path}")
        writer = animation.PillowWriter(fps=out_fps)
        anim.save(str(out_path), writer=writer, dpi=DPI,
                  savefig_kwargs=savefig_kwargs)

    plt.close(fig)
    size_mb = out_path.stat().st_size / 1024 / 1024
    print(f"[reel] Done. Size: {size_mb:.1f} MB")
    return out_path


# -------------------------------------------------------------------- #
# CLI                                                                  #
# -------------------------------------------------------------------- #
def _split_lista(raw: str) -> list[str]:
    """Separa una lista da riga di comando.

    Default: la virgola. Se la stringa contiene una barra verticale si usa
    quella, cosi' le etichette italiane con la virgola decimale ("leva 1,40")
    non vengono spezzate a meta'.
    """
    sep = "|" if "|" in raw else ","
    return [x.strip() for x in raw.split(sep)]


def main():
    parser = argparse.ArgumentParser(description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--csv", required=True, help="CSV equity curve")
    parser.add_argument("--slug", required=True,
                        help="Slug articolo, usato per il path output")
    parser.add_argument("--title", required=True, help="Titolo principale")
    parser.add_argument("--subtitle", default="", help="Sottotitolo opzionale")
    parser.add_argument("--colors", default="",
                        help="Palette curve separata da virgole (una per colonna)")
    parser.add_argument("--title-color", default="",
                        help="Colore del titolo (es. #fbbf24 per oro/ambra)")
    parser.add_argument("--columns", required=True,
                        help="Colonne del CSV, separate da virgola")
    parser.add_argument("--labels", required=True,
                        help="Label legenda, separate da virgola")
    parser.add_argument("--duration", type=int, default=15,
                        help="Durata in secondi (default 15)")
    parser.add_argument("--no-log", action="store_true",
                        help="Disabilita scala log Y")
    parser.add_argument("--drawdown", action="store_true",
                        help="Aggiunge sotto al grafico un pannello con la "
                             "perdita dal massimo precedente di ogni curva.")
    parser.add_argument("--multiplo", action="store_true",
                        help="Con --absolute, formatta i valori come multiplo "
                             "del capitale iniziale (499x) invece che in euro. "
                             "Da usare con un CSV che parte da 1.")
    parser.add_argument("--percentage", action="store_true",
                        help="Mostra le curve come variazione %% dal punto iniziale "
                             "(disabilita automaticamente la scala log)")
    parser.add_argument("--elapsed", action="store_true",
                        help="Il contatore in alto mostra gli anni trascorsi dall'inizio "
                             "('Anno N') invece dell'anno di calendario. Per reel che "
                             "confrontano traiettorie forward da eventi in epoche diverse.")
    parser.add_argument("--from-returns", action="store_true",
                        help="Le colonne del CSV contengono rendimenti periodali, "
                             "non NAV cumulati. Lo script cumula partendo da "
                             "--seed (default 1000).")
    parser.add_argument("--seed", type=float, default=1000.0,
                        help="Valore iniziale del NAV cumulato (default 1000)")
    parser.add_argument("--fps", type=int, default=60,
                        help="Framerate di export (default 60 = tratto molto fluido).")
    parser.add_argument("--absolute", action="store_true",
                        help="Mostra valori assoluti invece della variazione %% dal punto "
                             "iniziale. DEFAULT: percentuale (standard per i rendimenti).")
    parser.add_argument("--pct-levels", action="store_true",
                        help="Le colonne sono GIA' percentuali (es. rendimento annuo): "
                             "le mostra come livelli, formattati in %%, senza riportarle "
                             "a base 0 sul primo punto.")
    parser.add_argument("--counter-label", default="",
                        help="Prefisso del contatore in alto, che diventa "
                             "'<label> mese anno' (es. --counter-label \"Compri a\" -> "
                             "'Compri a set 1981'). Per reel il cui asse del tempo e' "
                             "la data di acquisto.")
    parser.add_argument("--counter-step", type=int, default=1,
                        help="Granularita' in mesi del contatore-data (default 1). "
                             "Con 3 scatta di trimestre in trimestre; da 12 in su "
                             "mostra il solo anno. Su serie lunghe il mese cambia "
                             "troppo in fretta per essere letto.")
    parser.add_argument("--no-smooth", action="store_true",
                        help="Disegno 'a gradini' classico. DEFAULT: tratto continuo smooth.")
    parser.add_argument("--no-upsample", action="store_true",
                        help="Non infittire i punti con spline. DEFAULT: curve morbide.")
    parser.add_argument("--smooth", action="store_true",
                        help="Disegno continuo: la punta della curva avanza per frazioni "
                             "di segmento e il progresso segue un easing smoothstep. "
                             "Elimina l'effetto 'a gradini' quando i frame sono molti "
                             "piu' dei punti del CSV.")
    parser.add_argument("--out", default=None,
                        help="Path output esplicito (default social/<slug>/reel_animato.mp4). "
                             "Utile per generare varianti affiancate senza sovrascrivere.")
    parser.add_argument("--valuta", default="€",
                        help="Simbolo della valuta per i valori assoluti (default €).")
    args = parser.parse_args()
    global VALUTA
    VALUTA = args.valuta

    repo_root = Path(__file__).resolve().parent.parent.parent
    out_dir = repo_root / "social" / args.slug
    out_path = Path(args.out) if args.out else out_dir / "reel_animato.mp4"

    generate_reel(
        csv_path=args.csv,
        out_path=out_path,
        columns=_split_lista(args.columns),
        labels=_split_lista(args.labels),
        title=args.title,
        subtitle=args.subtitle,
        title_color=args.title_color or None,
        colors=_split_lista(args.colors) if args.colors else None,
        duration_seconds=args.duration,
        log_scale=not args.no_log,
        from_returns=args.from_returns,
        return_seed_value=args.seed,
        percentage=not args.absolute,
        come_multiplo=args.multiplo,
        drawdown_panel=args.drawdown,
        rebase=not args.pct_levels,
        elapsed=args.elapsed,
        counter_label=args.counter_label,
        counter_step_months=args.counter_step,
        fps=args.fps,
        smooth=not args.no_smooth,
        upsample=not args.no_upsample,
    )


if __name__ == "__main__":
    main()
