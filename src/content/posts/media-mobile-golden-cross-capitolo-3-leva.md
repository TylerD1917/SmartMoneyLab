---
category: "strategie"
title: "Media mobile e golden cross, capitolo 3: con gli ETF a leva il rendimento sale e il rischio resta quello dell'indice"
description: "Media mobile a 10 mesi e golden cross con ETF a leva 1,5x e 2x su S&P 500, Nasdaq-100 e MSCI World dal 1990, periodi di 10 anni, correlazione con l'indice e verifica su altri 14 indici nel mondo."
pubDate: 2026-12-17
tags: ["media-mobile", "golden-cross", "etf-a-leva", "leva", "trend-following", "backtest", "sp500", "nasdaq"]
author: "SmartMoneyLab"
series: "trend-long-only"
seriesOrder: 3
draft: false
faq:
  - q: "Conviene usare un ETF a leva con la media mobile a 10 mesi?"
    a: "Nei dati dal 1990 sì, più che tenere sempre l'ETF a leva. Sull'S&P 500 la media mobile con un ETF 1,5x ha reso l'11,9% l'anno con una volatilità pari a quella dell'indice (18%) e una perdita massima del 36%, contro il 10,9% e il 55% dell'indice comprato e tenuto. Su altri 14 indici la stessa regola ha battuto l'indice in 9 casi e ha avuto una perdita massima più bassa in 13."
  - q: "Perché la leva funziona meglio con la media mobile che comprando e tenendo l'ETF?"
    a: "Perché gli ETF a leva perdono valore nelle fasi molto volatili, soprattutto nei mercati ribassisti con forti oscillazioni. La media mobile tende a stare fuori proprio in quelle fasi e a essere investita nelle fasi di rialzo, che sono anche le meno volatili. Così la leva lavora quasi solo quando le condizioni le sono favorevoli."
  - q: "La golden cross con ETF a leva funziona?"
    a: "Su S&P 500 e Nasdaq-100 ha dato ottimi risultati dal 1990, ma non ha superato la verifica su altri 14 indici: con un ETF 2x ha avuto una perdita massima peggiore dell'indice comprato e tenuto in 12 casi su 14, e ha battuto l'indice in rendimento solo in 7. La media mobile a 10 mesi ha retto molto meglio."
  - q: "Quanto può perdere la media mobile con ETF 2x?"
    a: "Sull'S&P 500 dal 1990 la perdita massima è stata del 45%, contro il 55% dell'indice e l'88% dell'ETF 2x comprato e tenuto. Sul Nasdaq-100 del 63%, contro l'83% e il 99%. La leva 2x con la regola riduce le perdite rispetto all'ETF 2x tenuto sempre, ma non rispetto all'indice senza leva nella maggior parte dei mercati."
---

## In breve

Nel [capitolo 2](/posts/media-mobile-golden-cross-capitolo-2-test-base/) abbiamo visto che la media mobile a 10 mesi e la golden cross, senza leva, non battono il mercato in termini di puro rendimento: rendono un po' meno, ma con molto meno rischio. Questo fa venire una malsana idea ad ogni analista quantitativo: aumentiamo l'esposizione! In questo capitolo verifichiamo infatti l'idea già aticipata nel [capitolo 1](/posts/media-mobile-golden-cross-capitolo-1-strategie/): se una strategia ha quasi lo stesso rendimento con meno rischio, si può aggiungere la leva fino a riportare il rischio al livello del mercato, e il rendimento dovrebbe salire.

Il test usa **ETF a leva 1,5x e 2x simulati con i loro costi reali** su S&P 500, Nasdaq-100 e MSCI World, dal 1990 a giugno 2026, in **dollari**. Poi la verifica su **altri 14 indici** nel mondo, ciascuno nella sua valuta. Le tasse restano fuori: le aggiungiamo nel capitolo 4, in euro.

Il risultato in cinque punti:

