---
category: "strategie"
title: "Trend following, capitolo 5: il nostro modello contro i fondi reali, e cosa ci portiamo a casa"
description: "Il nostro modello di trend following confrontato con otto fondi ed ETF reali, il peso delle commissioni, quanto trend following mettere in portafoglio e le conclusioni della collana. Capitolo 5."
pubDate: 2026-12-12
tags: ["trend-following", "managed-futures", "etf", "fondi", "diversificazione", "dbmf", "portafoglio"]
author: "SmartMoneyLab"
series: "trend-following"
seriesOrder: 5
draft: false
faq:
  - q: "I fondi di trend following rendono come i backtest?"
    a: "Nel nostro confronto, dal 2010 i fondi di trend following più noti hanno reso tra l'1% e il 4,5% l'anno, in linea con il nostro modello al netto di un 1% di commissioni. Il risultato è coerente con la ricerca: la strategia funziona, ma il decennio 2010 è stato debole per tutti, e la differenza tra un fondo e l'altro è ampia."
  - q: "Quanto trend following mettere in portafoglio?"
    a: "Nei nostri dati una quota del 20% accanto all'MSCI World ha ridotto il ribasso massimo dal 54% al 44% dal 1977 e dal 25% al 17% dal 2010. Dal 1977 ha anche aumentato il rendimento; dal 2010 lo ha ridotto di circa 1,3 punti l'anno. È una protezione che, negli anni di mercato rialzista, ha un costo."
  - q: "Esistono ETF di trend following comprabili in Italia?"
    a: "Dal 2025 sono disponibili ETF UCITS di managed futures, come l'iMGP DBi Managed Futures UCITS ETF (TER 0,75%) quotato tra l'altro a Parigi, Londra e Xetra, e da fine 2026 il Man Active Trend Enhanced UCITS ETF, che combina azionario mondiale e trend following. Hanno ancora una storia breve: vanno valutati con attenzione."
---

## In breve

Siamo all'ultimo capitolo della collana. Nel [capitolo 1](/posts/trend-following-capitolo-1-funziona-in-teoria/) abbiamo visto che la ricerca accademica documenta il trend following su oltre un secolo di dati. Nel [capitolo 2](/posts/trend-following-capitolo-2-analisi-quantitativa/) abbiamo costruito il nostro modello e lo abbiamo testato dal 1977. Nel [capitolo 3](/posts/trend-following-capitolo-3-future-capitale-minimo/) abbiamo scoperto che replicarlo con i future richiede centinaia di migliaia di dollari, e nel [capitolo 4](/posts/trend-following-capitolo-4-certificati-fineco/) che stile "homemade", con i certificati a leva, costa quasi tutto il rendimento, non funziona.

Resta la strada più semplice: **comprare un fondo o un ETF che fa trend following per mestiere**. In questo capitolo confrontiamo il nostro modello con otto fondi ed ETF reali, vediamo quanto trend following ha senso mettere in un portafoglio e tiriamo le conclusioni.

**Valuta.** Come i capitoli 2 e 3, questo capitolo è **in dollari**: i fondi con una storia abbastanza lunga sono americani e quotati in dollari. I rendimenti dei fondi sono al netto delle loro commissioni; il nostro modello è mostrato sia lordo sia al netto di un 1% annuo, per un confronto alla pari.

Cinque risultati:

1. **Il nostro modello rende come l'industria.** Dal 2014 la media di cinque fondi storici ha reso il 3,7% l'anno; il nostro modello, al netto di un 1% di commissioni, il 3,5%. La correlazione tra i due è 0,56: catturano lo stesso fenomeno.
2. **La scelta del fondo conta moltissimo.** Sullo stesso periodo un fondo ha reso il 4,3% l'anno, un altro l'1,0%. Nel 2022 il migliore ha guadagnato il 36%, il peggiore ha perso il 6,5%.
3. **Il decennio 2010 è stato debole per tutti**, non solo per il nostro modello. Dal 2010 nessun fondo si è avvicinato al rendimento dell'MSCI World.
4. **In un portafoglio, il trend following riduce le perdite.** Con il 20% di trend following accanto all'MSCI World il ribasso massimo scende dal 54% al 44% dal 1977, e dal 25% al 17% dal 2010.
5. **Le commissioni pesano.** Ogni punto di commissione annua toglie circa 0,09 allo Sharpe del nostro modello. Su una strategia che rende il 4-5% netto, un fondo costoso si prende una parte rilevante del risultato.

## I fondi e gli ETF che abbiamo confrontato

Abbiamo scelto i principali fondi ed ETF americani di *managed futures*, il nome con cui l'industria chiama il trend following realizzato con i future. Tutti hanno almeno qualche anno di storia:

| Fondo | Gestore | Dal | Tipo |
|---|---|---|---|
| AQMIX | AQR | 2010 | Fondo comune |
| ASFYX | AlphaSimplex | 2010 | Fondo comune |
| WTMF | WisdomTree | 2011 | ETF |
| FMF | First Trust | 2013 | ETF |
| PQTIX | PIMCO | 2014 | Fondo comune |
| DBMF | iMGP / Dynamic Beta | 2019 | ETF |
| KMLM | KFA / Mount Lucas | 2021 | ETF |
| CTA | Simplify | 2022 | ETF |

Sono strategie diverse tra loro: alcune (AQR, PIMCO, AlphaSimplex) gestiscono attivamente un modello proprio, DBMF cerca di replicare il risultato medio dei grandi hedge fund del settore, KMLM segue un indice pubblico di trend following. Il confronto con il nostro modello è quindi un confronto con l'industria nel suo insieme, non con una singola ricetta.

## Il confronto

<figure>
  <img src="/charts/trend-following-capitolo-5-fondi-e-conclusioni/01_crescita_fondi.png" alt="Grafico a linee del rendimento cumulato da novembre 2010 a giugno 2026 di AQMIX, ASFYX, del nostro modello semplificato lordo e al netto dell'1% e dell'MSCI World. L'MSCI World arriva a +424%, il nostro modello lordo a +95%, AQMIX a +88%, il nostro modello netto a +67%, ASFYX a +61%." />
  <figcaption>Dal 2010 i due fondi storici e il nostro modello hanno percorsi molto simili, e tutti molto sotto l'azionario.</figcaption>
</figure>

Per ogni fondo abbiamo misurato il nostro modello semplificato (segnale a 12 mesi, volatilità obiettivo 10%) sullo stesso periodo:

| Fondo (dal) | Fondo: rendimento annuo | Fondo: Sharpe | Fondo: ribasso massimo | Nostro modello, netto 1%: rendimento | Nostro modello, netto 1%: Sharpe | Correlazione con il nostro modello |
|---|---|---|---|---|---|---|
| AQMIX (2010) | 4,3% | 0,33 | -24,4% | 3,7% | 0,27 | 0,59 |
| ASFYX (2010) | 3,5% | 0,22 | -34,4% | 3,7% | 0,27 | 0,55 |
| WTMF (2011) | 1,0% | -0,05 | -30,0% | 3,3% | 0,23 | 0,30 |
| FMF (2013) | 2,0% | 0,06 | -16,5% | 3,7% | 0,23 | 0,44 |
| PQTIX (2014) | 4,4% | 0,30 | -24,2% | 3,5% | 0,20 | 0,39 |
| DBMF (2019) | 9,0% | 0,58 | -17,3% | 6,4% | 0,39 | 0,53 |
| KMLM (2021) | 4,4% | 0,14 | -25,9% | 6,3% | 0,33 | 0,27 |
| CTA (2022) | 7,9% | 0,28 | -19,0% | 6,6% | 0,26 | 0,22 |

*Rendimenti in dollari fino a giugno 2026. Fondi al netto delle loro commissioni; il nostro modello al netto di un 1% annuo ipotetico.*

<figure>
  <img src="/charts/trend-following-capitolo-5-fondi-e-conclusioni/02_sharpe_fondi.png" alt="Grafico a barre con l'indice di Sharpe di otto fondi di trend following, ciascuno dalla sua data di avvio, accanto a quello del nostro modello lordo e al netto di un 1% di commissioni sullo stesso periodo. Gli Sharpe dei fondi vanno da -0,05 (WTMF) a 0,58 (DBMF); il nostro modello netto sta tra 0,20 e 0,39." />
  <figcaption>Al netto delle commissioni, il nostro modello sta in mezzo al gruppo: meglio di alcuni fondi, peggio di altri.</figcaption>
</figure>

Tre cose emergono.

**Il nostro modello è in linea con l'industria.** Al netto di un 1% di commissioni, sta nella fascia centrale: meglio di WTMF, FMF e KMLM, vicino ad AQMIX, ASFYX e PQTIX, peggio di DBMF. Se prendiamo la media dei cinque fondi con la storia più lunga dal 2014, il confronto è quasi un pareggio: 3,7% l'anno con Sharpe 0,27 per i fondi, 3,5% con Sharpe 0,20 per il nostro modello netto.

**Le correlazioni sono medie, non alte.** Con i fondi principali il nostro modello ha una correlazione intorno a 0,55-0,6: si muovono nella stessa direzione, ma ogni gestore usa mercati, orizzonti e regole diverse. Due fondi di trend following non sono due copie della stessa cosa.

