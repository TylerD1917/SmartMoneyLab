---
category: "strategie"
title: "Trend following, capitolo 4: si può fare in casa con i certificati a leva di Fineco?"
description: "Il nostro modello di trend following replicato con certificati a leva fissa, turbo ed ETP disponibili su Fineco, in euro dal 2000: rendimento, costi, capitale minimo e dove si perde. Capitolo 4 della collana."
pubDate: 2026-12-11
tags: ["trend-following", "certificati-a-leva", "turbo", "etp", "fineco", "costi", "backtest"]
author: "SmartMoneyLab"
series: "trend-following"
seriesOrder: 4
draft: false
faq:
  - q: "Si può fare trend following con i certificati a leva?"
    a: "Tecnicamente sì: con certificati a leva fissa long e short su indici e materie prime, turbo sulle valute ed ETP a leva sui titoli di Stato si può costruire un portafoglio simile al modello. Nel nostro test dal 2000, in euro, la versione con i certificati ha però reso l'1,0% l'anno contro il 7,5% dello stesso modello realizzato con i future, con un ribasso massimo quasi doppio."
  - q: "Perché i certificati a leva rendono meno dei future?"
    a: "Per tre motivi, che nel nostro test pesano in modo simile: lo spread tra prezzo di acquisto e di vendita, pagato a ogni operazione e a ogni rinnovo (circa 2,3 punti l'anno); i costi propri dei prodotti, cioè la componente finanziaria dei certificati, i costi dei turbo e degli ETP (circa 2,5 punti); la leva giornaliera, i dividendi persi sugli indici di prezzo e il minor rendimento della liquidità (circa 1,7 punti)."
  - q: "Quanto capitale serve per replicare il trend following con i certificati?"
    a: "Il capitale non è il limite: con i certificati bastano poche migliaia di euro, perché si comprano a pezzi da pochi euro. Il problema sono i costi, che restano gli stessi a qualunque capitale. Sotto i 5.000 euro pesa anche la commissione minima sugli ETP."
---

## In breve