1. **La leva sulla regola funziona meglio della leva sull'indice.** Con la regola rendimento e rischio salgono insieme, in proporzione. Con l'ETF a leva comprato e tenuto il rischio sale molto più del rendimento, e oltre il 2x il rendimento addirittura scende.
2. **La media mobile con ETF 1,5x ha lo stesso rischio dell'indice e rende di più.** Sull'S&P 500 11,9% l'anno contro 10,9%, con una perdita massima del 36% invece del 55%. Risultato simile su Nasdaq-100 e MSCI World.
3. **In nessun periodo di 10 anni dal 1990 la regola con leva ha perso soldi** sui tre indici principali. Ha battuto l'indice nel 60-74% dei periodi con l'1,5x e nel 77-93% con il 2x.
4. **Fuori dai mercati più noti la media mobile regge, la golden cross no.** Su 14 indici la media mobile 1,5x batte l'indice in 9 casi con perdite massime più basse in 13; la golden cross 2x ha perdite massime peggiori dell'indice in 12 casi.
5. **Il punto di equilibrio è l'1,5x.** Il 2x rende ancora di più, ma riporta la perdita massima al livello dell'indice. Il 3x e i certificati a leva 7x con tutto il capitale portano perdite dal 60% fino all'azzeramento.

## Come funziona un ETF a leva, e perché da solo è pericoloso

Un ETF a leva 2x sull'S&P 500 punta a fare **ogni giorno** il doppio della variazione dell'indice: se l'indice sale dell'1%, l'ETF sale del 2%; se scende dell'1%, l'ETF scende del 2%. La leva viene ricalcolata ogni sera. Su un giorno il risultato è esattamente il doppio; su periodi più lunghi no.

Un esempio con due giorni. L'indice parte da 100, perde il 10% e poi guadagna l'11,1%: torna a 100. L'ETF 2x perde il 20% (scende a 80) e poi guadagna il 22,2% (sale a 97,8). L'indice è in pari, l'ETF ha perso il 2,2%. È il cosiddetto **decadimento da volatilità**: più il mercato oscilla, più un ETF a leva perde terreno rispetto al multiplo dell'indice. In un mercato che sale con regolarità vale il contrario, e l'ETF può fare più del doppio.

A questo si aggiungono i costi. Per ottenere la leva l'ETF si finanzia, e il costo del finanziamento è circa il tasso a breve più un margine. Nei nostri ETF simulati il rendimento giornaliero è:

- **la leva per il rendimento giornaliero dell'indice** (con i dividendi),
- **meno il costo della parte finanziata**: tasso dei titoli di Stato a tre mesi più 0,48% l'anno, calibrato sul costo effettivo del più vecchio ETF 2x sull'S&P 500 (ProShares Ultra S&P 500, quotato dal 2006),
- **meno le spese annue di gestione**: 0,45% per l'1,5x, 0,60% per il 2x, 0,75% per il 3x.

Le regole sono le stesse dei capitoli precedenti: quando il segnale è positivo si tiene l'ETF a leva, quando è negativo si tiene liquidità remunerata al tasso a breve. Costo 0,10% per ogni acquisto e vendita.

## Come si crea un etf a eva 1,5?

Banalmente si crea un portafoglio al 50% etf a leva 1x e 50% etf a leva 2x e si ribilancia ogni tot. 

## S&P 500 dal 1990

| S&P 500, 1990-giugno 2026 (USD) | Rendimento annuo | Volatilità | Sharpe | Perdita massima | Anno peggiore |
|---|---|---|---|---|---|
| Indice buy and hold | 10,9% | 18,0% | 0,52 | -55% | -37% (2008) |
| ETF 1,5x buy and hold | 13,1% | 27,0% | 0,49 | -74% | -54% (2008) |
| ETF 2x buy and hold | 14,8% | 36,0% | 0,49 | -88% | -67% (2008) |
| Media 10 mesi, senza leva | 9,5% | 12,2% | 0,59 | -24% | -20% (2022) |
| **Media 10 mesi con ETF 1,5x** | **11,9%** | **18,3%** | **0,56** | **-36%** | **-29% (2022)** |
| Media 10 mesi con ETF 2x | 14,2% | 24,4% | 0,56 | -45% | -38% (2022) |
| Golden cross con ETF 2x | 14,5% | 26,3% | 0,55 | -59% | -27% (1990) |

<figure>
  <img src="/charts/media-mobile-golden-cross-capitolo-3-leva/01_sp500_crescita_leva.png" alt="Grafico in scala logaritmica di 10.000 dollari investiti nell'S&P 500 dal 1990 con cinque strategie. L'indice arriva a 442.000 dollari, la media mobile con ETF 1,5x a 602.000, la media mobile con ETF 2x a 1.261.000, la golden cross con ETF 2x a 1.400.000, l'ETF 2x comprato e tenuto a 1.513.000. L'ETF 2x tenuto crolla però nel 2000-2002 e nel 2008-2009, mentre le versioni con regola restano quasi piatte in quegli anni." />
  <figcaption>L'ETF 2x comprato e tenuto arriva più in alto di tutti, ma attraversa due crolli di quasi il 90%. Le versioni con la regola restano ferme durante i grandi ribassi e ripartono da lì.</figcaption>
