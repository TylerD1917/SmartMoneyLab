---
category: "strategie"
title: "Trend following, capitolo 3: quanto capitale serve per replicarlo con i future"
description: "Il modello del capitolo 2 tradotto in contratti future veri: quanto valgono, quanto capitale serve per seguirlo fedelmente, margini, costi, rinnovi e fiscalità italiana. Capitolo 3 della collana."
pubDate: 2026-12-11
tags: ["trend-following", "future", "micro-future", "managed-futures", "capitale-minimo", "margini", "fiscalita"]
author: "SmartMoneyLab"
series: "trend-following"
seriesOrder: 3
draft: false
faq:
  - q: "Quanto capitale serve per fare trend following con i future?"
    a: "Nel nostro test, con i contratti micro e mini e un portafoglio di 25 mercati servono circa 500.000 dollari per seguire il modello in modo fedele (correlazione 0,98) e un milione per replicarlo quasi alla perfezione. Riducendo l'universo a 12 mercati bastano circa 250.000 dollari; con 100.000 dollari ci si avvicina ma con differenze sensibili."
  - q: "Cosa sono i micro future?"
    a: "Sono versioni ridotte dei contratti future standard, di solito un decimo della dimensione, introdotte dalle borse per gli investitori con meno capitale. Esistono per gli indici azionari principali, le valute, l'oro, l'argento, il rame e il petrolio. Non esistono per tutti i mercati: per esempio l'indice australiano SPI 200 ha solo il contratto standard."
  - q: "Quanto margine serve per un portafoglio di trend following?"
    a: "Nella nostra stima il margine iniziale richiesto dalle borse è stato in media circa il 10% del capitale, con punte intorno al 23%. Il resto del capitale non è impegnato e può restare in liquidità o titoli di Stato a breve, ma serve come riserva per le perdite giornaliere."
  - q: "Come sono tassati i future in Italia?"
    a: "Per una persona fisica che non esercita attività d'impresa, i guadagni sui future sono redditi diversi di natura finanziaria, tassati con imposta sostitutiva del 26%. Con un broker estero vanno indicati in dichiarazione dei redditi (regime dichiarativo); le perdite si possono compensare con altri redditi diversi."
---

## In breve

Nel [capitolo 2](/posts/trend-following-capitolo-2-analisi-quantitativa/) abbiamo costruito il nostro modello di trend following come se si potessero comprare quantità qualsiasi di ogni mercato: a fine maggio 2026, per esempio, il modello preciso voleva un'esposizione pari all'11% del capitale sull'S&P 500 e al -62% sul dollaro canadese. Nella realtà si comprano **contratti future interi**, e ogni contratto vale decine o centinaia di migliaia di dollari. In questo capitolo traduciamo il modello in contratti veri e misuriamo **quanto capitale serve** perché il portafoglio reale assomigli a quello ideale.

**Valuta.** Come il capitolo 2, anche questo è **in dollari**: i contratti sono quotati quasi tutti in dollari o convertiti in dollari ai cambi di fine giugno 2026. Il capitolo 4, il test homemade con i certificati disponibili su Fineco, sarà in euro.

Cinque risultati:

1. **I contratti standard sono troppo grandi per un privato.** Un future sull'S&P 500 vale circa 375.000 dollari, uno sul DAX oltre 700.000. Con soli contratti standard servono circa **5 milioni** per seguire il modello.
2. **I micro future cambiano tutto.** Usando le versioni micro e mini, con **500.000 dollari** il portafoglio reale ha una correlazione di 0,98 con quello ideale, con **1 milione** lo replica quasi alla perfezione.
3. **Il collo di bottiglia sono gli indici azionari.** Undici indici si dividono un quarto del rischio, ognuno pesa poco e con meno di 500.000 dollari la maggior parte si arrotonda a zero contratti.
4. **Con 12 mercati invece di 25 bastano circa 250.000 dollari**, ma il risultato diventa più dipendente da quali mercati si scelgono.
5. **Commissioni e margini non sono il problema.** Le commissioni pesano intorno allo 0,2% l'anno; il margine da versare è in media il 10% del capitale.

## Cosa sono i future, in breve

