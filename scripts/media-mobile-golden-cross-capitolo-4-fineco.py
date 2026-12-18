"""
SmartMoneyLab - Collana trend long-only, capitolo 4: caso reale su Fineco con 5.000 euro.

Strategie (segnale: media mobile a 10 mesi sull'indice di prezzo in dollari, controllo a fine mese):
  - Comprare e tenere ETF 1x
  - Media 10 mesi 1,5x = meta' ETF 1x + meta' ETF 2x, ribilanciato a fine anno
  - Media 10 mesi 2x  = tutto ETF 2x
Mercati: S&P 500, Nasdaq-100, MSCI World. ETF UCITS reali come riferimento per TER e prezzo della quota.
Rendimenti degli ETF: simulati (indice total return in USD, ETF 2x a reset giornaliero con finanziamento T-bill + 0,48%
e TER), convertiti in euro con il cambio di fine mese (marco tedesco prima del 1999). Simulazione mensile.

Attriti modellati:
  - quote intere: si compra floor(importo / prezzo), il resto resta liquido. Il prezzo della quota all'inizio di ogni
    simulazione e' riportato al prezzo reale di dicembre 2026 dell'ETF corrispondente;
  - commissioni Conto Fineco Trading 0,19% (min 2,95 EUR, max 19 EUR) su acquisti e vendite;
  - meta' spread denaro-lettera per operazione;
  - imposta di bollo 0,2% annuo sul controvalore titoli al 31/12;
  - 26% sulle plusvalenze realizzate (costo medio ponderato), minusvalenze ETF non compensabili con plusvalenze ETF
    (redditi diversi contro redditi di capitale): accumulate ma non usate;
  - liquidita' 0% oppure 1% lordo (interessi tassati al 26%).
Il comprare e tenere liquida e paga le tasse alla fine del periodo.
Uso: python scripts/media-mobile-golden-cross-capitolo-4-fineco.py
Output: ricerca/trend-long-only/output/fineco_*.csv/json
"""
from __future__ import annotations

import importlib.util
import json
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd

S = Path(__file__).resolve().parent
_sp = importlib.util.spec_from_file_location("fin", S / "media-mobile-golden-cross-finestre.py")
argv = sys.argv; sys.argv = [argv[0]]
F = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(F)
sys.argv = argv
X, LV = F.X, F.LV
D = X.D
OUT = X.OUT

CAPITALE = 5000.0
TASSA = 0.26
BOLLO = 0.002
DAL = "1990-01-01"

# ETF reali: (nome, ISIN, TER, prezzo indicativo dicembre 2026 in EUR, meta' spread)
ETF = {
    "S&P 500": {"1x": ("iShares Core S&P 500 (CSSPX)", "IE00B5BMR087", 0.0007, 730.0, 0.0003),
                "2x": ("Xtrackers S&P 500 2x Leveraged (XS2L)", "LU0411078552", 0.0060, 300.0, 0.0010)},
    "Nasdaq 100": {"1x": ("Xtrackers Nasdaq 100 (XNAS)", "IE00BMFKG444", 0.0020, 59.0, 0.0005),
                   "2x": ("Amundi Nasdaq-100 Daily 2x (LQQ)", "FR0010342592", 0.0060, 9.6, 0.0010)},
    "MSCI World": {"1x": ("iShares Core MSCI World (SWDA)", "IE00B4L5Y983", 0.0020, 130.0, 0.0003),
                   "2x": ("Amundi MSCI World 2x Leveraged (LWLD)", "FR0014010HV4", 0.0060, 5.5, 0.0015)},
}


def commissione(controvalore):
    if controvalore <= 0:
        return 0.0
    return min(max(0.0019 * controvalore, 2.95), 19.0)


# ------------------------------------------------------------------ dati
def usd_per_euro_mensile():
    dem = pd.read_csv(D.DATA / "Valute" / "DEM_USD_1971_2001.csv")
    dem["dt"] = pd.to_datetime(dem["observation_date"])
    marco = pd.to_numeric(dem.set_index("dt")["EXGEUS"], errors="coerce").dropna()
    prima = (1.95583 / marco)
    prima.index = prima.index + pd.offsets.MonthEnd(0)
    prima = prima[prima.index < "1999-01-01"]
    dx = pd.read_csv(D.DATA / "Valute" / "DEXUSEU.csv")
    dx["dt"] = pd.to_datetime(dx["observation_date"])
    dopo = pd.to_numeric(dx.set_index("dt")["DEXUSEU"], errors="coerce").dropna().resample("ME").last()
    return pd.concat([prima, dopo]).sort_index()