</figure>

Diecimila dollari investiti nel 1990 sono diventati 442.000 con l'indice, 602.000 con la media mobile con esposizione 1,5x, 1,26 milioni con la media mobile con esposizione 2x e 1,51 milioni con l'ETF 2x comprato e tenuto.

Sì, sull'S&P 500 l'ETF 2x tenuto sempre ha reso un po' più della media mobile 2x: 14,8% contro 14,2%. Tuttavia, qui viene il bello, per ottenerlo bisognava sopportare **due crolli enormi**: -78% dal massimo nel 2000-2002 e -88% nel 2007-2009. Dal massimo di marzo 2000 l'ETF 2x ha impiegato **quattordici anni**, fino a giugno 2014, per tornare in pari. Sul Nasdaq-100 è andata peggio: l'ETF 2x ha perso il 99% e ha recuperato il massimo del 2000 solo nell'agosto 2020, vent'anni dopo. Quasi nessuno, nella realtà, resta investito in queste condizioni e non venitemi a dire il contrario. 

<figure>
  <img src="/charts/media-mobile-golden-cross-capitolo-3-leva/03_sp500_perdite_leva.png" alt="Grafico della perdita dal massimo precedente dell'S&P 500 dal 1990. L'ETF 2x comprato e tenuto, in area rosa, tocca -78% nel 2002 e -88% nel 2009. L'indice, in area grigia, -47% nel 2002 e -55% nel 2009. La media mobile con ETF 1,5x e con ETF 2x, in linee blu, resta quasi sempre sopra -30%, con i minimi nel 2022 (-36% e -45%)." />
  <figcaption>Le due versioni con la regola attraversano il 2000-2002 e il 2008 quasi senza danni. Il loro anno peggiore è il 2022, con un calo più breve e accompagnato da rimbalzi.</figcaption>
</figure>

Nel 2000-2002 e nel 2008 la media mobile è uscita presto e ha passato gran parte del crollo in liquidità. Il suo anno peggiore è invece il **2022**: l'S&P 500 è sceso a più riprese, con rimbalzi che hanno fatto rientrare la regola, sempre con la leva, poco prima di nuovi cali, questo è il caso più sfavorevole: un calo abbastanza lungo da fare danni, ma con rimbalzi sufficienti a ingannare il segnale e farlo rientrare quando sarebbe meglio stare fuori.

## Rischio e rendimento: la leva sulla regola contro la leva sull'indice

Il grafico più importante del capitolo è questo. Per ogni indice mostra rendimento e volatilità con leva da 1x a 3x: in rosso l'indice e gli ETF a leva comprati e tenuti, in blu la media mobile, in arancione la golden cross.

<figure>
  <img src="/charts/media-mobile-golden-cross-capitolo-3-leva/02_rischio_rendimento.png" alt="Tre grafici rischio-rendimento per S&P 500, Nasdaq-100 e MSCI World dal 1990. Per ogni indice tre linee con leva 1x, 1,5x, 2x e 3x. La linea rossa del comprare e tenere sale poco e poi si piega verso il basso: sul Nasdaq-100 e sull'MSCI World il 3x rende meno del 2x. Le linee blu della media mobile e arancioni della golden cross salgono quasi in linea retta, molto più ripide." />
  <figcaption>Con la regola rendimento e volatilità crescono in proporzione. Con l'ETF a leva comprato e tenuto la volatilità cresce molto più del rendimento, e oltre il 2x il rendimento scende.</figcaption>
</figure>

La differenza tra le linee è il decadimento da volatilità visto all'inizio. Sull'**indice comprato e tenuto** ogni dose di leva in più porta sempre meno rendimento: sul Nasdaq-100 l'ETF 3x tenuto sempre ha reso il 15,9% l'anno, **meno dell'indice senza leva**, dopo aver perso il 99,98% del suo valore tra marzo 2000 e marzo 2009. Sull'MSCI World il 3x rende l'8,3%, poco più dell'indice, con un rischio tre volte maggiore.