Nel [capitolo 3](/posts/trend-following-capitolo-3-future-capitale-minimo/) abbiamo visto che per replicare il nostro modello di trend following con i future servono centinaia di migliaia di dollari. Tuttavia, un risparmiatore italiano con qualche migliaio di euro, molta fantasia, qualche perversione e tempo da perdere potrebbe pensare di cercare di replicare la strategia  con conto online e altri strumenti (si eccomi qui!): sto parlando ( dei **certificati a leva fissa**, **turbo** ed **ETP a leva**, che permettono di andare long e short su indici, materie prime, valute e titoli di Stato con pochi euro. In questo capitolo proviamo a costruire il sistema con quello che offre una piattaforma diffusa come Fineco (E NON E' UNA SPONSORHIP PAGATA ANZI), e misuriamo quanto si avvicina al modello.

**Valuta.** A differenza dei capitoli 2, 3 e 5, questo capitolo è **in euro**: è il punto di vista di un risparmiatore italiano che investe dal proprio conto. Il riferimento non è quindi il modello del capitolo 2, ma lo stesso modello applicato allo stesso universo ridotto di mercati, realizzato con i future e calcolato in euro.

Cinque risultati:

1. **Con i certificati il trend following perde quasi tutto il suo vantaggio.** Dal 2000 a giugno 2026: 1,0% l'anno contro il 7,5% dello stesso portafoglio con i future, con un ribasso massimo del 33% contro il 17%.
2. **I costi si dividono in tre parti quasi uguali**: lo spread pagato a ogni operazione, i costi propri dei prodotti e gli effetti della leva giornaliera.
3. **Le valute sono il punto debole.** Senza i turbo sulle valute il risultato sale al 3,7% l'anno, ma resta meno della metà del riferimento e sotto l'MSCI World in euro (6,1%).
4. **La protezione nelle crisi resta, ridotta.** Nel 2008 i certificati avrebbero guadagnato il 10%, nel 2022 l'8%, mentre l'MSCI World in euro perdeva il 38% e il 13%.
5. **Il capitale non è il problema.** Con 5.000 euro il risultato è quasi lo stesso che con un capitale grande; i costi pesano allo stesso modo a qualunque cifra.

## Gli strumenti a disposizione

Su Fineco, come su altre piattaforme italiane, si negoziano tre famiglie di prodotti che permettono di prendere posizioni long e short con leva.

### Certificati a leva fissa

Replicano ogni giorno un multiplo fisso del rendimento giornaliero di un sottostante: un certificato 7x long sull'S&P 500 guadagna il 7% se l'indice sale dell'1% in un giorno, un 7x short guadagna il 7% se scende dell'1%. La formula, descritta nella nota informativa dell'emittente, ha quattro ingredienti:

- **la leva**, fissa e applicata al rendimento di ogni singolo giorno;
- **il cambio**: i certificati sono in euro ma non coperti dal rischio di cambio, quindi su un sottostante in dollari si guadagna o si perde anche sull'euro-dollaro;
- **la componente finanziaria**, cioè il costo del finanziamento della leva, che si paga ogni giorno ed è proporzionale alla leva;
- **la soglia di estinzione**: se il valore scende sotto un minimo il certificato si estingue. Un 7x long perde tutto con un ribasso giornaliero di circa il 14%.

Sugli indici azionari il sottostante è l'indice di **prezzo**: i dividendi non entrano, il che penalizza le posizioni long. I certificati hanno inoltre una scadenza, di solito di un anno, e vanno rinnovati.

### Turbo

Sono certificati con una soglia (knock-out): finché il sottostante non la tocca, si guadagna o si perde come con un'esposizione a leva; se la tocca, il turbo si estingue e vale zero. La leva non è fissa ma cambia con il prezzo. Su Fineco sono l'unico modo per prendere posizioni sulle valute, e solo sui cambi principali (euro-dollaro, sterlina-dollaro, euro-yen, euro-sterlina). Le scadenze sono brevi: per mantenere la posizione bisogna rinnovarli spesso.

### ETP a leva sui titoli di Stato

Per i titoli di Stato non esistono certificati a leva Fineco, almeno che io sappia. L'alternativa sono gli ETP quotati a Milano, come i WisdomTree 3x long e short sul Treasury a 10 anni (3TYL e 3TYS), che però si comprano con le commissioni ordinarie di Borsa.

## Il portafoglio fatto in casa

Dei 25 mercati del capitolo 2, con questi strumenti se ne possono coprire 11:

| Classe | Mercati | Strumento | Leva |
|---|---|---|---|
| Indici azionari | S&P 500, Nasdaq 100, DAX | Certificati a leva fissa long e short | 7x |
| Materie prime | Oro, argento, petrolio | Certificati a leva fissa long e short (sottostante future) | 4x |
| Valute | Euro-dollaro, sterlina-dollaro, euro-yen, euro-sterlina | Turbo long e short, rinnovati ogni mese | circa 10x |
| Titoli di Stato | Treasury 10 anni | ETP 3x long e short | 3x |

Mancano otto indici azionari su undici, tre titoli di Stato su quattro, il rame e le valute contro il franco svizzero e i dollari canadese e australiano.

**Il metodo.** Ogni fine mese il modello semplificato del capitolo 2 (segnale a 12 mesi, volatilità obiettivo 10%), ricalcolato su questi 11 mercati, decide le posizioni. Per ottenere un'esposizione del 21% sull'S&P 500 con un certificato 7x si investe il 3% del capitale nel certificato long; per un -14% sull'oro si investe il 3,5% nel certificato 4x short. Il resto del capitale sta in un ETF monetario in euro. La simulazione è giornaliera: ogni certificato segue la sua formula giorno per giorno, con estinzioni, cambio e costi.

**I costi ipotizzati:**

- **Spread denaro-lettera**, cioè la differenza tra prezzo di acquisto e di vendita, pagato a metà a ogni operazione: 0,5-0,6% del prezzo sui certificati sugli indici, 1,5% su quelli sulle materie prime, 1,5-3% sui turbo sulle valute, 0,4% sugli ETP. Sono valori un po' prudenti rispetto agli spread mediani che abbiamo rilevato sul listino Fineco a dicembre 2026.
- **Componente finanziaria** dei certificati: circa il 13% l'anno sul valore del certificato per un 7x, ricavato dalle condizioni definitive di due certificati sul Nasdaq 100 (codici IT0005727943 e IT0005729055), e la metà per i 4x.
- **Commissioni di negoziazione**: zero sui certificati, 0,19% sugli ETP con un minimo di 2,95 euro e un massimo di 19 euro per ordine.
- **ETP sui Treasury**: oltre alla commissione di gestione, abbiamo stimato un costo implicito confrontando il nostro modello con i prezzi reali di 3TYL dal 2015. Per allinearli serve un costo complessivo di circa il 3% l'anno.
- **Rinnovi**: i certificati a leva fissa vengono sostituiti una volta l'anno, i turbo sulle valute ogni mese.

## Il risultato

<figure>
  <img src="/charts/trend-following-capitolo-4-certificati-fineco/01_crescita.png" alt="Grafico a linee del rendimento cumulato in euro da gennaio 2000 a giugno 2026. Il modello realizzato con i future arriva a +580%, l'MSCI World in euro a +380%, la versione con i certificati senza valute a +162% e quella con i certificati completa a +31%." />
  <figcaption>Lo stesso modello, con gli stessi segnali: con i future arriva a +580%, con i certificati a +31%.</figcaption>
</figure>

| Gennaio 2000 - giugno 2026, in euro | Rendimento annuo | Volatilità | Sharpe | Ribasso massimo |
|---|---|---|---|---|
| Stesso modello con i future (riferimento) | 7,5% | 10,2% | 0,60 | -16,8% |
| **Con i certificati Fineco** | **1,0%** | 10,8% | 0,00 | -32,8% |
| Con i certificati, senza valute | 3,7% | 10,4% | 0,24 | -30,1% |
| Con i certificati, senza Treasury | 0,2% | 10,6% | -0,09 | -49,3% |
| MSCI World in euro | 6,1% | 14,1% | 0,37 | -55,9% |

*Lo Sharpe è calcolato rispetto alla liquidità in euro.*

Il risultato è netto, e tragico. Gli stessi segnali, applicati agli stessi mercati, producono il 7,5% l'anno con i future e l'1,0% con i certificati: in 26 anni e mezzo, +580% contro +31%. Il ribasso massimo raddoppia e lo Sharpe scende a zero, cioè il portafoglio non ha reso più della liquidità.

La correlazione dice qualcosa in più: quella mensile tra i certificati e il modello con i future è 0,89, quindi i segnali vengono seguiti. Il problema non è la replica delle posizioni ma il loro costo.

Il modello preciso del capitolo 2, che opera di più, fa ancora peggio: 0,0% l'anno contro il 6,3% del riferimento.

## Dove si perde

<figure>
  <img src="/charts/trend-following-capitolo-4-certificati-fineco/02_dove_si_perde.png" alt="Grafico a cascata che parte dal 7,5% annuo del modello con i future e scende all'1,0% dei certificati, attraverso tre voci: spread denaro-lettera -2,3 punti, costi dei prodotti -2,5 punti, leva giornaliera, dividendi e liquidità -1,7 punti." />
  <figcaption>Tre voci di costo, ognuna di circa due punti l'anno: nessuna da sola spiega tutto, insieme si mangiano quasi l'intero rendimento.</figcaption>
</figure>

Per capire dove va il rendimento abbiamo rifatto la simulazione togliendo una voce di costo alla volta.

**Lo spread: -2,3 punti l'anno.** Il sistema fa circa 180 operazioni l'anno: ribilanciamenti mensili, cambi di direzione, rinnovi annuali dei certificati e soprattutto rinnovi mensili dei turbo sulle valute. Ogni volta si paga mezzo spread. Sui turbo, che scadono ogni mese, lo spread si paga per intero dodici volte l'anno su una posizione che il modello magari tiene ferma per mesi.

**I costi dei prodotti: -2,5 punti.** La componente finanziaria dei certificati, il costo implicito dei turbo e quello degli ETP sui Treasury. Con i future il finanziamento della leva è implicito nel prezzo e costa il tasso di mercato; nei certificati si aggiunge un margine per l'emittente, che su leve alte diventa rilevante.

**Leva giornaliera, dividendi e liquidità: -1,7 punti.** Tre effetti minori che si sommano:

- la **leva giornaliera** fa sì che, in mercati che oscillano senza una direzione, il certificato perda valore anche se il sottostante torna al punto di partenza;
- i certificati long sugli indici di prezzo **perdono i dividendi**, che il future invece incorpora nel prezzo;
- la liquidità in un **ETF monetario** rende un po' meno del tasso interbancario, per i costi del fondo.

<figure>
  <img src="/charts/trend-following-capitolo-4-certificati-fineco/03_costo_leva_giornaliera.png" alt="Grafico a barre con la differenza di rendimento annuo tra un'esposizione del 30% all'S&P 500 ottenuta con certificati a leva 1x, 2x, 4x e 7x e la stessa esposizione con un future, dal 2007 al 2026, senza costi: -0,06%, -0,25%, -0,54% e -0,76%." />
  <figcaption>Anche senza alcun costo, la sola leva giornaliera costa di più quanto più la leva è alta.</figcaption>
</figure>

Il grafico isola l'effetto della sola leva giornaliera. Abbiamo preso un'esposizione del 30% all'S&P 500, ottenuta con certificati a leva diversa senza alcun costo, e l'abbiamo confrontata con la stessa esposizione realizzata con un future. Con un certificato 7x si perdono circa 0,8 punti l'anno, con un 1x quasi nulla. Classica conseguenza di voler comprare con poco capitale un prodotto molto a leva invece di aprire un'esposizione diretta.

### Il caso delle valute

Senza i turbo sulle valute, il risultato sale dall'1,0% al 3,7% l'anno, e le operazioni scendono da circa 180 a 87 l'anno. Le valute, con i future la classe più redditizia del capitolo 2, diventano con i turbo la più costosa: lo spread pagato a ogni rinnovo mensile su una leva di circa 10 volte assorbe tutto il guadagno del trend.

| Senza valute, in euro | Riferimento con i future | Con i certificati | Differenza |
|---|---|---|---|
| Rendimento annuo | 8,1% | 3,7% | -4,5 punti |
| di cui spread | | | -0,7 |
| di cui costi dei prodotti | | | -1,9 |
| di cui leva, dividendi, liquidità | | | -1,8 |

Anche senza valute, il portafoglio con i certificati perde più della metà del rendimento del riferimento. Fallimentare.

## Se si alza il rischio?

Una domanda naturale: se i costi si mangiano 4-6 punti l'anno, non si può prendere più rischio per compensarli? Abbiamo provato ad alzare la volatilità obiettivo nella versione senza valute.

| Senza valute | Volatilità obiettivo 10% | 15% | 20% | 30% |
|---|---|---|---|---|
| Riferimento con i future | 8,1% | 10,8% | 13,0% | 16,1% |
| Con i certificati | 3,7% | 4,4% | 4,7% | 4,0% |
| Ribasso massimo con i certificati | -30,1% | -38,7% | -41,2% | -45,1% |

Con i future il rendimento sale in proporzione al rischio. Con i certificati quasi non si muove, per due motivi: i costi crescono insieme alle posizioni, e oltre il 15% il capitale non basta più a comprare tutta l'esposizione richiesta. Con certificati 7x, ETP 3x e materie prime 4x, il portafoglio richiesto supera il patrimonio disponibile in più di metà dei mesi al 20% di volatilità e in quasi nove mesi su dieci al 30%, e il modello deve ridurre le posizioni. Il risultato è più rischio senza più rendimento.

## Con quanto capitale

<figure>
  <img src="/charts/trend-following-capitolo-4-certificati-fineco/04_capitale.png" alt="Grafico a barre con il rendimento annuo dal 2000 per capitale investito: 7,5% il riferimento con i future, 1,0% con i certificati e capitale grande, 0,9% con 25.000 euro, 0,7% con 10.000 euro, 0,5% con 5.000 euro e -1,5% con 1.000 euro." />
  <figcaption>Il capitale conta poco: il problema dei certificati non è la dimensione, sono i costi.</figcaption>
</figure>

Qui i certificati hanno un vantaggio reale sui future: si comprano a pezzi da pochi euro, quindi anche con 5.000 euro si possono replicare le posizioni del modello quasi esattamente. Il rendimento scende di poco al diminuire del capitale: 0,9% con 25.000 euro, 0,5% con 5.000. Sotto quella cifra il problema diventa la commissione minima di 2,95 euro sugli ETP dei Treasury, che con 1.000 euro pesa da sola oltre il 2% l'anno e porta il risultato in negativo. Senza valute, il rendimento passa dal 3,6% con 25.000 euro al 3,1% con 5.000.

## La protezione nelle crisi

Il trend following serve soprattutto quando le azioni crollano. Su questo i certificati mantengono una parte del valore.

| Anno | MSCI World in euro | Riferimento con i future | Con i certificati | Certificati senza valute |
|---|---|---|---|---|
| 2008 | -37,8% | +23,3% | +10,1% | +4,6% |
| 2002 | -32,0% | +27,5% | +12,0% | +11,2% |
| 2022 | -13,4% | +11,0% | +7,7% | +5,9% |
| 2001 | -12,3% | +14,4% | +9,9% | +13,2% |
| 2000 | -6,9% | +9,0% | +4,7% | +6,4% |

Nei cinque anni peggiori dell'MSCI World in euro dal 2000 il portafoglio con i certificati è sempre stato in positivo. Il guadagno è però circa la metà di quello del riferimento, e la correlazione mensile con l'azionario resta vicina a zero (-0,04). La funzione di diversificazione sopravvive; il rendimento nel resto del tempo no: con i certificati il portafoglio ha chiuso in perdita 13 anni su 26, contro 7 del riferimento.

## Cosa portiamo al capitolo 5

1. **Un trend following fatto in casa con i certificati è possibile, ma non conviene.** Con gli stessi segnali il rendimento scende dal 7,5% all'1,0% l'anno.
2. **Il problema non è il modello né il capitale, sono i costi strutturali dei prodotti.** Spread, componente finanziaria e leva giornaliera pesano ciascuno circa due punti l'anno.
3. **Le valute con i turbo sono la parte peggiore.** Toglierle migliora il risultato, ma il portafoglio resta lontano dal riferimento e sotto un semplice ETF azionario mondiale.
4. **Alzare il rischio non compensa i costi**: aumenta le perdite senza aumentare il rendimento.
5. **La protezione nelle crisi resta**, dimezzata. È l'unico argomento a favore, e non basta a giustificare il resto.

Se il fai da te con i future richiede centinaia di migliaia di dollari, e quello con i certificati si mangia quasi tutto il rendimento, per un risparmiatore resta una terza via: comprare un fondo o un ETF che fa trend following per mestiere. Nel capitolo 5 confronteremo il nostro modello con i fondi e gli ETF reali e tireremo le conclusioni della collana.

## Note metodologiche

- **Periodo**: gennaio 2000 - giugno 2026, simulazione giornaliera, rendimenti mensili. Segnali calcolati dal 1999.
- **Valuta**: euro. Liquidità non investita in un ETF monetario in euro (Euribor a 3 mesi meno 0,25% di costi). Lo Sharpe è calcolato rispetto all'Euribor.
- **Modello**: semplificato del capitolo 2 (segnale a 12 mesi), volatilità obiettivo 10%, ricalcolato sugli 11 mercati replicabili.
- **Riferimento con i future**: stessi pesi, applicati al rendimento in eccesso dei sottostanti (indici con dividendi stimati), con liquidità all'Euribor e costi di transazione dello 0,03%.
- **Certificati a leva fissa**: formula della nota informativa FinecoBank 2026, senza copertura dal cambio, soglia di estinzione 0,01 euro, rinnovo annuale a settembre. Sottostanti: S&P 500 e Nasdaq 100 di prezzo, DAX, oro, argento e petrolio ricostruiti dagli ETF GLD, SLV e USO.
- **Turbo sulle valute**: leva iniziale 10x, rinnovo mensile, costo implicito dell'1% annuo sul nozionale.
- **ETP sui Treasury**: 3x sul Treasury a 7 anni, che approssima la durata del future sul decennale, con costi complessivi del 2,97% annuo.
- **Spread**: stime prudenti basate sugli spread rilevati sul listino Fineco a dicembre 2026, applicate a tutto il periodo.
- **Rendimenti**: al lordo delle tasse. I guadagni sui certificati sono redditi diversi, quindi le minusvalenze sarebbero compensabili; non ne abbiamo tenuto conto.

## Fonti

- FinecoBank, nota informativa dei certificati a leva fissa 2026 e condizioni definitive dei certificati IT0005727943 e IT0005729055; KID del certificato FBK FIXLEV -7x SH NASDAQ (IT0005729014) e del Turbo Long E-mini Nasdaq (IT0005740714).
- WisdomTree, ETP 3TYL e 3TYS sul Treasury a 10 anni (prezzi di Borsa Italiana via Yahoo Finance).
- Federal Reserve Bank of St. Louis, [FRED](https://fred.stlouisfed.org/): tassi SOFR e Fed Funds, Treasury a 7 anni, cambi.
- Banca Centrale Europea: Euribor a 3 mesi.
- MSCI, [MSCI World Index](https://www.msci.com/indexes/index/990100).