def mercato_mensile(mk, p, r, cash_d):
    """Serie mensili: prezzo indice USD (segnale), rendimenti EUR degli ETF 1x e 2x."""
    t1 = ETF[mk]["1x"][2]
    e1 = r - t1 / 252
    e2 = LV.etf_leva(r, cash_d, 2.0)          # TER 0,60% gia' incluso
    m = pd.DataFrame({"p": p.resample("ME").last(),
                      "e1": (1 + e1).resample("ME").prod() - 1,
                      "e2": (1 + e2).resample("ME").prod() - 1})
    fx = usd_per_euro_mensile().reindex(m.index).ffill()
    conv = fx.shift(1) / fx                    # da USD a EUR
    m["e1"] = (1 + m["e1"]) * conv - 1
    m["e2"] = (1 + m["e2"]) * conv - 1
    m["fx"] = fx
    sma = m["p"].rolling(10).mean()
    m["segnale"] = (m["p"] > sma).astype(float)   # deciso a fine mese, vale per il mese successivo
    m.loc[sma.isna(), "segnale"] = np.nan
    return m.loc[:X.FINE]


# ------------------------------------------------------------------ simulatore
class Conto:
    def __init__(self, prezzi_iniziali, spread, liq_tasso, attriti=True, tasse=True, intere=True, compensa=False):
        self.cash = CAPITALE
        self.q = {"1x": 0, "2x": 0}
        self.costo = {"1x": 0.0, "2x": 0.0}        # costo fiscale totale (medio ponderato)
        self.px = dict(prezzi_iniziali)
        self.spread = spread
        self.liq = liq_tasso
        self.attriti, self.tasse, self.intere, self.compensa = attriti, tasse, intere, compensa
        self.zaino = 0.0
        self.comm = True
        self.tot_comm = self.tot_spread = self.tot_tasse = self.tot_bollo = self.minus = 0.0
        self.n_ordini = 0

    def _comm(self, x):
        return commissione(x) if self.comm else 0.0

    def valore_titoli(self):
        return sum(self.q[k] * self.px[k] for k in self.q)

    def valore(self):
        return self.cash + self.valore_titoli()

    def compra(self, k, importo):
        if importo <= 0:
            return
        px = self.px[k]
        if self.attriti:
            px_eff = px * (1 + self.spread[k])
            if self.intere:
                n = int(math.floor(importo / (px_eff * 1.0019)))
                while n > 0 and n * px_eff + self._comm(n * px_eff) > importo + 1e-9:
                    n -= 1
                if n <= 0:
                    return
            else:
                n = (importo - self._comm(importo)) / px_eff
            lordo = n * px_eff; c = self._comm(lordo)
            self.tot_comm += c; self.tot_spread += n * px * self.spread[k]; self.n_ordini += 1
        else:
            n = importo / px; lordo = n * px; c = 0.0
        self.cash -= lordo + c
        self.q[k] += n
        self.costo[k] += lordo + c

    def vendi(self, k, n=None):
        n = self.q[k] if n is None else n
        if n <= 0:
            return
        px = self.px[k]
        if self.attriti:
            px_eff = px * (1 - self.spread[k])
            lordo = n * px_eff; c = self._comm(lordo)
            self.tot_comm += c; self.tot_spread += n * px * self.spread[k]; self.n_ordini += 1
        else:
            lordo = n * px; c = 0.0
        quota_costo = self.costo[k] * n / self.q[k]
        netto = lordo - c
        g = netto - quota_costo
        t = 0.0
        if self.tasse:
            if g > 0:
                usa = min(self.zaino, g) if self.compensa else 0.0
                self.zaino -= usa
                t = TASSA * (g - usa)
            else:
                self.minus += -g
                self.zaino += -g
        self.tot_tasse += t
        self.cash += netto - t
        self.q[k] -= n
        self.costo[k] -= quota_costo

    def mese(self, e1, e2):
        if self.liq > 0 and self.cash > 0:
            i = self.cash * self.liq / 12
            self.cash += i * (1 - TASSA if self.tasse else 1)
        self.px["1x"] *= 1 + e1
        self.px["2x"] *= 1 + e2

    def bollo(self):
        if self.attriti:
            b = BOLLO * self.valore_titoli()
            self.cash -= b; self.tot_bollo += b