Con le **strategie**, invece, le linee sono quasi rette: lo Sharpe resta quello della versione senza leva, cioè la leva aumenta rendimento e rischio nella stessa proporzione. Il motivo è quello indicato da Gayed e Bilello: le fasi in cui l'indice è sopra la sua media mobile sono in genere quelle di rialzo con volatilità bassa, le più favorevoli alla leva; quelle sotto la media sono i ribassi con volatilità alta, le più dannose. La regola tiene la leva soprattutto nelle prime e la toglie nelle seconde.

Il confronto decisivo è a **parità di rischio**. La media mobile con ETF 1,5x ha una volatilità molto vicina a quella dell'indice:

| A rischio simile (1990-giugno 2026, USD) | Indice buy and hold | Media 10 mesi con ETF 1,5x |
|---|---|---|
| **S&P 500**: rendimento / volatilità / perdita massima | 10,9% / 18,0% / -55% | 11,9% / 18,3% / -36% |
| **Nasdaq-100** | 15,3% / 26,4% / -83% | 17,6% / 28,9% / -50% |
| **MSCI World** | 7,9% / 15,8% / -58% | 9,4% / 14,7% / -41% |

Con la stessa volatilità dell'indice, la media mobile con ETF 1,5x ha reso **da 1 a 2,3 punti l'anno in più**, con una perdita massima **più bassa di 17-33 punti**. Sinceramente, è un risultato clamoroso che non mi aspettavo, da grande fan del buy and hold quale sono.

### Nasdaq-100 e MSCI World

| Nasdaq-100, 1990-giugno 2026 (USD) | Rendimento annuo | Volatilità | Sharpe | Perdita massima |
|---|---|---|---|---|
| Indice buy and hold | 15,3% | 26,4% | 0,57 | -83% |
| ETF 2x buy and hold | 19,5% | 52,8% | 0,55 | -99% |
| Media 10 mesi con ETF 1,5x | 17,6% | 28,9% | 0,61 | -50% |
| Media 10 mesi con ETF 2x | 20,6% | 38,5% | 0,61 | -63% |
| Golden cross con ETF 2x | 24,0% | 39,6% | 0,67 | -63% |

| MSCI World, 1990-giugno 2026 (USD) | Rendimento annuo | Volatilità | Sharpe | Perdita massima |
|---|---|---|---|---|
| Indice comprato e tenuto | 7,9% | 15,8% | 0,39 | -58% |
| ETF 2x comprato e tenuto | 9,3% | 31,6% | 0,35 | -85% |
| Media 10 mesi con ETF 1,5x | 9,4% | 14,7% | 0,50 | -41% |
| Media 10 mesi con ETF 2x | 11,1% | 19,6% | 0,50 | -53% |
| Golden cross con ETF 2x | 10,6% | 21,4% | 0,45 | -59% |

Due osservazioni. Sul **Nasdaq-100** la golden cross con ETF 2x ha dato il risultato migliore di tutto il test: 24% l'anno. Sull'**MSCI World** l'ETF 2x comprato e tenuto ha reso appena 1,4 punti più dell'indice con una perdita massima dell'85%, mentre la media mobile 1,5x rende di più con meno volatilità dell'indice stesso. Il mercato globale, meno volatile e meno brillante di quello americano, è il caso in cui la leva sulla regola mostra meglio il suo vantaggio.

## Su 10 anni: nessun periodo in perdita

Come in tutte le nostre analisi, guardiamo cosa avrebbe ottenuto chi avesse investito per 10 anni partendo in momenti diversi. Dal 1990 ci sono 107 periodi di 10 anni, con inizio ogni tre mesi dal gennaio 1990 al luglio 2016.

<figure>
  <img src="/charts/media-mobile-golden-cross-capitolo-3-leva/04_sp500_finestre_10_anni.png" alt="Grafico del rendimento annuo di ogni periodo di 10 anni dell'S&P 500, in base all'anno di inizio, dal 1990 al 2016. L'indice scende fino a -3% per i periodi iniziati nel 1999-2000; la media mobile con ETF 1,5x non scende mai sotto il 6%, e la media mobile con ETF 2x e la golden cross 2x non scendono sotto il 7%. Nei periodi iniziati dal 2010 al 2016 l'indice fa meglio della media mobile 1,5x." />
  <figcaption>Chi avesse iniziato nel 1999-2000 avrebbe perso soldi per 10 anni con l'indice, e guadagnato il 6-10% l'anno con la regola. Chi avesse iniziato dopo il 2010 avrebbe fatto meglio con l'indice.</figcaption>