**La dispersione è ampia.** Sullo stesso periodo AQMIX ha reso il 4,3% l'anno, WTMF l'1,0%. Su strategie che rendono pochi punti l'anno, la scelta del gestore conta quanto la scelta della strategia.

## Il 2022 e gli anni difficili

<figure>
  <img src="/charts/trend-following-capitolo-5-fondi-e-conclusioni/03_anno_2022.png" alt="Grafico a barre orizzontali con il rendimento nel 2022 di sette fondi di trend following, del nostro modello e dell'MSCI World. ASFYX e AQMIX +36%, KMLM +24%, DBMF +22%, il nostro modello +16%, PQTIX +12%, FMF +5%, WTMF -6,5%, MSCI World -18%." />
  <figcaption>Nel 2022 quasi tutti i fondi di trend following hanno guadagnato mentre azioni e obbligazioni scendevano. Uno su sette ha perso.</figcaption>
</figure>

Il 2022 è l'anno che ha riportato il trend following all'attenzione: l'MSCI World perdeva il 18% e i titoli di Stato crollavano per il rialzo dei tassi. Quasi tutti i fondi hanno guadagnato, i migliori oltre il 35%, grazie alle posizioni short sulle obbligazioni e long sul dollaro e sulle materie prime. Lo stesso gruppo ha avuto anche anni pessimi. Nel 2016 quattro dei cinque fondi allora attivi hanno perso, nel 2018 tre su cinque; nel 2023, mentre l'MSCI World guadagnava il 24%, sei fondi su otto erano in negativo. Il trend following non è una protezione che funziona sempre, è una strategia con una sua vita, che tende a guadagnare quando i mercati si muovono a lungo nella stessa direzione e a perdere quando cambiano direzione spesso.

| Rendimento annuo | 2016 | 2018 | 2022 | 2023 |
|---|---|---|---|---|
| MSCI World | +7,5% | -8,7% | -18,1% | +23,8% |
| AQMIX | -8,4% | -8,9% | +35,5% | +2,1% |
| ASFYX | -5,5% | -12,6% | +35,7% | -10,3% |
| PQTIX | +3,3% | +2,4% | +11,6% | -4,2% |
| DBMF | | | +21,6% | -8,9% |
| Nostro modello semplificato (lordo) | -18,5% | -6,8% | +15,8% | +1,9% |

## Quanto trend following in portafoglio

Per un risparmiatore la domanda vera non è "il trend following batte l'azionario?", ma "aggiungerne un po' al mio portafoglio migliora le cose?". Abbiamo costruito portafogli con l'MSCI World e una quota crescente del nostro modello semplificato al netto dell'1%, ribilanciati ogni mese, su due periodi: dal 1977 e dal 2010.

<figure>
  <img src="/charts/trend-following-capitolo-5-fondi-e-conclusioni/04_portafoglio_con_trend.png" alt="Due grafici a linee con lo Sharpe e il ribasso massimo di un portafoglio MSCI World con lo 0, 10, 20, 30 e 50% di trend following, sui periodi 1977-2026 e 2010-2026. Lo Sharpe sale con la quota in entrambi i periodi, più nettamente dal 1977; il ribasso massimo si riduce da -54% a -25% dal 1977 e da -25% a -13% dal 2010." />
  <figcaption>Su entrambi i periodi una quota di trend following migliora il rapporto tra rendimento e rischio e riduce le perdite massime.</figcaption>
</figure>

| MSCI World + quota di trend following | 0% | 10% | 20% | 30% | 50% |
|---|---|---|---|---|---|
| *1977-2026* | | | | | |
| Rendimento annuo | 10,1% | 10,3% | 10,4% | 10,6% | 10,7% |
| Sharpe | 0,44 | 0,48 | 0,53 | 0,57 | 0,65 |
| Ribasso massimo | -54,0% | -49,1% | -43,7% | -37,9% | -24,8% |
| *2010-2026* | | | | | |
| Rendimento annuo | 11,3% | 10,7% | 10,0% | 9,3% | 7,9% |
| Sharpe | 0,71 | 0,73 | 0,75 | 0,76 | 0,74 |
| Ribasso massimo | -25,4% | -21,4% | -17,3% | -15,5% | -12,7% |

*Trend following: nostro modello semplificato al netto di un 1% annuo. Portafogli ribilanciati ogni mese.*

Sui cinquant'anni il trend following ha migliorato tutto insieme: rendimento, Sharpe e ribasso massimo. Su questo orizzonte temporale abbiamo un caso raro di "pasto gratis", il caso raro in cui la diversificazione non ha un costo, perché le due strategie rendevano in modo simile ed erano quasi scorrelate.

