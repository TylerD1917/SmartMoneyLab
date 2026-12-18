"""
SmartMoneyLab - avviso email agli iscritti MailerLite quando esce un nuovo articolo.

Confronta gli articoli pubblicati (src/content/posts, draft != true e pubDate non nel futuro) con l'elenco di quelli
gia' notificati (scripts/lab/state/articoli_notificati.json). Per i nuovi:
  1. aspetta che la pagina sia online su smartmoneylab.it (il deploy di Cloudflare richiede qualche minuto);
  2. invia una sola campagna con tutti i nuovi articoli;
  3. aggiorna l'elenco dei notificati.
Al primo avvio (elenco assente) registra tutti gli articoli esistenti senza inviare nulla.

Variabili d'ambiente: MAILERLITE_API_KEY, PROVA=1 (invia l'ultimo articolo al solo gruppo "Test", senza aggiornare
l'elenco), GRUPPI (come in avviso_segnale_email.py).
"""
from __future__ import annotations

import json
import os
import re
import sys
import time
import urllib.request
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parent))
import avviso_segnale_email as A  # noqa: E402  (api, gruppi_destinatari, MITTENTE)

REPO = Path(__file__).resolve().parents[2]
POSTS = REPO / "src" / "content" / "posts"
STATO = REPO / "scripts" / "lab" / "state" / "articoli_notificati.json"
SITO = "https://smartmoneylab.it"


def campo(fm, nome):
    m = re.search(rf'^{nome}:\s*(.+?)\s*$', fm, re.M)
    if not m:
        return None
    v = m.group(1)
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        v = v[1:-1]
    return v


def articoli_pubblicati():
    oggi = datetime.now(ZoneInfo("Europe/Rome")).date()
    out = []
    for f in sorted(POSTS.glob("*.md*")):
        t = f.read_text(encoding="utf-8")
        m = re.match(r"^---\s*\n(.*?)\n---", t, re.S)
        if not m:
            continue
        fm = m.group(1)
        if (campo(fm, "draft") or "false").lower() == "true":
            continue
        data = campo(fm, "pubDate")
        try:
            d = datetime.fromisoformat(data[:10]).date()
        except Exception:
            continue
        if d > oggi:
            continue
        out.append(dict(slug=f.stem, titolo=campo(fm, "title") or f.stem, descrizione=campo(fm, "description") or "",
                        data=str(d), serie=campo(fm, "series"), ordine=int(campo(fm, "seriesOrder") or 0)))
    return out


def online(url, attesa_max=900):
    fine = time.time() + attesa_max
    while time.time() < fine:
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "SmartMoneyLab-bot"}), timeout=20) as r:
                if r.status == 200:
                    return True
        except Exception:
            pass
        time.sleep(30)
    return False


def componi(nuovi, prova):
    if len(nuovi) == 1:
        oggetto = "Nuovo articolo: " + nuovi[0]["titolo"]
    else:
        oggetto = f"{len(nuovi)} nuovi articoli su SmartMoneyLab"
    if prova:
        oggetto = "[PROVA] " + oggetto
    blocchi = ""
    for a in nuovi:
        url = f"{SITO}/posts/{a['slug']}/"
        blocchi += f"""<div style="border:1px solid #e2e8f0;border-radius:12px;padding:16px;margin:12px 0">
<h2 style="font-size:18px;margin:0 0 8px"><a href="{url}" style="color:#1e3a8a;text-decoration:none">{a['titolo']}</a></h2>
<p style="margin:0 0 12px;color:#334155;font-size:14px">{a['descrizione']}</p>
<a href="{url}" style="background:#1e3a8a;color:#ffffff;padding:8px 14px;border-radius:8px;text-decoration:none;font-size:14px;display:inline-block">Leggi l'articolo</a>
</div>"""
    html = f"""<!DOCTYPE html><html lang="it"><body style="margin:0;background:#f8fafc;font-family:Arial,Helvetica,sans-serif;color:#0f172a">
<div style="max-width:620px;margin:0 auto;background:#ffffff;padding:24px">
<p style="color:#1e3a8a;font-weight:bold;font-size:13px;text-transform:uppercase;letter-spacing:1px;margin:0">SmartMoneyLab</p>
<h1 style="font-size:22px;margin:8px 0 8px">{'È uscito un nuovo articolo' if len(nuovi) == 1 else 'Sono usciti nuovi articoli'}</h1>
{blocchi}
<p style="font-size:12px;color:#64748b;margin-top:24px">SmartMoneyLab: finanza personale con i dati. I contenuti hanno scopo
informativo e non costituiscono consulenza finanziaria.</p>
<p style="font-size:12px;color:#64748b">Ricevi questa email perché sei iscritto alla newsletter di SmartMoneyLab.
<a href="{{$unsubscribe}}" style="color:#64748b">Annulla l'iscrizione</a>.</p>
</div></body></html>"""
    return oggetto, html


def invia(nuovi, prova):
    oggetto, html = componi(nuovi, prova)
    gruppi = A.gruppi_destinatari(prova)
    print("Destinatari:", [f"{g['name']} ({g.get('active_count', '?')} attivi)" for g in gruppi])
    camp = A.api("POST", "/campaigns", {
        "name": oggetto[:250], "type": "regular", "groups": [g["id"] for g in gruppi],
        "emails": [{"subject": oggetto[:255], "from_name": A.MITTENTE[0], "from": A.MITTENTE[1], "content": html}],
    })
    A.api("POST", f"/campaigns/{camp['data']['id']}/schedule", {"delivery": "instant"})
    print(f"Campagna {camp['data']['id']} inviata: {oggetto}")


def main():
    pubblicati = articoli_pubblicati()
    prova = os.environ.get("PROVA") == "1"
    if not STATO.exists():
        STATO.parent.mkdir(parents=True, exist_ok=True)
        STATO.write_text(json.dumps(sorted(a["slug"] for a in pubblicati), indent=1), encoding="utf-8")
        print(f"Primo avvio: registrati {len(pubblicati)} articoli esistenti, nessun invio.")
        if not prova:
            return
    if not os.environ.get("MAILERLITE_API_KEY"):
        print("MAILERLITE_API_KEY assente: nessun avviso.")
        return
    if prova:
        ultimo = sorted(pubblicati, key=lambda a: (a["data"], a["ordine"]))[-1]
        invia([ultimo], True)
        return
    gia = set(json.loads(STATO.read_text(encoding="utf-8")))
    nuovi = sorted([a for a in pubblicati if a["slug"] not in gia], key=lambda a: (a["data"], a["serie"] or "", a["ordine"]))
    if not nuovi:
        print("Nessun nuovo articolo.")
        return
    print("Nuovi articoli:", [a["slug"] for a in nuovi])
    pronti = [a for a in nuovi if online(f"{SITO}/posts/{a['slug']}/")]
    if not pronti:
        print("Le pagine non sono ancora online: riprovo al prossimo avvio.")
        return
    invia(pronti, False)
    STATO.write_text(json.dumps(sorted(gia | {a["slug"] for a in pronti}), indent=1), encoding="utf-8")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("ERRORE:", e)
        sys.exit(1)