</figure>

<figure>
  <img src="/charts/media-mobile-golden-cross-capitolo-3-leva/05_finestre_tre_indici.png" alt="Tre grafici con l'intervallo dei rendimenti annui dei periodi di 10 anni dal 1990 per S&P 500, Nasdaq-100 e MSCI World, per cinque strategie. L'ETF 2x comprato e tenuto ha l'intervallo più ampio, con periodi peggiori a -14%, -26% e -12%. Le versioni con la media mobile hanno il periodo peggiore sempre positivo, tra 1% e 7%, e mediane più alte dell'indice." />
  <figcaption>L'ETF 2x comprato e tenuto ha periodi di 10 anni con perdite del 12-26% l'anno. Con la media mobile il periodo peggiore resta sempre positivo.</figcaption>
</figure>

| Periodi di 10 anni dal 1990 (USD) | S&P 500 | Nasdaq-100 | MSCI World |
|---|---|---|---|
| **Indice buy and hold**: rendimento mediano / peggiore / perdita massima mediana | 9,5% / -3,0% / -45% | 13,5% / -7,0% / -50% | 7,3% / -2,2% / -47% |
| **ETF 2x buy and hold** | 11,3% / -13,9% / -75% | 16,2% / -25,9% / -80% | 7,8% / -11,7% / -78% |
| **Media 10 mesi con ETF 1,5x** | 13,0% / 6,3% / -23% | 18,1% / 2,6% / -36% | 10,9% / 5,9% / -17% |
| quota di periodi in cui batte l'indice | 71% | 60% | 74% |
| **Media 10 mesi con ETF 2x** | 16,3% / 6,7% / -30% | 21,4% / 1,0% / -46% | 13,5% / 7,1% / -25% |
| quota di periodi in cui batte l'indice | 89% | 77% | 93% |
| **Golden cross con ETF 2x** | 14,4% / 6,8% / -30% | 25,6% / 3,2% / -40% | 12,6% / 0,9% / -42% |
| quota di periodi in cui batte l'indice | 86% | 94% | 71% |

Il dato più forte della tabella: **nessuna delle versioni con regola ha avuto un periodo di 10 anni negativo** su nessuno dei tre indici, mentre l'indice senza leva ne ha avuti (chi ha comprato l'S&P 500 nel 1999-2000 ha perso soldi per dieci anni) e l'ETF 2x tenuto sempre ha avuto periodi con perdite fino al 26% l'anno.

Il dato più scomodo: i periodi in cui la regola ha perso contro l'indice sono **quelli iniziati dal 2010 al 2016**, cioè dieci anni senza grandi crolli, in cui i cali brevi del 2011, 2015-16, 2018 e 2020 hanno generato uscite costose. Sono anche i periodi più vicini a noi, e dicono la cosa più importante su questa strategia: funziona se nei prossimi anni ci sarà almeno un grande mercato ribassista prolungato. Nel 2010-2020 non c'è stato.

## Quanto segue l'indice: correlazione e asimmetria

Chi aggiunge questa strategia a un portafoglio vuole sapere quanto si muove insieme all'indice. La correlazione mensile tra la media mobile con leva e l'indice è di circa **0,71** sull'S&P 500 e sul Nasdaq-100 e **0,67** sull'MSCI World: alta, ma non totale. Su periodi di tre anni varia molto, da circa 0,2 negli anni di crisi, quando la regola è in liquidità mentre l'indice crolla, fino a 1 nei lunghi rialzi, quando la regola è sempre investita.

Più interessante è l'**asimmetria**: quanto la strategia segue l'indice nei mesi di rialzo rispetto ai mesi di ribasso.

<figure>
  <img src="/charts/media-mobile-golden-cross-capitolo-3-leva/06_sp500_beta_asimmetrico.png" alt="Grafico a barre della sensibilità mensile all'S&P 500 dal 1990, nei mesi di rialzo e di ribasso dell'indice, per cinque strategie. L'ETF 2x comprato e tenuto ha 2,05 e 1,99. La media mobile senza leva 0,34 e 0,29, con ETF 1,5x 0,52 e 0,41, con ETF 2x 0,71 e 0,53. La golden cross con ETF 2x 0,98 e 0,55." />
  <figcaption>L'ETF 2x tenuto sempre amplifica rialzi e ribassi allo stesso modo. Le versioni con regola partecipano ai rialzi più che ai ribassi.</figcaption>
