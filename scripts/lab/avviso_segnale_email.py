"""
SmartMoneyLab - Lab: avviso email quando cambia il segnale ufficiale della media mobile a 10 mesi.

Legge public/tools/segnale-media-mobile.json (scritto da segnale_media_mobile.py) e, se per almeno un indice
il segnale ufficiale di fine mese e' cambiato rispetto al giorno prima (campo "nuovo_cambio"), crea e invia una
campagna MailerLite agli iscritti.

Variabili d'ambiente:
  MAILERLITE_API_KEY   chiave API (secret del repository). Se manca, lo script non fa nulla.
  PROVA=1              invia comunque un'email con lo stato attuale, solo al gruppo "Test".
  GRUPPI               nomi dei gruppi destinatari separati da virgola. Se vuoto: tutti i gruppi tranne "Test".
"""
from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
DATI = REPO / "public" / "tools" / "segnale-media-mobile.json"
API = "https://connect.mailerlite.com/api"
MITTENTE = ("SmartMoneyLab", "newsletter@smartmoneylab.it")
PAGINA = "https://smartmoneylab.it/lab/segnale-media-mobile/"
MESI = ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio", "agosto", "settembre", "ottobre",
        "novembre", "dicembre"]


def api(metodo, percorso, corpo=None):
    req = urllib.request.Request(API + percorso, method=metodo,
                                 data=json.dumps(corpo).encode() if corpo is not None else None,
                                 headers={"Authorization": f"Bearer {os.environ['MAILERLITE_API_KEY']}",
                                          "Content-Type": "application/json", "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            testo = r.read().decode()
            return json.loads(testo) if testo else {}
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"MailerLite {metodo} {percorso}: {e.code} {e.read().decode()[:500]}") from None


def data_it(s):
    a, m, g = s.split("-")
    return f"{int(g)} {MESI[int(m) - 1]} {a}"


def num(x, d=2):
    return f"{x:,.{d}f}".replace(",", "@").replace(".", ",").replace("@", ".")


def stato(s):
    return "INVESTITO" if s == 1 else "IN LIQUIDITÀ"


def componi(indici, cambiati, prova):
    if cambiati:
        parti = [f"{x['nome']} {'rientra nel mercato' if x['ufficiale']['segnale'] == 1 else 'esce dal mercato'}" for x in cambiati]
        oggetto = "Media mobile 10 mesi: " + "; ".join(parti)
    else:
        oggetto = "Media mobile 10 mesi: stato dei segnali"
    if prova:
        oggetto = "[PROVA] " + oggetto
    righe = ""
    for x in indici:
        u = x["ufficiale"]
        nuovo = x in cambiati
        colore = "#047857" if u["segnale"] == 1 else "#dc2626"
        badge = ' <span style="color:#d97706">(nuovo segnale)</span>' if nuovo else ''
        righe += (f"<tr><td style='padding:8px 12px;border-bottom:1px solid #e2e8f0'><strong>{x['nome']}</strong>"
                  f"{badge}</td>"
                  f"<td style='padding:8px 12px;border-bottom:1px solid #e2e8f0;color:{colore}'><strong>{stato(u['segnale'])}</strong></td>"
                  f"<td style='padding:8px 12px;border-bottom:1px solid #e2e8f0'>{num(u['prezzo'])} contro media {num(u['media'])} "
                  f"({'+' if u['distanza'] > 0 else ''}{num(u['distanza'])}%)</td></tr>")
    data_uff = data_it(indici[0]["ufficiale"]["data"])
    html = f"""<!DOCTYPE html><html lang="it"><body style="margin:0;background:#f8fafc;font-family:Arial,Helvetica,sans-serif;color:#0f172a">
<div style="max-width:620px;margin:0 auto;background:#ffffff;padding:24px">
<p style="color:#1e3a8a;font-weight:bold;font-size:13px;text-transform:uppercase;letter-spacing:1px;margin:0">SmartMoneyLab · Lab</p>
<h1 style="font-size:22px;margin:8px 0 16px">Segnale della media mobile a 10 mesi</h1>
<p>Questi sono i segnali ufficiali calcolati alla chiusura del {data_uff}. Valgono per tutto il mese successivo.</p>
<table style="border-collapse:collapse;width:100%;font-size:14px;margin:16px 0">{righe}</table>
<p><a href="{PAGINA}" style="background:#1e3a8a;color:#ffffff;padding:10px 16px;border-radius:8px;text-decoration:none;display:inline-block">Vedi grafici e storico nel Lab</a></p>
<p style="font-size:12px;color:#64748b;margin-top:24px">La regola: se l'indice di prezzo in dollari chiude il mese sopra la media
delle ultime 10 chiusure di fine mese, la regola è investita per il mese successivo; altrimenti è in liquidità.
Non è una raccomandazione di investimento: è l'applicazione di una regola pubblica, studiata nella nostra collana
"Media mobile e golden cross".</p>
<p style="font-size:12px;color:#64748b">Ricevi questa email perché sei iscritto alla newsletter di SmartMoneyLab.
<a href="{{$unsubscribe}}" style="color:#64748b">Annulla l'iscrizione</a>.</p>
</div></body></html>"""
    return oggetto, html


def gruppi_destinatari(prova):
    tutti = api("GET", "/groups?limit=100").get("data", [])
    if prova:
        scelti = [g for g in tutti if g["name"].strip().lower() == "test"]
        if not scelti:
            raise RuntimeError("Per la prova serve un gruppo MailerLite chiamato 'Test' con il tuo indirizzo.")
        return scelti
    nomi = [n.strip().lower() for n in os.environ.get("GRUPPI", "").split(",") if n.strip()]
    scelti = [g for g in tutti if (g["name"].strip().lower() in nomi if nomi else g["name"].strip().lower() != "test")]
    if not scelti:
        raise RuntimeError(f"Nessun gruppo destinatario trovato tra: {[g['name'] for g in tutti]}")
    return scelti


def main():
    if not os.environ.get("MAILERLITE_API_KEY"):
        print("MAILERLITE_API_KEY assente: nessun avviso.")
        return
    prova = os.environ.get("PROVA") == "1"
    d = json.loads(DATI.read_text(encoding="utf-8"))
    indici = d["indici"]
    cambiati = [x for x in indici if x.get("nuovo_cambio")]
    if not cambiati and not prova:
        print("Nessun cambio di segnale ufficiale: nessun avviso.")
        return
    oggetto, html = componi(indici, cambiati, prova)
    gruppi = gruppi_destinatari(prova)
    print("Destinatari:", [f"{g['name']} ({g.get('active_count', '?')} attivi)" for g in gruppi])
    camp = api("POST", "/campaigns", {
        "name": oggetto[:250], "type": "regular", "groups": [g["id"] for g in gruppi],
        "emails": [{"subject": oggetto[:255], "from_name": MITTENTE[0], "from": MITTENTE[1], "content": html}],
    })
    cid = camp["data"]["id"]
    api("POST", f"/campaigns/{cid}/schedule", {"delivery": "instant"})
    print(f"Campagna {cid} inviata: {oggetto}")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("ERRORE:", e)
        sys.exit(1)