Un future è un contratto con cui ci si impegna a comprare (posizione long) o vendere (posizione short) una certa quantità di un bene a una data futura, a un prezzo fissato oggi. Nella pratica nessun investitore arriva alla scadenza: prima che il contratto scada lo si chiude e se ne apre uno uguale con scadenza successiva, si "rolla", è un **rinnovo** (o *roll*), che per la maggior parte dei contratti si fa ogni tre mesi.

Tre caratteristiche rendono i future lo strumento naturale del trend following:

- **Long e short sono simmetrici.** Vendere un future è facile quanto comprarlo, senza prestito titoli e senza costi aggiuntivi.
- **Si versa solo un margine.** Per controllare un contratto da 100.000 dollari la borsa chiede una garanzia di qualche migliaio di dollari. Il resto del capitale resta libero e può essere investito in titoli di Stato a breve, da cui l'interesse sulla liquidità che nel capitolo 2 era una delle due componenti del rendimento.
- **I guadagni e le perdite si regolano ogni giorno.** Se la posizione perde, il conto viene addebitato la sera stessa; se il saldo scende sotto il margine richiesto, bisogna versare altro denaro o chiudere posizioni.

Questo meccanismo permette alla strategia di avere un'esposizione lorda media di circa 3 volte il capitale (3,4 volte nel periodo 2000-2026) senza indebitarsi: non si prende nulla in prestito, si versa solo una garanzia.

## Quanto vale un contratto

Ogni future ha una dimensione fissa, stabilita dalla borsa: per gli indici azionari è un importo per punto di indice, per le valute una quantità fissa di moneta, per le materie prime una quantità fissa di barili, once o libbre. Moltiplicando per il prezzo si ottiene il **valore nominale** del contratto, cioè l'esposizione che si prende comprandone uno.