Dal 2010 il quadro è diverso. L'azionario ha reso oltre l'11% l'anno e il trend following il 3-4%: ogni 10% spostato sul trend following è costato circa 0,65 punti di rendimento annuo. In cambio, il ribasso massimo si è ridotto in modo netto, e lo Sharpe è comunque migliorato di poco. Con un fondo reale come AQMIX al posto del nostro modello, il risultato è simile: con il 20% di AQMIX, 10,2% l'anno, Sharpe 0,78 e ribasso massimo del 17%.

Il trend following in portafoglio funziona quindi come un'assicurazione: nei decenni di mercato rialzista si paga un premio in rendimento, nei periodi di crisi prolungata restituisce molto più di quanto è costato. Quanto valga quel premio dipende da quanto pesa, per ciascuno, la possibilità di vedere il proprio capitale dimezzato.

### Aggiungerlo invece di sostituire

Esiste un'altra possibilità - il cui nome tecnico è "portable alpha"  - che alcuni prodotti recenti offrono: tenere il 100% in azioni e **aggiungere** il trend following sopra, invece di togliere una parte delle azioni. Con i future si può, perché la strategia impegna solo una parte del capitale come margine. Nel nostro calcolo, MSCI World più il rendimento in eccesso del nostro modello (al netto dell'1%):

| | MSCI World | MSCI World + trend following sovrapposto |
|---|---|---|
| 1977-2026: rendimento annuo | 10,1% | 16,2% |
| 1977-2026: ribasso massimo | -54,0% | -45,4% |
| 2010-2026: rendimento annuo | 11,3% | 13,8% |
| 2010-2026: Sharpe | 0,71 | 0,74 |

Un portafoglio cos' costruito è un portafoglio con più rischio complessivo (volatilità del 20% contro il 15% dell'azionario dal 1977), che però ha avuto un ribasso massimo più contenuto, perché il trend following tende a guadagnare proprio nelle crisi lunghe. Il calcolo assume che il finanziamento costi il tasso dei T-bill; un prodotto reale aggiunge le sue commissioni e i suoi costi di finanziamento.

## Cosa si può comprare oggi dall'Italia

Fino a poco tempo fa un risparmiatore italiano non aveva accesso diretto a questi prodotti: i fondi del confronto sono americani e, per le regole europee, non sono acquistabili da un privato. Dal 2025 le cose sono cambiate, con l'arrivo dei primi ETF UCITS di managed futures:

- **iMGP DBi Managed Futures UCITS ETF**, la versione europea del DBMF americano: la commissione totale (TER) è dello 0,75% annuo; la classe in dollari (ISIN LU2951555585) è stata lanciata il 7 marzo 2025 ed è quotata tra l'altro a Londra e Xetra, mentre la classe in euro (ISIN LU2951555403) è quotata su Euronext Paris. Nel confronto con il DBMF americano tra marzo 2025 e dicembre 2026, la versione UCITS ha replicato bene l'originale: rendimento cumulato del 35,5% contro il 35,9%, con una correlazione settimanale di 0,80. Esiste anche una versione senza materie prime, quotata su Borsa Italiana.
- **Man Active Trend Enhanced UCITS ETF**: combina un'esposizione all'azionario dei paesi sviluppati, con riferimento all'indice MSCI World, con una strategia sistematica di trend following, cioè la logica del "sovrapporre invece di sostituire" vista sopra. L'obiettivo è un'esposizione di circa il 100% del patrimonio a ciascuna delle due componenti, con costi annui indicati da Deutsche Börse dello 0,95%. È stato lanciato a fine 2026 e ha quindi una storia brevissima.

Tre avvertenze. Questi prodotti hanno una storia di mesi, non di anni: le loro versioni americane danno un'idea del comportamento, ma non la garantiscono. Le classi in euro e in dollari possono comportarsi in modo diverso per l'effetto del cambio, e va verificato nei documenti se e come la classe in euro è coperta. Infine, per un risparmiatore italiano i guadagni sugli ETF sono redditi di capitale, tassati al 26% ma senza la possibilità di compensarli con le minusvalenze, a differenza dei future visti nel capitolo 3.

## Il bilancio della collana

