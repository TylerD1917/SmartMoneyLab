---
category: "strategie"
title: "Trend following, capitolo 2: il nostro modello su 25 mercati dal 1977, numeri alla mano"
description: "Costruiamo un modello di trend following su 25 mercati dal 1977, in dollari: rendimento, rischio, finestre di 10 anni, crisi, correlazione con l'azionario e il calo dopo il 2013. Capitolo 2 della collana."
pubDate: 2026-12-08
tags: ["trend-following", "time-series-momentum", "backtest", "managed-futures", "diversificazione", "volatilita", "finestre-mobili"]
author: "SmartMoneyLab"
series: "trend-following"
seriesOrder: 2
draft: false
faq:
  - q: "Quanto ha reso il trend following dal 1977?"
    a: "Nel nostro backtest su 25 mercati, in dollari e al lordo delle tasse ma al netto dei costi di transazione stimati, il modello di riferimento ha reso l'11,3% annuo da gennaio 1977 a giugno 2026, contro il 10,1% dell'MSCI World, con un drowdown massimo del 20,7% contro il 54,0% dell'indice azionario."
  - q: "Il trend following protegge davvero nelle crisi?"
    a: "Nel nostro modello sì, nella maggior parte dei casi: nei sei peggiori anni dell'MSCI World dal 1977 il modello di riferimento ha chiuso sempre in positivo, con un +24,6% nel 2008 e un +15,4% nel 2022. Ha perso invece in anni di ribassi brevi e improvvisi come il 2018."
  - q: "Perché il trend following rende meno dal 2013?"
    a: "Per due motivi. Il primo è che la liquidità rendeva quasi zero: la strategia incassa l'interesse sul capitale non impegnato, che prima del 2000 valeva quasi il 7% annuo. Il secondo è che il guadagno della strategia vera e propria si è ridotto, soprattutto sulle valute."
  - q: "Conviene un modello di trend following semplice o complesso?"
    a: "Nel nostro test il modello semplice, che guarda solo il rendimento a 12 mesi, ha reso quanto quello più articolato (Sharpe 0,66 per entrambi) con meno della metà dei costi di transazione e ha tenuto meglio dopo il 2013."
---

## In breve

Nel [capitolo 1](/posts/trend-following-capitolo-1-funziona-in-teoria/) abbiamo visto cosa dice la ricerca. Cos'è una strategia di "trend following", ora facciamo il passo successivo: costruiamo un nostro modello di trend following seguendo la letteratura, lo applichiamo a **25 mercati** (indici azionari, titoli di Stato americani, valute, materie prime) e lo testiamo da **gennaio 1977 a giugno 2026**. Il nostro sistema sconta alcuni "difetti" comuni alla letteratura che lo rendono una versione "ideale": nessun vincolo di capitale, posizioni frazionabili a piacere, come se avessimo accesso diretto ai future. Come si traduce in pratica lo vedremo nei capitoli 3 e 4.

**Una nota sulla valuta.** Questo capitolo, come il 3 e il 5, è interamente **in dollari**, per semplicità: i mercati del modello sono quotati quasi tutti in dollari e la liquidità di riferimento è il T-bill americano. Il capitolo 4, dove - follia lo so - tentiamo di replicare il sistema come un retail italiano qualunque con dei certificati disponibili su Fineco, sarà invece in euro. Tutti i rendimenti sono **total return** (dividendi e cedole inclusi), al netto dei costi di transazione stimati e al lordo delle tasse.

Cinque risultati:

1. **Sull'intero periodo il trend following ha battuto l'azionario mondiale con metà del rischio.** 11,3% annuo contro il 10,1% dell'MSCI World, con una volatilità di 10,8% contro 14,7% e un ribasso massimo del 20,7% contro il 54,0%.
2. **Ha fatto il suo mestiere nelle crisi.** Nei sei peggiori anni dell'MSCI World dal 1977 il modello preciso ha chiuso sempre in positivo: +24,6% nel 2008, +15,4% nel 2022.
3. **È quasi scorrelato dalle azioni**, ma la correlazione oscilla molto: positiva negli anni Ottanta e Novanta, negativa dopo il 2000.
4. **Dal 2013 rende molto meno.** Su ogni finestra di 10 anni iniziata dopo l'ottobre 2007 ha reso meno dell'MSCI World. Metà del calo si spiega con i tassi a zero, l'altra metà con un segnale più debole.
5. **Il modello semplice vale quanto quello complesso.** Guardare solo il rendimento a 12 mesi dà lo stesso Sharpe, costa meno della metà in commissioni e ha tenuto meglio negli ultimi anni.

## Il modello, passo per passo

Come da tradizione di questo progetto noi siamo tipo San Tommaso, se non vedo (vediamo) non credo (crediamo). Quindi belle le chiacchere sui managed futures, bellissimi i papers ma voglio testarla io sta strategia e vedere cosa ne esce dalla mia analisi quantitativa. Quindi mi sono costruito la mia strategia di trend following, con black jack e squillo di lusso!
Tralasciando le battute, abbiamo seguito lo schema di [Hurst, Ooi e Pedersen](https://www.aqr.com/Insights/Research/Journal-Article/A-Century-of-Evidence-on-Trend-Following-Investing) e di [Moskowitz, Ooi e Pedersen](https://papers.ssrn.com/abstract=2089463), con alcune semplificazioni che indichiamo. Come funziona? Ve lo spiego nel dettaglio. 

### 1. L'universo: 25 mercati

| Classe | Mercati | Dati disponibili da |
|---|---|---|
| Indici azionari (11) | S&P 500, Nasdaq Composite, Nikkei 225, FTSE 100, Hang Seng, TSX Canada, ASX Australia, CAC 40, SMI, IBEX 35, DAX | 1975-1993 secondo l'indice |
| Titoli di Stato USA (4) | Treasury a 2, 5, 10 e 30 anni | 1962-1977 |
| Valute contro dollaro (6) | Yen, franco svizzero, dollaro canadese, sterlina, dollaro australiano, euro | 1971 (euro dal 1999) |
| Materie prime (4) | Oro, petrolio WTI, argento, rame | 1975-2000 |

Ogni mercato entra nel modello quando ha almeno 12 mesi di storia, quindi il numero di posizioni cresce nel tempo: in media sono 21. Abbiamo usato solo serie con prezzi di fine mese effettivi, scartando quelle che riportano medie mensili, perché una media "liscia" i movimenti e fa sembrare i trend più regolari di quanto siano stati. Per questo le materie prime sono poche prima del 2000: è il limite principale del nostro universo rispetto ai 58 o 67 mercati degli studi di AQR.

Alcune scelte di costruzione dei dati:

- **Indici azionari**: rendimento di prezzo più un dividendo costante stimato per ciascun mercato, per avvicinarsi al rendimento di un future.
- **Treasury**: rendimento totale ricostruito dai tassi di mercato, come se si comprasse ogni mese un titolo nuovo alla pari.
- **Valute**: solo la variazione del cambio, senza il differenziale di tasso tra le due monete (il cosiddetto *carry*). È una scelta prudente: chi detiene una valuta ad alto tasso incasserebbe anche quel differenziale, qui lo ignoriamo.

### 2. Il segnale: long o short?

Abbiamo testato due versioni, che porteremo avanti per tutta la collana.

- **Modello preciso.** Per ogni mercato si guarda il segno del rendimento degli ultimi 1, 3 e 12 mesi e si fa la media. Se tutti e tre sono positivi il segnale è +1 (long pieno), se tutti negativi -1 (short pieno), con valori intermedi di +1/3 o -1/3 quando gli orizzonti sono in disaccordo. Si tratta della regola dello studio sul secolo di dati di AQR.
- **Modello semplificato.** Si guarda solo il rendimento degli ultimi 12 mesi: positivo long, negativo short. Si tratta della regola dello studio originale di Moskowitz, Ooi e Pedersen.

### 3. Il dimensionamento: quanto comprare?

Qui sta la parte meno intuitiva e che meno avevo valutato in una prima fase di implementazione della strategia. Ogni posizione viene **divisa per la volatilità del mercato**: si compra di più ciò che si muove poco (un Treasury a 2 anni) e di meno ciò che si muove molto (il petrolio). Così ogni mercato contribuisce al rischio in modo simile. La volatilità è stimata sui rendimenti giornalieri degli ultimi mesi, con più peso ai giorni recenti.

Poi le quattro classi di attivi ricevono **lo stesso peso di rischio**, indipendentemente dal numero di mercati che contengono: undici indici azionari non devono pesare quasi tre volte quattro materie prime.

Infine l'intero portafoglio viene scalato per puntare a una **volatilità del 10% annuo**, tenendo conto delle correlazioni tra i mercati osservate negli ultimi 36 mesi. Quando i mercati si muovono in modo indipendente il rischio complessivo scende e il modello aumenta le posizioni; quando si muovono insieme le riduce. Abbiamo posto un tetto all'esposizione lorda di 5 volte il capitale.

Il risultato è un portafoglio con un'esposizione lorda media di circa **3 volte il capitale**: la somma in valore assoluto di tutte le posizioni long e short vale in media tre volte quanto si è investito. Sembra moltissimo, ma è il modo normale di lavorare con i future e serve a portare a un rischio del 10% posizioni che, prese una a una, sono spesso su mercati poco volatili come i titoli di Stato. Il capitale non impegnato nei margini resta investito in liquidità (T-bill) e ne incassa l'interesse.

### 4. Costi e tempistica

Il portafoglio viene ribilanciato una volta al mese, a fine mese, e la posizione decisa resta ferma per tutto il mese successivo: il modello non usa mai informazioni che non avrebbe avuto. A ogni operazione paghiamo un costo stimato in proporzione al valore scambiato: 0,05% sugli indici azionari, 0,02% sui titoli di Stato, 0,03% sulle valute, 0,10% sulle materie prime. Sono stime in linea con gli spread dei future più liquidi, un po' prudenti per gli anni recenti e probabilmente ottimistiche per gli anni Settanta.

## I risultati sull'intero periodo

<figure>
  <img src="/charts/trend-following-capitolo-2-analisi-quantitativa/01_crescita.png" alt="Grafico in scala logaritmica del rendimento cumulato da gennaio 1977 a giugno 2026 di quattro strategie. I due modelli di trend following salgono in modo regolare fino al 2011 e poi si appiattiscono, chiudendo sopra il 20.000%. L'MSCI World chiude a circa +11.600% e il 60/40 a circa +6.700%." />
  <figcaption>Fino al 2011 il trend following cresce in modo quasi lineare, poi si appiattisce. L'MSCI World ha i grandi ribassi del 2000-2002 e del 2008, che il trend following quasi non vede.</figcaption>
</figure>

| Gennaio 1977 - giugno 2026, in USD | Trend preciso | Trend semplificato | MSCI World | 60/40 |
|---|---|---|---|---|
| Rendimento annuo | 11,3% | 11,6% | 10,1% | 8,9% |
| Volatilità | 10,8% | 11,3% | 14,7% | 9,6% |
| Sharpe | 0,66 | 0,66 | 0,44 | 0,49 |
| Sortino | 1,04 | 1,01 | 0,64 | 0,73 |
| Ribasso massimo | -20,7% | -22,4% | -54,0% | -31,9% |
| Calmar (rendimento / ribasso massimo) | 0,55 | 0,52 | 0,19 | 0,28 |
| Anni di calendario negativi (su 49) | 9 | 10 | 11 | 9 |
| Correlazione con l'MSCI World | 0,06 | 0,15 | 1,00 | 0,94 |

Il 60/40 è un portafoglio con il 60% in MSCI World e il 40% in Treasury a 10 anni, ribilanciato ogni mese. Lo Sharpe misura il rendimento in eccesso sulla liquidità per unità di volatilità; il Sortino conta solo la volatilità "cattiva", quella dei mesi sotto la liquidità.

Tre osservazioni. La prima: un rendimento simile all'azionario con un rischio molto più basso è esattamente ciò che la letteratura promette, e il nostro modello lo conferma, non me lo aspettavo, CLAMOROSO. La seconda: i due modelli finiscono quasi appaiati, anche se seguono percorsi un po' diversi. La terza: la distribuzione dei rendimenti mensili è leggermente asimmetrica a sinistra (asimmetria -0,43 per il preciso), un po' meno dell'MSCI World (-0,59). Il trend following non è la "assicurazione" che a volte si legge: ha anche mesi molto negativi, tipicamente quando un trend si inverte di colpo.

I costi di transazione pesano in modo molto diverso: **0,98% annuo** per il modello preciso, **0,42%** per il semplificato. Il segnale a 1 mese cambia direzione spesso e ogni cambio costa.

## Le finestre di 10 anni

Un rendimento medio su 50 anni dice poco a chi investe su un orizzonte più breve. Abbiamo quindi calcolato i risultati su tutte le finestre di 10 anni possibili, spostando l'inizio di 3 mesi alla volta: sono 159 finestre.

<figure>
  <img src="/charts/trend-following-capitolo-2-analisi-quantitativa/02_finestre_10_anni.png" alt="Grafico a linee del rendimento annuo composto su finestre di 10 anni, indicate con la data di fine, dal 1987 al 2026. I due modelli di trend following partono sopra il 20% e scendono gradualmente fino a valori tra l'1% e il 5% nelle finestre che finiscono dopo il 2018, mentre l'MSCI World risale sopra il 10%." />
  <figcaption>Per trent'anni il trend following ha battuto l'azionario su quasi ogni decennio. Dalle finestre che finiscono nel 2017 in poi la situazione si ribalta.</figcaption>
</figure>

| Su 159 finestre di 10 anni | Trend preciso | Trend semplificato | MSCI World | 60/40 |
|---|---|---|---|---|
| Rendimento annuo, mediana | 11,6% | 12,9% | 9,3% | 7,8% |
| Rendimento annuo, 5% peggiore | 1,6% | 2,3% | 2,2% | 4,2% |
| Rendimento annuo, finestra peggiore | 0,7% | 0,8% | -2,2% | 1,8% |
| Rendimento annuo, finestra migliore | 25,1% | 23,9% | 19,7% | 16,8% |
| Finestre con rendimento negativo | 0% | 0% | 4% | 0% |
| Sharpe, mediana | 0,82 | 0,79 | 0,44 | 0,54 |
| Ribasso massimo, mediana | -14,1% | -16,9% | -25,4% | -21,0% |

| Quota di finestre in cui il trend following... | Preciso vs MSCI World | Preciso vs 60/40 | Semplificato vs MSCI World | Semplificato vs 60/40 |
|---|---|---|---|---|
| rende di più | 77% | 75% | 74% | 75% |
| ha uno Sharpe più alto | 79% | 77% | 78% | 74% |
| ha un ribasso massimo più contenuto | 95% | 60% | 90% | 42% |

I numeri vanno letti insieme al grafico. Il 77% di vittorie non è distribuito a caso: il trend following vince **tutte** le finestre che iniziano fino al 2007 e **perde tutte** quelle iniziate da ottobre 2007 in poi. Chi ha investito nel 2012 ha ottenuto lo 0,7% annuo per dieci anni, il risultato peggiore della serie. L'ultima finestra, da luglio 2016 a giugno 2026, si chiude al 4,8% annuo per il modello preciso e al 4,6% per il semplificato, contro il 13,1% dell'MSCI World e l'8,1% del 60/40. Insomma, pare che la strategia dei miracoli si sia **rotta** dopo il 2007. 

Due cose però restano vere anche negli anni peggiori. Nessuna finestra di 10 anni è finita in perdita, cosa che all'MSCI World è successa (le finestre che finiscono nel 2009). E il ribasso massimo del trend following è stato più contenuto di quello dell'azionario nel 95% delle finestre.

### Quanto conta l'anno di partenza

| Rendimento annuo dall'inizio dell'anno indicato a giugno 2026 | Trend preciso | Trend semplificato | MSCI World | 60/40 |
|---|---|---|---|---|
| 1977 | 11,3% | 11,6% | 10,1% | 8,9% |
| 1980 | 11,5% | 11,5% | 10,2% | 9,1% |
| 1985 | 9,5% | 10,3% | 10,1% | 8,8% |
| 1990 | 8,6% | 9,0% | 7,9% | 7,1% |
| 1995 | 7,9% | 8,7% | 8,6% | 7,4% |
| 2000 | 6,4% | 7,7% | 6,6% | 5,9% |
| 2005 | 5,7% | 5,9% | 8,8% | 6,8% |
| 2010 | 3,7% | 4,6% | 11,0% | 7,8% |
| 2013 | 3,3% | 5,3% | 11,9% | 7,7% |
| 2016 | 3,5% | 3,8% | 12,6% | 8,1% |
| 2020 | 6,5% | 7,5% | 13,3% | 8,0% |

Il quadro è coerente: chi è partito prima del 2000 ha fatto meglio con il trend following che con l'azionario, chi è partito dopo il 2005 ha fatto molto peggio. Gli anni Venti di questo secolo mostrano una timida ripresa, trainata dal 2022.

## Il comportamento nelle crisi

<figure>
  <img src="/charts/trend-following-capitolo-2-analisi-quantitativa/03_anni_peggiori.png" alt="Grafico a barre affiancate degli otto anni peggiori dell'MSCI World dal 1977: 2008, 2002, 2022, 1990, 2001, 2000, 2018 e 2011. In sei casi il trend following ha un rendimento positivo tra +8,6% e +24,6%; nel 2018 perde l'1,0%, nel 2011 guadagna il 10,3%." />
  <figcaption>Negli otto anni peggiori dell'azionario mondiale dal 1977 il modello preciso ha perso solo una volta, nel 2018, e di poco. Il semplificato ha perso in tre anni su otto, sempre meno dell'azionario.</figcaption>
</figure>

| Anno | MSCI World | 60/40 | Trend preciso | Trend semplificato |
|---|---|---|---|---|
| 2008 | -40,7% | -20,2% | +24,6% | +18,2% |
| 2002 | -19,9% | -6,3% | +10,3% | +19,7% |
| 2022 | -18,1% | -17,2% | +15,4% | +15,8% |
| 1990 | -17,0% | -7,4% | +10,5% | -1,6% |
| 2001 | -16,8% | -7,9% | +8,6% | +18,0% |
| 2000 | -13,2% | -1,9% | +13,6% | +14,5% |
| 2018 | -8,7% | -4,9% | -1,0% | -6,8% |
| 2011 | -5,5% | +3,3% | +10,3% | -1,6% |

Il risultato più importante è il 2022: azioni e obbligazioni sono scese insieme, il 60/40 ha perso quasi quanto l'azionario e il trend following ha guadagnato il 15%. È lo scenario in cui la diversificazione classica tra azioni e titoli di Stato non funziona, e quello in cui il trend following è più utile, perché può andare short anche sui titoli di Stato.

Il 2018 mostra il caso opposto, quello descritto nel capitolo 1: un ribasso concentrato in poche settimane (ottobre-dicembre) dopo un lungo rialzo, senza il tempo di girarsi short. Il modello era posizionato long e ha subito la discesa.

Lo stesso schema si vede sui singoli mesi. Nel 5% dei mesi peggiori dell'MSCI World, che in media ha perso il 9,7%, il modello preciso ha guadagnato in media lo 0,3% e il 60/40 ha perso il 5,5%. Non è un guadagno: il trend following nei crolli improvvisi non fa soldi, semplicemente non li perde. I guadagni arrivano quando il ribasso si prolunga per mesi.

## La correlazione con l'azionario

<figure>
  <img src="/charts/trend-following-capitolo-2-analisi-quantitativa/04_correlazione_36_mesi.png" alt="Grafico a linee della correlazione su 36 mesi mobili tra i due modelli di trend following e l'MSCI World, dal 1980 al 2026. La correlazione oscilla tra circa -0,66 e +0,84, con valori prevalentemente positivi negli anni Ottanta e Novanta e prevalentemente negativi dopo il 2000." />
  <figcaption>Sull'intero periodo la correlazione è vicina a zero, ma è la media di fasi molto diverse.</figcaption>
</figure>

| Correlazione mensile con l'MSCI World | 1977-1999 | 2000-2012 | 2013-2026 |
|---|---|---|---|
| Trend preciso | +0,33 | -0,18 | -0,22 |
| Trend semplificato | +0,39 | -0,14 | -0,03 |
| 60/40 | +0,94 | +0,95 | +0,95 |

La correlazione del trend following con le azioni non è una costante, dipende da cosa fanno le azioni. In un lungo mercato rialzista come gli anni Ottanta e Novanta il modello è quasi sempre long sugli indici azionari, e quindi si muove con loro. Nei periodi di crisi si gira short e la correlazione diventa negativa. Su 36 mesi mobili ha oscillato tra -0,66 e +0,84.

Senza dubbio questo è un comportamento veramente utile in un portafoglio: il trend following tende a essere correlato con le azioni quando le azioni salgono e scorrelato quando scendono ma va tenuto presente che "correlazione zero" non vuol dire "si muove sempre al contrario", significa che si muove indipendentemente.

## Perché dagli anni 10 rende meno (l'elefante nella stanza)

<figure>
  <img src="/charts/trend-following-capitolo-2-analisi-quantitativa/05_liquidita_e_trend.png" alt="Due grafici a barre impilate, uno per modello, con il rendimento medio annuo in tre periodi: 1977-1999, 2000-2012 e 2013-2026. Ogni barra è divisa in liquidità (grigio) e trend al netto della liquidità (colorato). Nel modello preciso il totale scende da 16,8% a 9,8% a 3,7%; nel semplificato da 15,9% a 10,3% a 5,6%." />
  <figcaption>Due cose sono scese insieme: l'interesse sulla liquidità e il guadagno del trend vero e proprio.</figcaption>
</figure>

Il rendimento di un portafoglio di trend following ha due componenti. La prima è l'**interesse sulla liquidità**: con i future si versa solo un margine e il resto del capitale rimane investito in T-bill. La seconda è il **guadagno del trend** vero e proprio, cioè quanto le posizioni long e short rendono in più rispetto alla liquidità.

| Media annua | 1977-1999 | 2000-2012 | 2013-2026 |
|---|---|---|---|
| Liquidità (T-bill) | 6,9% | 2,1% | 1,8% |
| Trend netto, modello preciso | 9,8% | 7,8% | 1,9% |
| Trend netto, modello semplificato | 9,0% | 8,3% | 3,9% |
| Sharpe, modello preciso | 0,83 | 0,79 | 0,20 |
| Sharpe, modello semplificato | 0,73 | 0,79 | 0,39 |

Il quadro è chiaro. Tra il primo e il secondo periodo il trend netto regge quasi invariato e il calo del rendimento totale viene tutto dalla liquidità, scesa dal 7% al 2%. Nell'ultimo periodo invece è il trend stesso a rendere molto meno, e lo Sharpe del modello preciso crolla a 0,20.

Il calo riguarda tutte le classi, ma soprattutto le **valute**. Nel modello preciso, prima dei costi, il loro contributo al rendimento è passato da circa 3,8 punti l'anno nel primo periodo a 2,5 nel secondo e a 0,2 nell'ultimo; quello dei titoli di Stato da 3,2 a 2,7 e poi a 1,1. Dopo il 2013 le banche centrali dei paesi sviluppati hanno mosso i tassi insieme e poco, e i cambi hanno perso le grandi tendenze di lungo periodo che avevano negli anni Ottanta.

Il modello semplificato ha tenuto meglio (3,9% di trend netto contro 1,9%) proprio perché ignora i segnali a 1 e 3 mesi, che nell'ultimo decennio hanno girato spesso a vuoto: tante inversioni brevi, ciascuna pagata con un'operazione e spesso in perdita. Un fenomeno simile, dei  c.d. "punti di svolta" è già stato descritto da [Garg e coautori](https://people.duke.edu/~charvey/Research/Published_Papers/P167_Breaking_bad_trends.pdf).

## Da dove viene il risultato

### Le classi di attivi prese da sole

<figure>
  <img src="/charts/trend-following-capitolo-2-analisi-quantitativa/06_classi_di_attivi.png" alt="Grafico a barre con l'indice di Sharpe del trend following applicato separatamente a indici azionari, titoli di Stato, valute, materie prime e a tutte le classi insieme, per i due modelli. Le singole classi hanno Sharpe tra 0,17 e 0,59, il portafoglio completo 0,66 per entrambi i modelli." />
  <figcaption>Nessuna classe da sola arriva al risultato del portafoglio completo: il valore della strategia sta nella diversificazione tra mercati diversi.</figcaption>
</figure>

| Trend following su una sola classe, 1977-2026 | Rendimento annuo | Sharpe | Ribasso massimo |
|---|---|---|---|
| Indici azionari | 6,8% | 0,26 | -34,0% |
| Titoli di Stato USA | 7,3% | 0,33 | -35,1% |
| Valute | 11,2% | 0,59 | -26,7% |
| Materie prime | 5,6% | 0,17 | -46,2% |
| **Tutte insieme** | **11,3%** | **0,66** | **-20,7%** |

*Modello preciso, ogni classe scalata da sola alla volatilità del 10%.*

Secondo me questo è il grafico più istruttivo del capitolo. Preso un mercato alla volta, o una classe alla volta, il trend following è una strategia mediocre, con ribassi del 30-45%. Messe insieme, quattro strategie mediocri e poco correlate tra loro diventano una strategia buona, con un ribasso massimo dimezzato. Per questo i fondi professionali lavorano su 50-100 mercati, e per questo replicarlo su pochi strumenti sarà il problema centrale dei prossimi capitoli.

### Il segnale o il dimensionamento?

Nel capitolo 1 abbiamo citato la critica di [Kim, Tse e Wald](https://econpapers.repec.org/RePEc:eee:finmar:v:30:y:2016:i:c:p:103-124): secondo loro gran parte del risultato viene dal dimensionamento delle posizioni in base alla volatilità, non dal segnale. L'abbiamo verificata togliendo dal modello il primo livello di dimensionamento: ogni mercato riceve la stessa esposizione in capitale, qualunque sia la sua volatilità. Il resto (segnale, pesi uguali per classe, volatilità obiettivo del 10% sul portafoglio) resta invariato.

| 1977-2026 | Con dimensionamento per volatilità | Senza |
|---|---|---|
| Modello preciso: rendimento / Sharpe / ribasso massimo | 11,3% / 0,66 / -20,7% | 9,1% / 0,50 / -24,3% |
| Modello semplificato: rendimento / Sharpe / ribasso massimo | 11,6% / 0,66 / -22,4% | 10,0% / 0,57 / -23,6% |

Il dimensionamento conta: vale circa 0,1-0,15 punti di Sharpe e 1,5-2 punti di rendimento annuo. Ma anche senza, il segnale da solo produce uno Sharpe di 0,50-0,57, sopra quello dell'MSCI World (0,44) e del 60/40 (0,49), con un ribasso massimo che è meno della metà di quello azionario. Nel nostro test la critica è fondata ma non decisiva: il dimensionamento migliora la strategia, non la crea.

### Con più rischio?

Il 10% di volatilità è una scelta convenzionale. Alzando l'obiettivo al 15%:

| Volatilità obiettivo 15% | Rendimento annuo | Volatilità effettiva | Sharpe | Ribasso massimo | Esposizione lorda media |
|---|---|---|---|---|---|
| Modello preciso | 14,2% | 15,4% | 0,67 | -32,4% | 4,2 volte il capitale |
| Modello semplificato | 14,3% | 15,5% | 0,67 | -27,5% | 4,3 volte il capitale |

Lo Sharpe resta lo stesso, il rendimento sale di circa 3 punti e il ribasso massimo di circa 10. Questo mi conferma che la volatilità obiettivo è solo una "manopola": decide quanto rischio prendere, non quanto è buona la strategia. Oltre il 15% il tetto all'esposizione lorda comincia a limitare il modello per buona parte del tempo, e il rapporto rendimento/rischio peggiora.

## Cosa portiamo al capitolo 3

1. **La strategia funziona sui nostri dati come in letteratura**, con risultati un po' inferiori a quelli di AQR, coerenti con un universo più piccolo e povero di materie prime.
2. **Il suo valore principale è nei momenti in cui l'azionario va male a lungo.** Nel 2008 e nel 2022 è stato decisivo; nei crolli lampo no.
3. **L'ultimo decennio è stato debole**, per tassi a zero e meno tendenze sulle valute. Chi lo valuta solo sugli ultimi dieci anni lo scarterebbe, chi guarda cinquant'anni lo terrebbe. Entrambe le letture sono legittime, e la seconda non garantisce nulla sul futuro.
4. **Il modello semplificato è la scelta pratica migliore**: stesso risultato storico, meno operazioni, costi dimezzati, più robusto negli anni recenti.
5. **Servono molti mercati.** È il punto su cui si gioca tutto il resto della collana.

Nel prossimo capitolo vedremo cosa vuol dire applicare questo modello con i future veri: quanti contratti, quanto margine, e soprattutto quanto capitale serve per avere 25 mercati in portafoglio con posizioni dimensionate correttamente.

## Note metodologiche

- **Periodo**: gennaio 1977 - giugno 2026, rendimenti mensili. I dati partono dal 1975-1976 per permettere il calcolo del primo segnale a 12 mesi.
- **Valuta**: dollaro USA. Liquidità: T-bill a 3 mesi.
- **Benchmark**: MSCI World total return in dollari (dividendi reinvestiti); 60/40 con Treasury a 10 anni, ribilanciato mensilmente, senza costi.
- **Rendimenti**: total return, al netto dei costi di transazione stimati, al lordo di tasse e commissioni di gestione.
- **Finestre mobili**: 10 anni, passo di 3 mesi, 159 finestre.
- **Fonti dei dati**: MSCI per l'MSCI World; FRED (Federal Reserve di St. Louis) per tassi, cambi e Treasury; Yahoo Finance per indici azionari e alcune materie prime; Fondo Monetario Internazionale per alcune serie di materie prime.

## Fonti

- Moskowitz, T., Ooi, Y. H., Pedersen, L. H. (2012), *Time Series Momentum*, Journal of Financial Economics. [SSRN](https://papers.ssrn.com/abstract=2089463)
- Hurst, B., Ooi, Y. H., Pedersen, L. H. (2017), *A Century of Evidence on Trend-Following Investing*, Journal of Portfolio Management. [AQR](https://www.aqr.com/Insights/Research/Journal-Article/A-Century-of-Evidence-on-Trend-Following-Investing)
- Kim, A. Y., Tse, Y., Wald, J. K. (2016), *Time series momentum and volatility scaling*, Journal of Financial Markets. [EconPapers](https://econpapers.repec.org/RePEc:eee:finmar:v:30:y:2016:i:c:p:103-124)
- Garg, A., Goulding, C. L., Harvey, C. R., Mazzoleni, M. G. (2021), *Breaking Bad Trends*, Financial Analysts Journal. [PDF](https://people.duke.edu/~charvey/Research/Published_Papers/P167_Breaking_bad_trends.pdf)
- Federal Reserve Bank of St. Louis, [FRED](https://fred.stlouisfed.org/): tassi dei Treasury, T-bill, cambi.
- MSCI, [MSCI World Index](https://www.msci.com/indexes/index/990100).