Negli ultimi anni le borse hanno introdotto versioni più piccole dei contratti principali. Il CME offre future micro sulle valute che sono [un decimo del contratto standard](https://www.cmegroup.com/markets/microsuite/fx), e micro su [oro (10 once), argento (1.000 once) e rame (2.500 libbre)](https://www.cmegroup.com/markets/microsuite/metals). Eurex ha lanciato nel 2021 i micro future su [DAX, EURO STOXX 50 e SMI](https://deutsche-boerse.com/dbg-en/media/press-releases/Eurex-introduces-its-first-micro-futures-on-benchmark-indices-2584068), con un valore pari al livello dell'indice. Esistono versioni ridotte anche per il [Nikkei](https://www.cmegroup.com/articles/faqs/faq-micro-nikkei-futures.html), il [CAC 40](https://live.euronext.com/en/product/index-futures/MFC-DPAR/contract-specification), l'[IBEX 35](https://www.meff.es/ing/Financial-Derivatives/Futures-Micro-IBEX35), il [FTSE 100](https://www.ice.com/products/83049148/Mini-FTSE-100-Index-Future), l'[Hang Seng](https://www.hkex.com.hk/Products/Listed-Derivatives/Equity-Index/Hang-Seng-Index-(HSI)/Mini-Hang-Seng-Index-Futures?sc_lang=en) e il [TSX 60 canadese](https://www.m-x.ca/en/markets/index-derivatives/sxm).

<figure>
  <img src="/charts/trend-following-capitolo-3-future-capitale-minimo/01_valore_contratti.png" alt="Grafico a barre orizzontali, in scala logaritmica, del valore in dollari di un contratto future standard e della sua versione micro o mini per i 25 mercati del modello, a giugno 2026. I contratti standard valgono da 70.000 a oltre 700.000 dollari, le versioni piccole da circa 6.000 a 70.000 dollari. L'indice australiano non ha una versione piccola." />
  <figcaption>I contratti standard valgono da 70.000 a oltre 700.000 dollari. Le versioni piccole li riducono di 4-25 volte, ma non esistono per tutti i mercati.</figcaption>
</figure>

| Mercato | Contratto standard | Valore (USD) | Versione piccola | Valore (USD) |
|---|---|---|---|---|
| S&P 500 | E-mini (ES) | 375.000 | Micro E-mini (MES) | 37.500 |
| Nasdaq | E-mini Nasdaq-100 (NQ) | 606.000 | Micro (MNQ) | 61.000 |
| Nikkei 225 | Nikkei in dollari (NKD) | 350.000 | Micro (MNK) | 35.000 |
| DAX | FDAX | 713.000 | Micro DAX (FDXS) | 29.000 |
| FTSE 100 | Z | 139.000 | Mini | 14.000 |
| Australia SPI 200 | AP | 155.000 | non esiste | |
| Treasury 2 anni | ZT | 200.000 | Yield future | 53.000 |
| Treasury 10 anni | ZN | 100.000 | Yield future | 12.000 |
| Euro | 6E | 143.000 | M6E | 14.000 |
| Yen | 6J | 77.000 | MJY | 8.000 |
| Oro | GC | 404.000 | MGC | 40.000 |
| Petrolio WTI | CL | 71.000 | MCL | 7.000 |
| Argento | SI | 297.000 | SIL | 59.000 |

*Valori a fine giugno 2026, arrotondati. La tabella completa dei 25 mercati è nel file dati allegato all'articolo.*

Per i titoli di Stato americani i contratti standard hanno un valore nominale di [200.000 dollari per il 2 anni e 100.000 per gli altri](https://www.cmegroup.com/education/courses/introduction-to-treasuries/understand-treasuries-contract-specifications). Non esistono micro future nel senso stretto. Il CME offre però i [yield future](https://www.cmegroup.com/education/articles-and-reports/introducing-yield-futures), che si muovono sul rendimento invece che sul prezzo e valgono 10 dollari per punto base: per un Treasury a 10 anni equivalgono a un'esposizione di circa 12.000 dollari. Li abbiamo usati come versione piccola, sapendo che funzionano in modo un po' diverso e sono molto meno scambiati dei contratti standard.

## Il test: dal modello ai contratti interi

Ogni fine mese, dal 2000 al 2026, abbiamo preso i pesi del modello semplificato del capitolo 2 (solo segnale a 12 mesi, volatilità obiettivo 10%) e li abbiamo trasformati in numero di contratti per un dato capitale:

*contratti = peso del modello × capitale / valore di un contratto*, arrotondato all'intero più vicino.

Se il modello vuole il 4% del capitale sull'S&P 500 e il capitale è di 250.000 dollari, servono 10.000 dollari di esposizione: un quarto di un Micro E-mini. Si arrotonda a zero, e quella posizione sparisce. Con 1 milione servirebbero 40.000 dollari, cioè un Micro E-mini: la posizione c'è, anche se un po' approssimata.

Tre ipotesi da tenere presenti:

- **Valori dei contratti fissi a oggi.** Usiamo il valore di giugno 2026 per tutto il periodo. La domanda è "con il capitale X, oggi, quanto ci si avvicina al modello?", non "cosa sarebbe successo nel 2003".
- **Commissioni.** 2,50 dollari per contratto per lato sui contratti standard e 0,75 sui micro, comprese le tariffe di borsa: sono ordini di grandezza tipici dei broker online per i future. Si aggiungono ai costi di transazione percentuali del capitolo 2.
- **Rinnovi.** Ogni posizione viene rinnovata 4 volte l'anno (indici, titoli di Stato, valute), 5-6 volte per i metalli e 12 per il petrolio, pagando ogni volta le commissioni di chiusura e riapertura.

Nel periodo 2000-2026 il modello ideale ha reso il 7,7% annuo con Sharpe 0,59 e un ribasso massimo del 22,4%. Questo il benchmark a cui confrontare i portafogli reali.

## Quanto capitale serve

<figure>
  <img src="/charts/trend-following-capitolo-3-future-capitale-minimo/02_capitale_e_fedelta.png" alt="Due grafici a linee con il capitale investito in scala logaritmica, da 25.000 a 10 milioni di dollari. A sinistra la correlazione del portafoglio reale con il modello ideale, a destra lo Sharpe ottenuto. Con soli contratti standard la correlazione supera 0,95 solo oltre 2 milioni; con micro e mini supera 0,95 intorno a 500.000 dollari; con 12 mercati e micro già a 250.000 dollari." />
  <figcaption>Con i contratti standard servono milioni. Con micro e mini la soglia scende a 500.000 dollari, e con 12 mercati a 250.000.</figcaption>
</figure>

| 2000-2026, modello semplificato | Correlazione con il modello | Rendimento annuo | Sharpe | Ribasso massimo | Commissioni annue |
|---|---|---|---|---|---|
| **Modello ideale** | 1,00 | 7,7% | 0,59 | -22,4% | |
| *Solo contratti standard* | | | | | |
| 250.000 $ | 0,58 | 3,8% | 0,34 | -11,0% | 0,06% |
| 1 milione $ | 0,87 | 5,4% | 0,42 | -18,0% | 0,08% |
| 5 milioni $ | 0,99 | 7,3% | 0,58 | -22,2% | 0,08% |
| *Con micro e mini* | | | | | |
| 50.000 $ | 0,75 | 4,2% | 0,34 | -15,1% | 0,16% |
| 100.000 $ | 0,87 | 4,9% | 0,38 | -18,6% | 0,18% |
| 250.000 $ | 0,94 | 6,4% | 0,53 | -20,8% | 0,18% |
| 500.000 $ | 0,98 | 7,1% | 0,57 | -20,4% | 0,19% |
| 1 milione $ | 0,99 | 7,7% | 0,59 | -22,8% | 0,19% |

La correlazione misura quanto il portafoglio reale si muove insieme a quello ideale: 1 vuol dire identico, 0 nessun legame.

I numeri dicono tre cose. Con soli contratti standard il modello è roba da fondi, non da privati: anche con un milione di dollari mancano metà delle posizioni. Con le versioni micro e mini la soglia scende di un ordine di grandezza: da 500.000 dollari in su il portafoglio reale ottiene quasi lo stesso Sharpe di quello ideale. Sotto i 250.000 dollari il portafoglio reale è un'altra strategia: rende meno e con un rischio diverso.

Il modello preciso del capitolo 2 (segnali a 1, 3 e 12 mesi) richiede un capitale simile, ma opera di più: le commissioni salgono a circa lo 0,25% l'anno. Motivo in più per preferire quello semplificato.

### Dove si perdono le posizioni

<figure>
  <img src="/charts/trend-following-capitolo-3-future-capitale-minimo/03_posizioni_azzerate.png" alt="Grafico a barre orizzontali con la quota di mesi, per ciascuno dei 25 mercati, in cui la posizione voluta dal modello si arrotonda a zero contratti, per capitali di 100.000, 250.000 e 500.000 dollari. Gli indici azionari e l'argento vengono azzerati quasi sempre fino a 250.000 dollari; titoli di Stato e valute quasi mai." />
  <figcaption>Titoli di Stato e valute si replicano bene anche con poco capitale. Gli indici azionari no.</figcaption>
</figure>

Il grafico mostra il problema. **Titoli di Stato e valute** non vengono quasi mai azzerati: il modello vuole posizioni grandi su questi mercati, perché sono poco volatili, e i contratti piccoli bastano. **Gli indici azionari** sono il contrario. Il modello dà a ciascuna classe lo stesso peso di rischio, e nella classe azionaria quel peso va diviso tra undici indici, ognuno dei quali è anche piuttosto volatile. Il risultato sono posizioni da pochi punti percentuali del capitale. Con 250.000 dollari, S&P 500, Nasdaq, Nikkei, Hang Seng, TSX, SPI 200 e DAX finiscono a zero contratti in oltre il 90% dei mesi.

Un portafoglio piccolo, quindi, non è una versione in scala del modello: è un modello **senza azioni**, che fa trend following quasi solo su titoli di Stato e valute. Proprio le due classi che, come abbiamo visto nel capitolo 2, hanno reso meno dopo il 2013.

## La soluzione: meno mercati

Se il problema è che undici indici azionari sono troppi per un capitale piccolo, la soluzione ovvia è usarne meno. Abbiamo costruito una versione da **12 mercati**: 3 indici azionari (S&P 500, DAX, Nikkei), 3 Treasury (2, 5 e 10 anni), 4 valute (euro, yen, sterlina, dollaro australiano) e 2 materie prime (oro e petrolio). Abbiamo scelto i mercati con contratti micro liquidi e con una certa distanza tra loro.

| 12 mercati, con micro e mini | Correlazione con il modello a 12 | Rendimento annuo | Sharpe | Ribasso massimo |
|---|---|---|---|---|
| Modello ideale a 12 mercati | 1,00 | 8,3% | 0,65 | -17,5% |
| 50.000 $ | 0,85 | 5,9% | 0,46 | -12,9% |
| 100.000 $ | 0,91 | 7,4% | 0,61 | -14,5% |
| 250.000 $ | 0,99 | 8,3% | 0,66 | -21,0% |
| 500.000 $ | 1,00 | 7,7% | 0,60 | -17,1% |

Con 12 mercati il portafoglio reale segue quello ideale con una correlazione di 0,99 già a **250.000 dollari**, con circa 43 contratti aperti in media e 57 ordini l'anno. Con 100.000 dollari ci si avvicina (0,91), con 50.000 la distanza diventa evidente.

### Il rischio di scegliere i mercati giusti a posteriori

Il modello a 12 mercati ha reso più di quello a 25 nel periodo 2000-2026 (Sharpe 0,65 contro 0,59), e dal 1977 lo eguaglia (0,66). Sembra un pasto gratis, ma va verificato: abbiamo scelto i mercati sapendo come sono andate le cose, e potremmo essere stati fortunati.

Per controllarlo abbiamo estratto a caso **70 portafogli da 12 mercati**, sempre con 3 indici azionari, 3 titoli di Stato, 4 valute e 2 materie prime, e li abbiamo testati dal 1977.

<figure>
  <img src="/charts/trend-following-capitolo-3-future-capitale-minimo/04_dodici_mercati_a_caso.png" alt="Istogramma dell'indice di Sharpe dal 1977 al 2026 di 70 portafogli da 12 mercati estratti a caso. La mediana è 0,62, i valori vanno da circa 0,36 a 0,75. Una linea indica lo Sharpe del portafoglio completo da 25 mercati (0,66) e una quella dei nostri 12 mercati (0,66)." />
  <figcaption>In media 12 mercati rendono un po' meno di 25. Soprattutto, il risultato dipende molto di più da quali mercati si scelgono.</figcaption>
</figure>

Lo Sharpe mediano dei portafogli casuali è **0,62**, contro 0,66 del portafoglio completo; due terzi dei portafogli casuali fanno peggio di quello completo. La dispersione è ampia: il 10% peggiore sta sotto 0,50, il 10% migliore sopra 0,71, e il peggiore in assoluto arriva a 0,36. I nostri 12 mercati stanno nella parte alta della distribuzione: una scelta ragionevole, ma con ogni probabilità anche un po' fortunata.

La conclusione è che ridurre i mercati è il compromesso giusto per chi ha meno capitale, ma ha un prezzo: un rendimento atteso un po' più basso e, soprattutto, una dipendenza molto maggiore dalle scelte iniziali. Con 25 mercati il risultato è quello della strategia; con 12 è quello della strategia più un po' di fortuna, buona o cattiva. Parliamo comunque di un capitale minimo ancora ben oltre la portata di un risparmiatore medio (100.000 $ - 250.000 $). 

## I margini

<figure>
  <img src="/charts/trend-following-capitolo-3-future-capitale-minimo/05_margine.png" alt="Grafico ad area del margine iniziale stimato in percentuale del capitale dal 2000 al 2026. Oscilla tipicamente tra il 6% e il 13%, con una media del 10% e punte fino al 23% nel 2023." />
  <figcaption>Il margine da versare è in media un decimo del capitale. Il resto è una riserva, non denaro da investire altrove.</figcaption>
</figure>

Il margine iniziale lo fissano le borse in base alla volatilità di ogni contratto e cambia nel tempo. Non avendo la serie storica dei margini di tutte le borse, lo abbiamo stimato in proporzione alla volatilità di ciascun mercato, calibrando la stima sui margini pubblicati dal CME per alcuni contratti micro sulle valute. Il risultato: il portafoglio del modello avrebbe richiesto in media un margine pari al **10% del capitale**, con punte del 23% nei mesi di maggiore esposizione.

Il resto del capitale non va considerato "libero". Nel mese peggiore dal 2000 il modello ha perso circa il 10%; le perdite si regolano ogni giorno e il conto deve sempre restare sopra il margine richiesto. Una regola prudente è tenere nel conto, in liquidità o titoli di Stato a breve, almeno il doppio o il triplo del margine. Il resto si può tenere in titoli di Stato a breve scadenza, che è esattamente l'ipotesi del modello: l'interesse sulla liquidità è parte del rendimento.

## Gli aspetti pratici

### Il broker

Servono un broker che dia accesso alle borse di tutti i mercati del portafoglio (CME, Eurex, ICE, Euronext, Osaka, Hong Kong, Montréal) e un conto abilitato ai derivati. Tra i broker accessibili dall'Italia, Interactive Brokers è quello che copre quasi tutte queste borse; alcuni broker italiani offrono i future, ma di solito su un numero più limitato di mercati. Va verificato caso per caso quali contratti micro e mini sono effettivamente negoziabili.

### La valuta del conto

Un risparmiatore italiano avrà il conto in euro, mentre i contratti sono in dollari, euro, sterline, yen, franchi e altre valute. Con i future questo crea meno complicazioni di quanto sembri: non si compra il sottostante, quindi il rischio di cambio riguarda solo i guadagni e le perdite giornalieri e i margini versati, non l'intero valore nominale. C'è però una differenza rispetto al nostro test: la liquidità di un conto in euro renderà il tasso dell'euro, non quello del T-bill americano. Il capitolo 4, interamente in euro, terrà conto di questo.

### I rinnovi e la consegna fisica

Ogni contratto va rinnovato prima della scadenza. Per gli indici azionari e i titoli di Stato vuol dire quattro volte l'anno, per il petrolio ogni mese. Attenzione ai contratti con **consegna fisica** (valute, metalli, Treasury): se non si chiude in tempo, si rischia di dover consegnare o ritirare il sottostante. I broker di solito chiudono d'ufficio le posizioni dei clienti privati qualche giorno prima, ma è meglio non arrivarci.

### La liquidità dei contratti piccoli

Non tutti i contratti piccoli sono ugualmente scambiati. I micro sull'S&P 500, sul Nasdaq, sull'oro e sulle valute principali sono molto liquidi; altri, come il mini sul FTSE 100 introdotto di recente, il mini IBEX o i yield future sui Treasury, hanno volumi molto più bassi e spread più larghi. Nel test abbiamo usato gli stessi costi di transazione percentuali per tutti; per i contratti meno liquidi sono probabilmente ottimistici.

### La fiscalità in Italia

Per una persona fisica che non esercita attività d'impresa, i guadagni sui future sono **redditi diversi di natura finanziaria** ai sensi dell'[articolo 67, comma 1, lettera c-quater del TUIR](https://www.dirittobancario.it/wp-content/uploads/sites/default/files/allegati/risoluzione_agenzia_delle_entrate_1_settembre_2016_n._71.pdf), tassati con imposta sostitutiva del **26%**. Il reddito imponibile è la somma algebrica dei differenziali positivi e negativi realizzati nell'anno. Le perdite sono deducibili dai redditi diversi della stessa natura dell'anno e dei quattro anni successivi: è una differenza importante rispetto agli ETF, i cui proventi sono redditi di capitale e non possono assorbire minusvalenze.

## Cosa portiamo al capitolo 4

1. **Il trend following "da manuale" richiede capitali da fondo.** Con soli contratti standard servono milioni di dollari.
2. **Con i micro future diventa alla portata di un privato benestante.** Da 500.000 dollari in su, con 25 mercati; da 250.000 con 12.
3. **Sotto i 100.000 dollari non è più lo stesso modello.** Si perdono quasi tutte le posizioni azionarie e il portafoglio diventa un trend following su titoli di Stato e valute.
4. **Ridurre i mercati funziona, ma aumenta il peso della fortuna.** Scegliere 12 mercati invece di 25 costa poco in media, ma rende il risultato molto più dipendente dalla scelta.
5. **Costi e margini sono gestibili.** Il vero ostacolo è la dimensione dei contratti, non le commissioni.

Resta la domanda di chi ha qualche decina di migliaia di euro e un conto presso un broker italiano: si può fare qualcosa di simile con gli strumenti che ha a disposizione? Nel capitolo 4 proviamo a costruire il sistema con i certificati a leva disponibili su Fineco, questa volta in euro.

## Note metodologiche

- **Periodo**: gennaio 2000 - giugno 2026, rendimenti mensili; il periodo parte dal 2000 perché da allora sono disponibili tutti e 25 i mercati. Per il confronto tra portafogli da 12 mercati abbiamo usato l'intero periodo dal 1977.
- **Modello**: semplificato del capitolo 2 (segnale a 12 mesi), volatilità obiettivo 10%, ribilanciamento mensile.
- **Valori dei contratti**: moltiplicatori ufficiali delle borse, prezzi e cambi al 30 giugno 2026. Per i Treasury standard abbiamo usato il valore nominale; per i yield future l'esposizione equivalente ricavata dalla durata finanziaria. Il livello dell'indice S&P/TSX 60 è stimato dal TSX Composite.
- **Commissioni**: 2,50 dollari per lato sui contratti standard, 0,75 sui micro e mini, più i costi di transazione percentuali del capitolo 2.
- **Margini**: stima pari a 0,4 volte la volatilità annua del mercato moltiplicata per l'esposizione, calibrata sui margini pubblicati dal CME per alcuni contratti micro.
- **Rendimenti**: in dollari, total return, al netto dei costi stimati e al lordo delle tasse.

## Fonti

- CME Group, [Micro FX futures](https://www.cmegroup.com/markets/microsuite/fx) e [FX Product Guide](https://cmegroup.com/markets/fx/g10.html).
- CME Group, [Micro Metals futures](https://www.cmegroup.com/markets/microsuite/metals) e [Micro WTI Crude Oil futures](https://www.cmegroup.com/education/courses/basic-principles-of-micro-wti-crude-oil-futures/micro-wti-crude-oil-futures-overview.html).
- CME Group, [Micro Nikkei futures](https://www.cmegroup.com/articles/faqs/faq-micro-nikkei-futures.html), [Treasury futures](https://www.cmegroup.com/education/courses/introduction-to-treasuries/understand-treasuries-contract-specifications), [Yield futures](https://www.cmegroup.com/education/articles-and-reports/introducing-yield-futures).
- Eurex, [Micro-DAX Futures](https://www.eurex.com/ex-en/markets/idx/dax/Micro-DAX-Futures-2615490) e [micro futures su DAX, EURO STOXX 50 e SMI](https://deutsche-boerse.com/dbg-en/media/press-releases/Eurex-introduces-its-first-micro-futures-on-benchmark-indices-2584068).
- ICE, [FTSE 100 Index Future](https://www.ice.com/products/38716764/FTSE-100-Index-Future) e [Mini FTSE 100 Index Future](https://www.ice.com/products/83049148/Mini-FTSE-100-Index-Future).
- Euronext, [CAC 40 Mini Future](https://live.euronext.com/en/product/index-futures/MFC-DPAR/contract-specification); MEFF, [IBEX 35](https://www.meff.es/ing/Financial-Derivatives/Futures-on-IBEX35) e [Micro IBEX 35](https://www.meff.es/ing/Financial-Derivatives/Futures-Micro-IBEX35).
- HKEX, [Mini-Hang Seng Index Futures](https://www.hkex.com.hk/Products/Listed-Derivatives/Equity-Index/Hang-Seng-Index-(HSI)/Mini-Hang-Seng-Index-Futures?sc_lang=en); Montréal Exchange, [S&P/TSX 60 Mini Futures](https://www.m-x.ca/en/markets/index-derivatives/sxm).
- Agenzia delle Entrate, [Risoluzione n. 71/E del 1° settembre 2016](https://www.dirittobancario.it/wp-content/uploads/sites/default/files/allegati/risoluzione_agenzia_delle_entrate_1_settembre_2016_n._71.pdf).