def simula(m, mk, strategia, liq=0.0, attriti=True, tasse=True, intere=True, compensa=False):
    """m: DataFrame mensile con e1, e2, segnale (indice = fine mese). Ritorna serie valore e riepilogo."""
    spread = {k: ETF[mk][k][4] for k in ("1x", "2x")}
    prezzi = {k: ETF[mk][k][3] for k in ("1x", "2x")}
    c = Conto(prezzi, spread, liq, attriti, tasse, intere, compensa)
    pesi = {"bh": {"1x": 1.0, "2x": 0.0}, "ma15": {"1x": 0.5, "2x": 0.5}, "ma2": {"1x": 0.0, "2x": 1.0}}.get(strategia)
    CORE = {"core50": 0.5, "core33": 1 / 3, "core25": 0.25}
    valori = []; espo = []
    date = m.index
    E1, E2, SEG, MESE = m["e1"].to_numpy(), m["e2"].to_numpy(), m["segnale"].to_numpy(), date.month.to_numpy()
    for i in range(len(date)):
        if i > 0:
            c.mese(E1[i], E2[i])
        if MESE[i] == 12:
            c.bollo()
        if i == len(date) - 1:
            break
        dentro = 1.0 if strategia == "bh" else SEG[i]
        investito = c.valore_titoli() > 0
        if strategia == "sw21":                  # 2x quando dentro, 1x quando fuori (si vende tutto a ogni cambio)
            vuoi, altro = ("2x", "1x") if dentro else ("1x", "2x")
            if c.q[altro] > 0:
                c.vendi(altro)
            if c.q[vuoi] == 0:
                c.compra(vuoi, max(c.cash, 0.0))
        elif strategia in CORE:                  # quota 1x sempre tenuta, il resto in ETF 2x solo quando dentro
            if i == 0:
                c.compra("1x", CAPITALE * CORE[strategia])
            if dentro and c.q["2x"] == 0:
                c.compra("2x", max(c.cash, 0.0))
            elif not dentro and c.q["2x"] > 0:
                c.vendi("2x")
        elif dentro and not investito:
            v = c.cash
            for k in ("1x", "2x"):
                if pesi[k] > 0:
                    c.compra(k, v * pesi[k] if k == "1x" or pesi["1x"] == 0 else min(v * pesi[k], c.cash))
        elif not dentro and investito:
            for k in ("1x", "2x"):
                c.vendi(k)
        elif dentro and investito and strategia == "ma15" and MESE[i] == 12:
            tot = c.valore_titoli()
            for k in ("1x", "2x"):
                diff = c.q[k] * c.px[k] - tot * 0.5
                if diff > 0:
                    c.vendi(k, int(diff // c.px[k]))
            for k in ("1x", "2x"):
                diff = tot * 0.5 - c.q[k] * c.px[k]
                if diff > 0:
                    c.compra(k, min(diff, c.cash))
        valori.append(c.valore())
        espo.append((c.q["1x"] * c.px["1x"] + 2 * c.q["2x"] * c.px["2x"]) / max(c.valore(), 1e-9))
    # liquidazione finale
    for k in ("1x", "2x"):
        c.vendi(k)
    valori.append(c.valore())
    v = pd.Series(valori, index=date)
    anni = (date[-1] - date[0]).days / 365.25
    riep = dict(finale=float(v.iloc[-1]), cagr=float((v.iloc[-1] / CAPITALE) ** (1 / anni) - 1),
                mdd=float((v / v.cummax() - 1).min()), commissioni=c.tot_comm, spread=c.tot_spread,
                bollo=c.tot_bollo, tasse=c.tot_tasse, minus_non_usate=c.minus, ordini=c.n_ordini, anni=anni,
                esposizione_media=float(np.mean(espo)) if espo else 0.0)
    return v, riep


def finestre(m, mk, strategia, liq, anni=10, passo=3):
    n = anni * 12; righe = []
    for i in range(0, len(m) - n, passo):
        w = m.iloc[i:i + n + 1]
        _, r = simula(w, mk, strategia, liq)
        righe.append(dict(inizio=w.index[0], finale=r["finale"], cagr=r["cagr"], mdd=r["mdd"]))
    return pd.DataFrame(righe)


def main():
    res = {}
    for mk, (p, r, cash_d) in F.mercati().items():
        m = mercato_mensile(mk, p, r, cash_d)
        m = m.loc[m["segnale"].first_valid_index():].loc[DAL:]
        # inizio a fine dicembre 1989 (primo mese con segnale valido dal 1990)
        res[mk] = {"etf": {k: {"nome": v[0], "isin": v[1], "ter": v[2], "prezzo": v[3]} for k, v in ETF[mk].items()},
                   "dal": str(m.index[0].date())}
        print(f"\n=== {mk}: dal {m.index[0].date()} al {m.index[-1].date()}, EUR, capitale {CAPITALE:.0f} ===")
        for liq in (0.0, 0.01):
            for s in ("bh", "ma15", "ma2"):
                livelli = {"lordo": simula(m, mk, s, liq, attriti=False, tasse=False)[1],
                           "costi_frazionario": simula(m, mk, s, liq, attriti=True, tasse=False, intere=False)[1],
                           "costi": simula(m, mk, s, liq, attriti=True, tasse=False)[1],
                           "netto": simula(m, mk, s, liq, attriti=True, tasse=True)[1],
                           "netto_minus_recuperate": simula(m, mk, s, liq, attriti=True, tasse=True, compensa=True)[1]}
                fw = finestre(m, mk, s, liq)
                livelli["finestre_10a"] = dict(n=len(fw), cagr_mediana=float(fw.cagr.median()), cagr_min=float(fw.cagr.min()),
                                               cagr_max=float(fw.cagr.max()), finale_mediano=float(fw.finale.median()),
                                               finale_min=float(fw.finale.min()), mdd_mediana=float(fw.mdd.median()))
                fw.to_csv(OUT / f"fineco_finestre_{mk.replace(' ', '_').replace('&', '')}_{s}_liq{int(liq * 100)}.csv", index=False)
                res[mk][f"{s}_liq{int(liq * 100)}"] = livelli
                L, C, N = livelli["lordo"], livelli["costi"], livelli["netto"]
                print(f"  liq {liq:.0%} {s:5} lordo {L['cagr']:6.2%} -> costi frazion. {livelli['costi_frazionario']['cagr']:6.2%} -> costi {C['cagr']:6.2%} -> netto {N['cagr']:6.2%} (minus recuperate {livelli['netto_minus_recuperate']['cagr']:6.2%}) "
                      f"| finale netto {N['finale']:>10,.0f}  mdd {N['mdd']:6.1%}  ordini {N['ordini']:3d}  comm {N['commissioni']:6.0f} "
                      f"spread {N['spread']:5.0f} bollo {N['bollo']:5.0f} tasse {N['tasse']:7.0f} minus persa {N['minus_non_usate']:6.0f} "
                      f"| 10a: mediana {fw.cagr.median():6.2%} min {fw.cagr.min():6.2%} finale med {fw.finale.median():7.0f} min {fw.finale.min():6.0f}")
    # confronto 10 anni: strategia vs comprare e tenere, stessa finestra
    for mk in res:
        for liq in (0, 1):
            b = pd.read_csv(OUT / f"fineco_finestre_{mk.replace(' ', '_').replace('&', '')}_bh_liq{liq}.csv")
            for s in ("ma15", "ma2"):
                f = pd.read_csv(OUT / f"fineco_finestre_{mk.replace(' ', '_').replace('&', '')}_{s}_liq{liq}.csv")
                d = f.cagr - b.cagr
                res[mk][f"{s}_liq{liq}"]["finestre_10a"].update(batte_bh=float((d > 0).mean()), diff_mediana=float(d.median()),
                                                               mdd_migliore=float((f.mdd > b.mdd).mean()))
                print(f"  {mk:10} liq {liq}% {s:5} 10a batte B&H {(d > 0).mean():4.0%}  diff mediana {d.median():+.2%}  "
                      f"mdd migliore {(f.mdd > b.mdd).mean():4.0%}")
    json.dump(res, open(OUT / "fineco_5000.json", "w"), indent=1, default=str)


# ------------------------------------------------------------------ certificati Fineco a leva fissa 7x
CERT = {"S&P 500": ("Fineco Leva Fissa S&P 500 Long 7x", "IT0005729048", 4.87, 0.002),
        "Nasdaq 100": ("Fineco Leva Fissa Nasdaq 100 Long 7x", "-", 4.87, 0.002)}


def cert_mensile(mk, p, m, L=7, fc=0.13):
    """Rendimento mensile in EUR di un certificato 7x long sull'indice di prezzo (non quanto, quindi esposto al cambio)."""
    rp = p.pct_change().fillna(0.0)
    gg = np.r_[1, np.diff(rp.index.values).astype("timedelta64[D]").astype(int)]
    f = (1 - fc * gg / 365) * (1 + L * rp.to_numpy())
    f = np.maximum(f, 0.0)
    cm = pd.Series(f, index=rp.index).resample("ME").prod() - 1
    conv = m["fx"].shift(1) / m["fx"]
    return ((1 + cm.reindex(m.index)) * conv - 1)


def simula_cert(m, mk, liq=0.0, espo=2.0, L=7, soglia=0.15, tasse=True, compensa=True, attriti=True):
    """Media 10 mesi con esposizione 'espo' ottenuta con certificato 7x (espo/L del capitale), resto liquido.
    Ribilanciamento quando l'esposizione esce di +-soglia dal target; rinnovo annuale a ottobre (scadenza)."""
    nome, isin, px0, mspread = CERT[mk]
    c = Conto({"1x": 1.0, "2x": px0}, {"1x": 0.0, "2x": mspread if attriti else 0.0}, liq, attriti, tasse, True, compensa)
    c.comm = False
    peso = espo / L
    E2, SEG, MESE = m["ec"].to_numpy(), m["segnale"].to_numpy(), m.index.month.to_numpy()
    valori = []; ordini_reb = 0
    for i in range(len(m)):
        if i > 0:
            c.mese(0.0, E2[i])
        if MESE[i] == 12:
            c.bollo()
        if i == len(m) - 1:
            break
        dentro = SEG[i]
        if dentro:
            tot = c.valore()
            if c.q["2x"] == 0:
                c.compra("2x", tot * peso)
            else:
                att = c.q["2x"] * c.px["2x"] / tot
                if MESE[i] == 10:                                   # rinnovo del certificato in scadenza
                    c.vendi("2x"); c.compra("2x", c.valore() * peso)
                elif abs(att / peso - 1) > soglia:
                    diff = tot * peso - c.q["2x"] * c.px["2x"]; ordini_reb += 1
                    if diff > 0:
                        c.compra("2x", min(diff, c.cash))
                    else:
                        c.vendi("2x", int(-diff // c.px["2x"]))
        elif c.q["2x"] > 0:
            c.vendi("2x")
        valori.append(c.valore())
    c.vendi("2x")
    valori.append(c.valore())
    v = pd.Series(valori, index=m.index)
    anni = (m.index[-1] - m.index[0]).days / 365.25
    return v, dict(finale=float(v.iloc[-1]), cagr=float((v.iloc[-1] / CAPITALE) ** (1 / anni) - 1), mdd=float((v / v.cummax() - 1).min()),
                   spread=c.tot_spread, bollo=c.tot_bollo, tasse=c.tot_tasse, minus_residue=c.zaino, ordini=c.n_ordini, ribilanciamenti=ordini_reb)


def studio_certificati(liq=0.0):
    out = {}
    for mk, (p, r, cash_d) in F.mercati().items():
        if mk not in CERT:
            continue
        m = mercato_mensile(mk, p, r, cash_d)
        m["ec"] = cert_mensile(mk, p, m)
        m = m.loc[m["segnale"].first_valid_index():].loc[DAL:]
        print(f"\n=== {mk} (EUR, 5.000, liquidita' {liq:.0%}) ===")
        b = finestre(m, mk, "bh", liq); e = finestre(m, mk, "ma2", liq)
        righe = []
        n = 120
        for i in range(0, len(m) - n, 3):
            w = m.iloc[i:i + n + 1]
            _, rr = simula_cert(w, mk, liq)
            righe.append(dict(inizio=w.index[0], cagr=rr["cagr"], mdd=rr["mdd"], finale=rr["finale"]))
        fc_ = pd.DataFrame(righe)
        for nome, fw, tot in [("indice 1x tenuto", b, simula(m, mk, "bh", liq)[1]), ("media 2x con ETF", e, simula(m, mk, "ma2", liq)[1]),
                              ("media 2x con cert. 7x", fc_, simula_cert(m, mk, liq)[1])]:
            lordo = (simula_cert(m, mk, liq, tasse=False, attriti=False)[1] if "cert" in nome else
                     simula(m, mk, "bh" if "indice" in nome else "ma2", liq, attriti=False, tasse=False)[1])
            pre = (simula_cert(m, mk, liq, tasse=False)[1] if "cert" in nome else
                   simula(m, mk, "bh" if "indice" in nome else "ma2", liq, tasse=False)[1])
            d = fw.cagr - b.cagr
            out.setdefault(mk, {})[nome] = dict(lordo=lordo["cagr"], costi=pre["cagr"], netto=tot["cagr"], mdd=tot["mdd"], finale=tot["finale"],
                                                f_med=float(fw.cagr.median()), f_min=float(fw.cagr.min()), f_batte=float((d > 0).mean()),
                                                f_mdd=float(fw.mdd.median()), f_fin_med=float(fw.finale.median()))
            print(f"  {nome:22} lordo {lordo['cagr']:6.2%} costi {pre['cagr']:6.2%} netto {tot['cagr']:6.2%} (tasse -{(pre['cagr'] - tot['cagr']) * 100:.2f}) "
                  f"mdd {tot['mdd']:6.1%} finale {tot['finale']:9,.0f} | 10a med {fw.cagr.median():6.2%} min {fw.cagr.min():6.2%} mdd med {fw.mdd.median():6.1%} "
                  f"batte B&H {(d > 0).mean():4.0%} fin med {fw.finale.median():6.0f}")
        rc = simula_cert(m, mk, liq)[1]
        print(f"  certificato: ordini {rc['ordini']}, ribilanciamenti {rc['ribilanciamenti']}, spread {rc['spread']:.0f}, tasse {rc['tasse']:.0f}, minus residue {rc['minus_residue']:.0f}")
    json.dump(out, open(OUT / f"fineco_certificati_liq{int(liq * 100)}.json", "w"), indent=1, default=str)


def segnale_fascia(m, fu, fe):
    """Esce solo se il prezzo scende sotto la media di oltre fu, rientra solo se sale sopra di oltre fe."""
    sma = m["p"].rolling(10).mean()
    seg = np.full(len(m), np.nan); stato = np.nan
    for i, (px, s) in enumerate(zip(m["p"].to_numpy(), sma.to_numpy())):
        if np.isnan(s):
            continue
        if np.isnan(stato):
            stato = 1.0 if px > s else 0.0
        elif stato == 1.0 and px < s * (1 - fu):
            stato = 0.0
        elif stato == 0.0 and px > s * (1 + fe):
            stato = 1.0
        seg[i] = stato
    return seg


def studio_fascia(liq=0.0):
    """Capitolo 4, approfondimento: fascia di tolleranza attorno alla media per ridurre uscite e tasse (ETF 2x)."""
    varianti = [("indice", None), ("0%", (0, 0)), ("1%", (0.01, 0.01)), ("2%", (0.02, 0.02)), ("3%", (0.03, 0.03)),
                ("5%", (0.05, 0.05)), ("uscita 3%", (0.03, 0.0)), ("uscita 5%", (0.05, 0.0))]
    out = {}
    for mk, (p, r, cash_d) in F.mercati().items():
        m0 = mercato_mensile(mk, p, r, cash_d)
        print(f"\n=== {mk} (EUR, 5.000, ETF 2x, liquidita' {liq:.0%}) ===")
        fb = None; out[mk] = {}
        for nome, fx in varianti:
            m = m0.copy()
            if fx:
                m["segnale"] = segnale_fascia(m, *fx)
            m = m.loc[m["segnale"].first_valid_index():].loc[DAL:]
            s = "bh" if fx is None else "ma2"
            C = simula(m, mk, s, liq, attriti=True, tasse=False)[1]
            N = simula(m, mk, s, liq)[1]
            fw = finestre(m, mk, s, liq)
            if fb is None:
                fb = fw
            d = fw.cagr - fb.cagr
            uscite = int(np.nansum(np.diff(m["segnale"].to_numpy()) < 0)) if fx else 0
            anni = N["anni"]
            out[mk][nome] = dict(costi=C, netto=N, uscite_anno=uscite / anni, f_med=float(fw.cagr.median()), f_min=float(fw.cagr.min()),
                                 f_mdd=float(fw.mdd.median()), f_batte=float((d > 0).mean()), f_diff=float(d.median()),
                                 f_mdd_migl=float((fw.mdd > fb.mdd).mean()), f_fin_med=float(fw.finale.median()), f_fin_min=float(fw.finale.min()))
            print(f"  {nome:10} uscite/anno {uscite / anni:4.2f} | costi {C['cagr']:6.2%} netto {N['cagr']:6.2%} (tasse -{(C['cagr'] - N['cagr']) * 100:.2f}) "
                  f"minus persa {N['minus_non_usate']:7.0f} mdd {N['mdd']:6.1%} | 10a med {fw.cagr.median():6.2%} min {fw.cagr.min():6.2%} "
                  f"mdd med {fw.mdd.median():6.1%} batte B&H {(d > 0).mean():4.0%} diff med {d.median():+.2%} mdd migl {(fw.mdd > fb.mdd).mean():4.0%} "
                  f"| finale med {fw.finale.median():6.0f} min {fw.finale.min():5.0f}")
    json.dump(out, open(OUT / f"fineco_fascia_liq{int(liq * 100)}.json", "w"), indent=1, default=str)


def studio_ibridi(liq=0.0):
    """Capitolo 4, approfondimento: tenere sempre una quota 1x per ridurre le tasse."""
    strat = ["bh", "ma2", "sw21", "core50", "core33", "core25"]
    out = {}
    for mk, (p, r, cash_d) in F.mercati().items():
        m = mercato_mensile(mk, p, r, cash_d)
        m = m.loc[m["segnale"].first_valid_index():].loc[DAL:]
        print(f"\n=== {mk} (EUR, 5.000, liquidita' {liq:.0%}) ===")
        fb = None; out[mk] = {}
        for s in strat:
            L = simula(m, mk, s, liq, attriti=False, tasse=False)[1]
            C = simula(m, mk, s, liq, attriti=True, tasse=False)[1]
            N = simula(m, mk, s, liq)[1]
            fw = finestre(m, mk, s, liq)
            if s == "bh":
                fb = fw
            d = fw.cagr - fb.cagr
            out[mk][s] = dict(lordo=L, costi=C, netto=N, f_med=float(fw.cagr.median()), f_min=float(fw.cagr.min()),
                              f_mdd=float(fw.mdd.median()), f_batte=float((d > 0).mean()), f_diff=float(d.median()),
                              f_mdd_migl=float((fw.mdd > fb.mdd).mean()), f_fin_med=float(fw.finale.median()), f_fin_min=float(fw.finale.min()))
            print(f"  {s:7} espo {N['esposizione_media']:.2f} | lordo {L['cagr']:6.2%} costi {C['cagr']:6.2%} netto {N['cagr']:6.2%} "
                  f"(tasse -{(C['cagr'] - N['cagr']) * 100:.2f}) mdd {N['mdd']:6.1%} ordini {N['ordini']:3d} | 10a med {fw.cagr.median():6.2%} "
                  f"min {fw.cagr.min():6.2%} mdd med {fw.mdd.median():6.1%} batte B&H {(d > 0).mean():4.0%} diff med {d.median():+.2%} "
                  f"mdd migl {(fw.mdd > fb.mdd).mean():4.0%} | finale med {fw.finale.median():6.0f} min {fw.finale.min():5.0f}")
    json.dump(out, open(OUT / f"fineco_ibridi_liq{int(liq * 100)}.json", "w"), indent=1, default=str)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "certificati":
        studio_certificati(float(sys.argv[2]) if len(sys.argv) > 2 else 0.0)
    elif len(sys.argv) > 1 and sys.argv[1] == "fascia":
        studio_fascia(float(sys.argv[2]) if len(sys.argv) > 2 else 0.0)
    elif len(sys.argv) > 1 and sys.argv[1] == "ibridi":
        studio_ibridi(float(sys.argv[2]) if len(sys.argv) > 2 else 0.0)
    else:
        main()