</figure>

L'ETF 2x comprato e tenuto fa il doppio dell'indice sia quando sale sia quando scende: nessuna asimmetria. La media mobile con ETF 2x invece segue l'indice per il 71% nei mesi positivi e per il 53% in quelli negativi; la golden cross 2x per il 98% e il 55%. Sul Nasdaq-100 l'asimmetria è ancora più marcata: la media mobile 1,5x lo segue per il 73% quando sale e per il 35% quando scende.

Questi valori sono medie su tutti i mesi, compresi quelli in cui la regola è in liquidità. Non vanno letti come "la regola guadagna il 71% dei rialzi": nei singoli mesi di forte calo l'S&P 500 ha perso in media il 7,5%, la media mobile 2x il 6,5%. La protezione non arriva sul singolo mese, che spesso è il primo del crollo e coglie la regola ancora investita, ma sui **ribassi che durano molti mesi**, quando la regola è già uscita.

## La verifica su 14 indici

Fin qui abbiamo guardato tre indici americani o dominati dall'America. Il rischio è di aver trovato una regola che funziona solo lì, magari per caso. Per questo abbiamo ripetuto lo stesso test, con gli stessi ETF a leva simulati, su **14 indici di altri mercati**, dal 1990 o dal primo anno disponibile, ciascuno nella sua valuta con la liquidità al tasso a breve locale (quello tedesco per l'area euro, quello americano per i mercati asiatici emergenti) e un dividendo annuo stimato. 

<figure>
  <img src="/charts/media-mobile-golden-cross-capitolo-3-leva/07_validazione_14_indici.png" alt="Due grafici a punti per 14 indici. A sinistra il rendimento annuo in più rispetto all'indice comprato e tenuto per media mobile con ETF 1,5x, con ETF 2x e golden cross con ETF 2x: positivo per la maggior parte degli indici con la media mobile, fino a +8 punti sul KOSPI, negativo su Euro Stoxx 50, Russell 2000, ASX 200; la golden cross è negativa in metà dei casi. A destra la perdita massima: la media mobile 1,5x è quasi sempre meno profonda dell'indice, la golden cross 2x quasi sempre più profonda." />
  <figcaption>I cerchi blu scuro (media mobile 1,5x) stanno quasi sempre a destra della tacca grigia dell'indice nel grafico delle perdite. I rombi arancioni (golden cross 2x) quasi sempre a sinistra.</figcaption>
</figure>

| 14 indici, contro l'indice buy and hold | Batte in rendimento | Differenza mediana | Sharpe migliore | Perdita massima migliore | Perdita massima mediana |
|---|---|---|---|---|---|
| Indice comprato e tenuto | | | | | -57% |
| ETF 2x comprato e tenuto | 7 su 14 | +0,1 punti | 0 su 14 | 0 su 14 | -88% |
| Media 10 mesi, senza leva | 4 su 14 | -0,6 punti | 11 su 14 | 14 su 14 | -31% |
| **Media 10 mesi con ETF 1,5x** | **9 su 14** | **+1,7 punti** | **9 su 14** | **13 su 14** | **-46%** |
| Media 10 mesi con ETF 2x | 11 su 14 | +2,4 punti | 9 su 14 | 7 su 14 | -59% |
| Golden cross con ETF 2x | 7 su 14 | -0,5 punti | 4 su 14 | 2 su 14 | -70% |