| Capitolo | Domanda | Risposta in una riga |
|---|---|---|
| 1. Funziona in teoria? | Cosa dice la ricerca | Sì, su oltre un secolo e decine di mercati, ma dal 2010 ha reso molto meno. |
| 2. Il nostro modello | Funziona sui nostri dati? | Sì: 11,6% l'anno dal 1977, Sharpe 0,66, ribasso massimo del 22% contro il 54% dell'azionario. Ma dal 2013 rende poco. |
| 3. Con i future | Si può fare davvero? | Sì, con i micro future, da circa 250.000-500.000 dollari in su. |
| 4. Con i certificati | Si può fare con pochi soldi? | Tecnicamente sì, ma i costi si mangiano quasi tutto: 1,0% l'anno contro il 7,5% del riferimento. |
| 5. Con fondi ed ETF | Conviene delegarlo? | I fondi rendono come il nostro modello al netto delle commissioni. Dal 2025 esistono ETF UCITS, con storia ancora breve. |

## Cosa ci portiamo a casa

1. **Il trend following non è una leggenda da forum.** È uno dei fenomeni più documentati della finanza, e anche il nostro modello costruito da zero lo ritrova sui dati. In cinquant'anni ha reso quanto l'azionario con un ribasso massimo meno della metà, e ha guadagnato in quasi tutte le grandi crisi.

2. **Non è una macchina da soldi.** Dal 2013 i rendimenti sono stati modesti per tutti, modello e fondi reali. Ha avuto anni negativi anche lunghi, e chi lo avesse valutato solo sugli ultimi dieci anni lo avrebbe scartato.

3. **Il suo posto è dentro un portafoglio, non al posto del portafoglio.** Il valore principale è la scorrelazione con l'azionario nelle crisi prolungate: il 2008, il 2002, il 2022. Una quota del 10-30% ha ridotto le perdite massime in modo netto, a un costo in rendimento che dipende dal periodo.

4. **Il modo di realizzarlo conta più del modello.** Lo stesso segnale rende il 7,5% con i future e l'1,0% con i certificati. Per un risparmiatore la scelta realistica è tra un fondo o ETF dedicato e niente; il fai da te ha senso solo con capitali importanti.

5. **I costi e la scelta del gestore sono decisivi.** Su una strategia che rende pochi punti l'anno, un punto di commissione e la differenza tra un gestore e l'altro pesano quanto la strategia stessa.

Nel frattempo, il nostro motore di trend following resta nel repository del blog: lo useremo come base per i prossimi test di strategie sistematiche.

## Note metodologiche

- **Periodo**: dall'avvio di ciascun fondo a giugno 2026, rendimenti mensili in dollari. Per i portafogli, gennaio 1977 - giugno 2026 e febbraio 2010 - giugno 2026.
- **Fondi**: prezzi giornalieri rettificati per le distribuzioni (total return), al netto delle commissioni di gestione. Fonte: Yahoo Finance.
- **Nostro modello**: semplificato del capitolo 2 (segnale a 12 mesi, volatilità obiettivo 10%, 25 mercati), al lordo e al netto di un'ipotetica commissione dell'1% annuo.
- **MSCI World**: total return in dollari.
- **Portafogli**: ribilanciati ogni mese, senza costi di ribilanciamento. Il portafoglio sovrapposto somma al rendimento dell'MSCI World il rendimento del trend following meno il tasso dei T-bill.
- **Sharpe**: rendimento in eccesso sui T-bill a 3 mesi, annualizzato.
- **Rendimenti**: al lordo delle tasse.

## Fonti

- Hurst, B., Ooi, Y. H., Pedersen, L. H. (2017), *A Century of Evidence on Trend-Following Investing*, Journal of Portfolio Management. [AQR](https://www.aqr.com/Insights/Research/Journal-Article/A-Century-of-Evidence-on-Trend-Following-Investing)
- justETF, scheda dell'[iMGP DBi Managed Futures Fund R USD UCITS ETF](https://www.justetf.com/uk/etf-profile.html?isin=LU2951555585) e della [classe in euro](https://www.justetf.com/en/etf-profile.html?isin=LU2951555403); Borsa Italiana, scheda della [versione ex-commodities](https://www.borsaitaliana.it/borsa/etf/scheda/LU3024069877-XPMC.html?lang=en).
- QuotedData, [lancio del Man Active Trend Enhanced UCITS ETF](https://quoteddata.com/2026/11/man-group-brings-trend-following-etf-to-london-as-ai-shares-tumble/); ETF Stream, [scheda MAET](https://www.etfstream.com/etf-screener/MAET).
- Yahoo Finance: prezzi storici di AQMIX, ASFYX, WTMF, FMF, PQTIX, DBMF, KMLM, CTA.
- MSCI, [MSCI World Index](https://www.msci.com/indexes/index/990100); Federal Reserve Bank of St. Louis, [FRED](https://fred.stlouisfed.org/).