| Indice e valuta | Dal | Indice | Media 10 mesi 1,5x | Media 10 mesi 2x | Golden cross 2x |
|---|---|---|---|---|---|
| CAC 40 (EUR) | 1991 | 8,1% / -63% | 8,5% / -43% | 9,5% / -53% | 6,5% / -66% |
| IBEX 35 (EUR) | 1994 | 9,2% / -56% | 11,3% / -44% | 13,6% / -58% | 13,6% / -70% |
| Euro Stoxx 50 (EUR) | 2008 | 6,2% / -52% | 4,2% / -37% | 4,4% / -48% | 1,8% / -71% |
| DAX (EUR) | 1990 | 7,5% / -73% | 9,6% / -44% | 10,7% / -55% | 7,9% / -72% |
| SMI (CHF) | 1991 | 8,9% / -53% | 10,9% / -47% | 13,7% / -59% | 11,3% / -70% |
| FTSE 100 (GBP) | 1990 | 7,8% / -47% | 7,6% / -28% | 8,2% / -43% | 6,1% / -59% |
| Nikkei 225 (JPY) | 1990 | 3,2% / -76% | 4,7% / -61% | 4,8% / -75% | 5,6% / -67% |
| Hang Seng (HKD) | 1990 | 9,2% / -64% | 9,1% / -61% | 9,7% / -73% | 7,8% / -84% |
| ASX 200 (AUD) | 1990 | 9,0% / -52% | 7,6% / -34% | 8,0% / -43% | 7,1% / -59% |
| TSX (CAD) | 1990 | 9,2% / -49% | 11,3% / -29% | 13,5% / -39% | 10,8% / -68% |
| KOSPI (KRW) | 1997 | 11,5% / -55% | 16,1% / -56% | 19,3% / -68% | 15,7% / -82% |
| Shanghai (CNY) | 1998 | 6,3% / -71% | 9,2% / -58% | 10,0% / -73% | 5,3% / -83% |
| Sensex (INR) | 1998 | 12,8% / -60% | 16,2% / -59% | 19,6% / -72% | 12,8% / -69% |
| Russell 2000 (USD) | 1990 | 9,7% / -59% | 8,0% / -57% | 8,7% / -70% | 4,5% / -78% |

*Rendimento annuo / perdita massima, fino a giugno 2026. Ogni indice va confrontato con il proprio comprare e tenere, non con gli altri indici.*

La verifica separa nettamente le due regole.

**La media mobile a 10 mesi regge.** Con l'ETF 1,5x batte l'indice in 9 mercati su 14, con un vantaggio mediano di 1,7 punti l'anno, e ha una perdita massima più bassa in 13 su 14 (l'eccezione, il KOSPI, è di un punto). Con il 2x batte l'indice in 11 mercati su 14, ma la perdita massima diventa simile a quella dell'indice: più bassa in 7 casi, più alta negli altri 7. I mercati migliori sono quelli con grandi crolli prolungati, come Spagna, Germania, Svizzera, Canada, Corea, India e Cina; i peggiori l'Euro Stoxx 50 (dati solo dal 2008, con molti cali brevi), il Russell 2000 delle piccole società americane, l'Australia, il Regno Unito e Hong Kong.

**La golden cross non regge.** Fuori da S&P 500 e Nasdaq-100 batte l'indice solo in metà dei mercati, con un rendimento mediano inferiore, e ha una perdita massima **peggiore dell'indice in 12 mercati su 14**, fino all'82-84% su KOSPI, Shanghai e Hang Seng. Il risultato eccellente sul Nasdaq-100 è con ogni probabilità frutto del periodo: la golden cross, che controlla il segnale ogni giorno, aggiunge rispetto alla media mobile mensile molti falsi segnali, e con la leva ogni falso segnale costa il doppio. Sull'S&P 500 e sul Nasdaq-100 degli ultimi trentacinque anni questi costi sono stati compensati; altrove no.

Questo è esattamente il motivo per cui si fanno verifiche out of sample, ovvero su dati diversi da quelli su cui una regola è stata scelta. Se ci fossimo fermati al Nasdaq-100, avremmo indicato la golden cross 2x come la strategia migliore.

## E i certificati a leva Fineco?

Ecco il box per i folli come me. Magari a qualcuno è venuto in mente di replicare il sistema usando perso non etf a leva bensì icertificati a leva Fineco (o strumenti simili) che offrono esposizione ben maggiore con poco capitale.

Nella [collana sul trend following](/serie/trend-following/) abbiamo usato i certificati a leva 7x di Fineco per ottenere esposizioni a leva con poco capitale. Li abbiamo provati anche qui, in due modi.

**Per ottenere un'esposizione 2x**, investendo nel certificato 7x circa 2/7 del capitale e lasciando il resto in liquidità, ribilanciando ogni mese. Rendono 2-3 punti l'anno meno degli ETF 2x con la stessa regola: sull'S&P 500 11,2% contro 14,2% con la media mobile, sul Nasdaq-100 18,3% contro 20,6%. La differenza viene dai costi di finanziamento del certificato, più alti di quelli di un ETF, e dal fatto che la leva 7x giornaliera sulla parte investita subisce un decadimento da volatilità molto più forte.

**Con tutto il capitale nel certificato** il risultato è disastroso. Dal 1990, la media mobile sull'S&P 500 con un certificato 5x ha reso il 14,2% l'anno, ma con una perdita massima dell'82%; con il 7x il 7,1% con una perdita massima del 94%. Sul Nasdaq-100 il 7x ha un rendimento negativo. See si parte dal 1928, tutte le versioni con certificati 5x e 7x **azzerano il capitale**: il 7x nel 1933, il 5x il 19 ottobre 1987, quando l'S&P 500 ha perso il 20% in un giorno con la regola ancora investita.

Per chi vuole applicare queste regole, la strada è quella degli ETF a leva, non dei certificati.

## E usano un etf a leva 3x?

Il grafico rischio-rendimento mostra che con la regola anche il 3x aumenta il rendimento: 17,7% sull'S&P 500, 23,6% sul Nasdaq-100, 13,8% sull'MSCI World. Ma le perdite massime diventano del 61%, 83% e 71%. Sono livelli in cui la differenza con l'ETF 2x tenuto sempre si riduce, e in cui un evento come il 1987, che la regola non può evitare, porterebbe a perdite del 60% in un giorno. Non lo consideriamo una scelta ragionevole.

## Cosa potrebbe andare storto

Prima di passare all'applicazione pratica, tre limiti da tenere presenti:

- **Il futuro può somigliare al 2010-2020.** Se i prossimi dieci anni non avranno grandi mercati ribassisti prolungati, la regola con leva farà probabilmente peggio dell'indice, come nei periodi di 10 anni iniziati in quegli anni.
- **I crolli improvvisi non si evitano.** Un calo come quello del 1987 o del marzo 2020 colpisce la regola mentre è investita, e con la leva il danno raddoppia.
- **Gli ultimi anni sono stati meno favorevoli alla leva giornaliera.** Negli anni 2020 a un giorno positivo dell'S&P 500 è seguito più spesso del solito un giorno negativo. Questa alternanza è il caso peggiore per un ETF ricalcolato ogni giorno, perché aumenta il decadimento da volatilità.

## Cosa ci portiamo al capitolo 4

Dal 1990, su tre indici principali e quattordici di verifica, il quadro è coerente:

- la **media mobile a 10 mesi con ETF 1,5x** ha lo stesso rischio dell'indice, rende di più nella maggior parte dei mercati e ha perdite massime più basse quasi ovunque: è la versione più equilibrata;
- la **media mobile con ETF 2x** rende ancora di più, ma con perdite massime simili a quelle dell'indice: è per chi accetta il rischio del mercato azionario in cambio di un rendimento più alto;
- la **golden cross con leva** va scartata, perché il suo successo su S&P 500 e Nasdaq-100 non si ripete altrove;
- **l'ETF a leva comprato e tenuto e i certificati con tutto il capitale** espongono a perdite tra l'85% e l'azzeramento.

Restano tre domande pratiche, che sono il tema del capitolo 4. Esistono ETF a leva UCITS, acquistabili da un risparmiatore italiano, che replicano questa strategia? Come si ottiene l'1,5x se gli ETF in commercio sono solo 2x o 3x? Quanto resta del vantaggio dopo commissioni, spread e il 26% di tasse su ogni guadagno realizzato? Lo verificheremo con un caso concreto: 10.000 euro su un conto Fineco.

## Fonti

- Dati S&P 500 (indice e total return), Nasdaq-100, MSCI World, indici internazionali: Yahoo Finance, S&P Dow Jones Indices, MSCI.
- Tassi a breve: Federal Reserve Bank of St. Louis, [FRED](https://fred.stlouisfed.org/) (Treasury bill a tre mesi, tassi interbancari a tre mesi di Germania e Regno Unito, tassi a breve del Giappone).
- Lo, A. W., MacKinlay, A. C. (1990), *An Econometric Analysis of Nonsynchronous Trading*, Journal of Econometrics 45, 181-211. [MIT](https://web.mit.edu/Alo/www/Papers/lo-mackinlay-90a.html)
- Gayed, M., Bilello, C. (2016), *Leverage for the Long Run*, premio Charles H. Dow 2016. [Sintesi di CXO Advisory](https://www.cxoadvisory.com/volatility-effects/leveraging-the-u-s-stock-market-based-on-sma-rules/)
- Faber, M. (2007, aggiornato 2013), *A Quantitative Approach to Tactical Asset Allocation*, Journal of Wealth Management. [SSRN](https://papers.ssrn.com/abstract=962461)
