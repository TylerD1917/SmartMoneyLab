---
category: "strategie"
title: "Media mobile e golden cross, capitolo 2: il test su S&P 500 dal 1928, altri cinque indici e 39 azioni"
description: "Media mobile a 10 mesi e golden cross 50/200 senza leva: rendimento quasi uguale al comprare e tenere, perdite massime dimezzate. Il test su un secolo di S&P 500, Nasdaq, MSCI World, DAX, Nikkei, FTSE e 39 azioni."
pubDate: 2026-12-17
tags: ["media-mobile", "golden-cross", "trend-following", "market-timing", "backtest", "sp500", "drawdown"]
author: "SmartMoneyLab"
series: "trend-long-only"
seriesOrder: 2

faq:
  - q: "La media mobile a 10 mesi rende più del comprare e tenere?"
    a: "No. Sull'S&P 500 dal 1928, con dividendi e costi, la media mobile a 10 mesi ha reso il 9,8% l'anno contro il 10,1% del comprare e tenere. La golden cross 50/200 il 9,9%. La differenza è nel rischio: la perdita massima scende dall'84% al 49% con la media mobile e al 45% con la golden cross."
  - q: "La media mobile funziona anche sulle singole azioni?"
    a: "Molto peggio che sugli indici. Su 39 grandi azioni la media mobile a 10 mesi ha battuto il comprare e tenere solo in 9 casi, con una perdita mediana di 2,3 punti di rendimento l'anno. Ha però ridotto la perdita massima in 37 casi su 39."
  - q: "Quante operazioni fa la strategia della media mobile a 10 mesi?"
    a: "Poche: sull'S&P 500 dal 1928 circa una vendita o un acquisto e mezzo all'anno, cioè un ciclo completo di uscita e rientro ogni 16 mesi circa. La golden cross 50/200 ancora meno, circa una operazione all'anno. Il capitale resta investito circa due terzi del tempo."
  - q: "Quale media mobile è la migliore, 10 mesi o 200 giorni?"
    a: "Nessuna in modo netto. Sull'S&P 500 le medie da 10, 12 e 14 mesi, la golden cross 50/200 e il prezzo sopra la media a 200 giorni danno risultati molto vicini. Le varianti più veloci (6 e 8 mesi, incrocio 20/100) rendono meno. Il risultato non dipende da un numero fortunato, ma nessuna variante batte il comprare e tenere in rendimento."
---

## In breve

Nel [capitolo 1](/posts/media-mobile-golden-cross-capitolo-1-strategie/) abbiamo presentato le due regole e fissato le condizioni del nostro test quantitativo, ora le mettiamo alla prova su serie storiche reali **senza leva**: un secolo di S&P 500, altri cinque indici e 39 azioni singole. I valori dell'S&P 500, del Nasdaq e dell'MSCI World sono in **dollari**; DAX, Nikkei e FTSE 100 sono nella loro valuta locale (euro, yen, sterline), con la liquidità remunerata al tasso a breve del rispettivo paese.

Il risultato in quattro punti:

1. **Il rendimento resta quasi uguale.** Sull'S&P 500 dal 1928 la media mobile a 10 mesi ha reso il 9,8% l'anno, la golden cross il 9,9%, il comprare e tenere il 10,1%.
2. **Il rischio scende molto.** La perdita massima passa dall'84% del comprare e tenere al 49% della media mobile e al 45% della golden cross. La volatilità scende di circa un terzo.
3. **Il vantaggio arriva solo nei grandi mercati ribassisti.** Le regole vincono negli anni '30, '70 e 2000, perdono negli anni '90, 2010 e 2020. Su 10 anni battono il comprare e tenere in rendimento circa quattro volte su dieci.
4. **Sulle azioni singole non funzionano.** La media mobile ha battuto il comprare e tenere in 9 azioni su 39, con una perdita mediana di oltre 2 punti l'anno.

Un rendimento simile con molto meno rischio non basta a battere il mercato, ma è la condizione per provarci con la leva. Potevo non tentare la strada del degenerato investitore a leva? È il tema del capitolo 3.

## Come abbiamo fatto il test

Le regole sono quelle fissate nel capitolo 1, basilari, e non sono state modificate dopo aver visto i risultati:

- **Media mobile a 10 mesi**: a fine mese, se il prezzo è sopra la media degli ultimi 10 prezzi di fine mese si è investiti per il mese successivo, altrimenti si è in liquidità.
- **Golden cross 50/200**: investiti dal giorno dopo in cui la media a 50 giorni è sopra quella a 200, in liquidità altrimenti.
- **Segnale sul prezzo, rendimento con i dividendi**: il segnale si calcola sull'indice di prezzo, il rendimento quando si è investiti include i dividendi reinvestiti.
- **Liquidità**: remunerata al tasso dei titoli di Stato a tre mesi (in dollari i Treasury bill americani).
- **Costi**: 0,10% per ogni acquisto e ogni vendita. Le tasse le aggiungiamo nel capitolo 4.

I dati dell'S&P 500 partono dal 1928: prezzi giornalieri da Yahoo Finance, dividendi da Robert Shiller fino al 1987 e dall'indice total return ufficiale dopo. Gli altri indici partono da quando sono disponibili i dati giornalieri. Per Nasdaq, Nikkei e FTSE 100, di cui abbiamo solo l'indice di prezzo, aggiungiamo un dividendo annuo stimato e costante; il DAX è già un indice con dividendi reinvestiti.

## S&P 500 dal 1928

| S&P 500, dal 1928 a giugno 2026 (USD) | buy and hold | Media mobile 10 mesi | Golden cross 50/200 |
|---|---|---|---|
| Rendimento annuo | 10,1% | 9,8% | 9,9% |
| Volatilità annua | 19,0% | 12,9% | 13,4% |
| Rapporto rendimento/rischio (Sharpe) | 0,43 | 0,54 | 0,53 |
| Perdita massima | -83,6% | -49,0% | -44,7% |
| Tempo investito | 100% | 68% | 68% |
| Operazioni all'anno | 0 | 1,5 | 1,0 |

Il rapporto rendimento/rischio, o indice di Sharpe, misura quanto rendimento in più della liquidità si ottiene per ogni unità di volatilità: più è alto, meglio è.

<figure>
  <img src="/charts/media-mobile-golden-cross-capitolo-2-test-base/01_sp500_crescita_dal_1928.png" alt="Grafico in scala logaritmica di 100 dollari investiti nell'S&P 500 dal 1928 con tre strategie. Il comprare e tenere arriva a circa 1,1 milioni di dollari, la golden cross a circa 1 milione, la media mobile a 10 mesi a circa 880.000 dollari. Le due regole sono sopra il comprare e tenere per gran parte del periodo e vengono raggiunte negli ultimi anni." />
  <figcaption>Le due regole sono rimaste davanti per gran parte del secolo grazie al vantaggio accumulato nel 1929-1932. Il comprare e tenere le ha raggiunte e superate solo negli ultimi quindici anni.</figcaption>
</figure>

Su quasi un secolo, 100 dollari sono diventati circa 1,1 milioni con il comprare e tenere, 1 milione con la golden cross e 880.000 con la media mobile. La differenza finale sembra grande, ma corrisponde a 0,3 punti di rendimento l'anno: dopo 97 anni di interesse composto anche piccole differenze si moltiplicano.

Il grafico mostra anche **come** si arriva a quei numeri. Le due regole hanno costruito quasi tutto il loro vantaggio nel crollo del 1929-1932, quando l'S&P 500 ha perso l'84%. Poi lo hanno difeso nel 1973-74 e nel 2000-2002, e lo hanno perso lentamente nei lunghi rialzi degli anni '90 e degli ultimi quindici anni.

<figure>
  <img src="/charts/media-mobile-golden-cross-capitolo-2-test-base/02_sp500_perdite_dal_massimo.png" alt="Grafico della perdita dal massimo precedente dell'S&P 500 dal 1928, comprare e tenere in area grigia e media mobile a 10 mesi in linea blu. Il comprare e tenere tocca -84% nel 1932, -45% nel 1974, -47% nel 2002 e -55% nel 2009; la media mobile resta quasi sempre sopra -25%, con un minimo di -49% nel 1932 e -33% nel 1987." />
  <figcaption>Le aree grigie profonde sono i grandi mercati ribassisti: 1929-1932, 1973-74, 2000-2002, 2007-2009. La media mobile li attraversa con perdite molto minori. Il crollo di un giorno del 1987 invece la colpisce in pieno.</figcaption>
</figure>

Il grafico delle perdite è il vero motivo per cui queste regole sono così popolari. Nei quattro grandi mercati ribassisti del secolo il comprare e tenere ha perso il 45% (1973-74), il 47% (2000-2002), il 55% (2007-2009) e l'84% (1929-1932). La media mobile si è fermata rispettivamente al 14%, all'11% e al 10% nei primi tre casi. Nel 1929-1932 ha comunque toccato il -49%, perché è rientrata e uscita più volte nei violenti rimbalzi di quegli anni.

Ma c'è anche un limite evidente: le medie mobili **non proteggono dai crolli improvvisi**. Il 19 ottobre 1987 l'S&P 500 ha perso il 20% in un giorno, senza che i prezzi fossero scesi prima sotto la media. Le due strategie erano investite e hanno subito il crollo come il buy and hold, con una perdita del 33%. Nel crollo da Covid del 2020, durato un mese, la golden cross è uscita troppo tardi e ha subito tutto il calo (-34%); la media mobile è uscita a fine febbraio e si è fermata al -16%, ma è stata in parte fortuna di calendario.

## Decennio per decennio

<figure>
  <img src="/charts/media-mobile-golden-cross-capitolo-2-test-base/03_sp500_decenni.png" alt="Grafico a barre del rendimento annuo dell'S&P 500 per decennio dal 1930 al 2026 con tre strategie. Le regole battono il comprare e tenere negli anni '30, '70 e 2000, e perdono negli altri decenni, in modo marcato negli anni '90, 2010 e 2020." />
  <figcaption>Le regole vincono in tre decenni su dieci: quelli dei grandi crolli. Negli altri pagano il prezzo delle uscite inutili.</figcaption>
</figure>

| Decennio (USD) | buy and hold | Media mobile 10 mesi | Golden cross 50/200 |
|---|---|---|---|
| Anni '30 | 0,1% | 5,1% | 5,2% |
| Anni '40 | 9,1% | 6,7% | 6,0% |
| Anni '50 | 19,3% | 18,3% | 17,6% |
| Anni '60 | 7,8% | 6,3% | 6,7% |
| Anni '70 | 5,7% | 8,5% | 9,8% |
| Anni '80 | 17,0% | 15,1% | 16,3% |
| Anni '90 | 18,1% | 12,3% | 13,7% |
| 2000-2009 | -1,0% | 7,7% | 7,3% |
| 2010-2019 | 13,6% | 8,5% | 8,3% |
| 2020-giugno 2026 | 15,6% | 9,5% | 10,1% |

La tabella spiega meglio di qualsiasi media perché queste regole siano così discusse. Chi le avesse seguite tra il 2000 e il 2009 avrebbe guadagnato il 7,7% l'anno mentre l'indice perdeva; chi le avesse seguite dal 2010 avrebbe perso 5-6 punti l'anno rispetto al semplice acquisto dell'indice, per sedici anni. Ovviamente è oltremodo difficile restare fedeli a una strategia che per così tanto tempo fa peggio dell'alternativa più semplice.

Gli ultimi due decenni sono stati particolarmente sfavorevoli per un motivo preciso: i cali sono stati **brevi e seguiti da rimbalzi rapidi** (2011, 2015-16, 2018, 2020, 2022). Sono il caso peggiore per una media mobile, che esce dopo il calo e rientra dopo il rimbalzo.

## Su 10 anni: avanti quattro volte su dieci, ma solo nei periodi giusti

Come nelle altre nostre analisi, guardiamo cosa avrebbe ottenuto chi avesse investito per 10 anni partendo in mesi diversi. Dal 1928 ci sono 1.053 periodi di 10 anni con inizio a fine mese.

<figure>
  <img src="/charts/media-mobile-golden-cross-capitolo-2-test-base/05_sp500_finestre_10_anni.png" alt="Grafico della differenza di rendimento annuo tra media mobile a 10 mesi e comprare e tenere sull'S&P 500, per ogni periodo di 10 anni, in base all'anno di fine. La differenza è positiva per i periodi che finiscono intorno al 1940, tra il 1973 e il 1984 e tra il 2002 e il 2018, con un massimo di +10 punti a inizio 2009; è negativa negli altri periodi, fino a -9 punti nel 1942 e -7 punti negli ultimi anni." />
  <figcaption>Le fasce verdi sono i periodi di 10 anni che contenevano un grande mercato ribassista. Le fasce rosa tutti gli altri.</figcaption>
</figure>

La media mobile ha battuto il comprare e tenere in rendimento nel **41% dei periodi di 10 anni**, la golden cross nel 39%. Il vantaggio va da +10 punti l'anno (il decennio terminato a febbraio 2009, che conteneva sia il crollo del 2000-2002 sia quello del 2008) a -9 punti (quello terminato nel 1942, iniziato appena dopo il minimo del 1932 e segnato da rimbalzi violenti).

Il grafico rende evidente la natura di queste regole: **sono un'assicurazione**. Per molti anni si paga un premio, sotto forma di rendimento perso nelle uscite inutili; quando arriva un grande crollo, l'assicurazione paga. Chi le usa deve accettare di avere torto per lunghi periodi.

Il max drowdown, invece, è stato minore di quello del buy and hold nell'86% dei periodi di 10 anni con la media mobile e nell'89% con la golden cross.

## Esiste un numero migliore di 10 mesi?

Una delle critiche più serie a queste regole, come abbiamo visto nel capitolo 1, è che 10 mesi o 50 e 200 giorni siano numeri scelti a posteriori perché funzionavano bene sul passato. Abbiamo provato le varianti vicine, sempre sull'S&P 500 dal 1928.

<figure>
  <img src="/charts/media-mobile-golden-cross-capitolo-2-test-base/06_sp500_varianti.png" alt="Due grafici a barre con il rendimento annuo e la perdita massima dell'S&P 500 dal 1928 per dieci varianti: medie mobili da 6, 8, 10, 12 e 14 mesi, incroci 20/100, 50/150, 50/200, 100/300 e prezzo sopra la media a 200 giorni. Tutte rendono tra il 7,7% e il 9,9%, sotto il 10,1% del comprare e tenere; le perdite massime vanno dal 44% al 66%, contro l'84% del comprare e tenere." />
  <figcaption>Nessuna variante batte il comprare e tenere in rendimento. Tutte riducono molto la perdita massima.</figcaption>
</figure>

Tre osservazioni:

- **Le varianti lente si somigliano.** Medie da 10, 12 e 14 mesi, golden cross 50/200 e prezzo sopra la media a 200 giorni rendono tutte tra il 9,7% e il 9,9%. Il risultato non dipende da un numero fortunato.
- **Le varianti veloci rendono meno.** Medie da 6 e 8 mesi e l'incrocio 20/100 escono e rientrano più spesso, e pagano più falsi segnali: fino a 2,4 punti l'anno in meno del comprare e tenere.
- **Nessuna batte il mercato in rendimento.** Neppure scegliendo a posteriori la variante migliore.

Abbiamo anche provato a variare i costi di transazione, ma pesano poco: senza lo 0,10% per operazione la media mobile renderebbe il 9,9% invece del 9,8%, la golden cross il 10,0% invece del 9,9%. Con 1-1,5 operazioni l'anno le commissioni non sono il problema; le tasse, come vedremo nel capitolo 4, lo sono di più.

## Gli altri indici

Tuttavia, un risultato su un solo indice, anche se lungo un secolo, può essere un caso. Allora abbiamo ripetuto il test su altri cinque indici, dall'inizio dei dati giornalieri disponibili.

**Una nota sulla valuta.** S&P 500, Nasdaq e MSCI World sono in dollari. DAX, Nikkei e FTSE 100 li lasciamo nella loro valuta (euro, yen e sterline), con la liquidità remunerata al tasso a breve del rispettivo paese, perché? Convertirli in dollari aggiungerebbe l'effetto del cambio, che pesa allo stesso modo sulla strategia e sul comprare e tenere e non dice nulla sull'efficacia della regola. In valuta locale il confronto misura solo quello che ci interessa, cioè cosa succede uscendo dal mercato quando la tendenza è negativa. Per lo stesso motivo i rendimenti dei diversi indici non vanno confrontati tra loro, ma ciascuno con il proprio comprare e tenere.

<figure>
  <img src="/charts/media-mobile-golden-cross-capitolo-2-test-base/04_sei_indici.png" alt="Due grafici a barre per sei indici (S&P 500, Nasdaq, MSCI World, DAX, Nikkei, FTSE 100) con rendimento annuo e perdita massima di comprare e tenere, media mobile a 10 mesi e golden cross. Il rendimento delle regole è simile o inferiore al comprare e tenere, tranne il DAX con la media mobile; la perdita massima è molto inferiore in tutti gli indici." />
  <figcaption>Sul rendimento il quadro è misto. Sulla perdita massima no: in tutti e sei gli indici le due regole la riducono in modo netto.</figcaption>
</figure>

| Indice e valuta | Dal | buy and hold| Media mobile 10 mesi | Golden cross 50/200 |
|---|---|---|---|---|
| S&P 500 (USD) | 1928 | 10,1% / -84% | 9,8% / -49% | 9,9% / -45% |
| Nasdaq Composite (USD) | 1975 | 13,0% / -78% | 11,3% / -48% | 11,2% / -40% |
| MSCI World (USD) | 1975 | 10,1% / -58% | 9,5% / -25% | 9,1% / -34% |
| DAX (EUR) | 1988 | 8,1% / -73% | 8,7% / -31% | 7,5% / -45% |
| Nikkei 225 (JPY) | 1975 | 7,4% / -76% | 7,2% / -41% | 7,5% / -36% |
| FTSE 100 (GBP) | 1984 | 9,2% / -47% | 7,7% / -31% | 6,9% / -36% |

*Rendimento annuo / perdita massima, dividendi inclusi, costi inclusi.*

| Rapporto rendimento/rischio (Sharpe) | buy and hold | Media mobile 10 mesi | Golden cross 50/200 |
|---|---|---|---|
| S&P 500 | 0,43 | 0,54 | 0,53 |
| Nasdaq Composite | 0,50 | 0,51 | 0,50 |
| MSCI World | 0,45 | 0,55 | 0,49 |
| DAX | 0,34 | 0,45 | 0,37 |
| Nikkei 225 | 0,35 | 0,43 | 0,44 |
| FTSE 100 | 0,32 | 0,29 | 0,22 |

Il quadro conferma quello dell'S&P 500, con qualche sfumatura:

- **La perdita massima scende ovunque**, quasi sempre della metà o più. Sull'MSCI World la media mobile l'ha portata dal 58% al 25%.
- **Il rendimento scende quasi ovunque**, di poco o di molto. L'unica eccezione netta è il DAX con la media mobile (+0,6 punti l'anno), grazie ai crolli del 2000-2003 e del 2008, molto profondi sul mercato tedesco. Sul Nikkei le regole pareggiano, ma su 10 anni hanno battuto il comprare e tenere in due periodi su tre, perché il mercato giapponese ha passato vent'anni in calo dopo il 1990.
- **Il Nasdaq costa di più.** Il mercato più forte degli ultimi cinquant'anni penalizza le uscite: quasi 2 punti l'anno in meno, e lo Sharpe resta quasi uguale.
- **Il FTSE 100 è l'unico dove le regole falliscono anche sul rischio corretto**: lo Sharpe peggiora. La borsa inglese ha avuto cali frequenti ma poco profondi (la sua perdita massima è "solo" del 47%), quindi i falsi segnali non sono stati compensati da grandi crolli evitati.

**La regola generale emerge chiara: le medie mobili funzionano dove ci sono stati grandi mercati ribassisti prolungati, e costano dove i cali sono stati brevi o poco profondi.** Nel capitolo 3 verificheremo lo stesso principio su altri 14 indici.

## E sulle azioni singole?

Molti usano la golden cross e la media a 200 giorni sui singoli titoli, ed è lì che se ne parla di più sui social. Abbiamo provato le due regole su 39 grandi azioni americane ed europee, dal 1976 o dalla quotazione, con almeno 10 anni di dati: tra le altre Apple, Microsoft, Coca-Cola, Exxon, Eni, Intesa Sanpaolo, Siemens, Toyota, Nestlé. Ogni titolo nella sua valuta di quotazione.

<figure>
  <img src="/charts/media-mobile-golden-cross-capitolo-2-test-base/07_azioni_singole.png" alt="Grafico a barre orizzontali con la differenza di rendimento annuo tra media mobile a 10 mesi e comprare e tenere per 39 azioni. Nove azioni hanno una differenza positiva, tra cui Xerox +5 punti, Bayer +3, Nokia +3 e Deutsche Bank +2; trenta negativa, fino a Chevron, Apple, Meta e Microsoft con circa -5 punti." />
  <figcaption>La media mobile aiuta solo sui titoli che hanno avuto un crollo senza ritorno, come Xerox, Nokia o Deutsche Bank. Sui grandi vincitori costa fino a 5 punti l'anno.</figcaption>
</figure>

Il risultato è netto:

- la **media mobile a 10 mesi** ha battuto il comprare e tenere in **9 azioni su 39** (23%), con una perdita mediana di **2,3 punti l'anno**;
- la **golden cross** in **3 azioni su 39**, con una perdita mediana di 2,5 punti;
- entrambe hanno ridotto la perdita massima in quasi tutti i casi (37 e 33 su 39): la perdita massima mediana scende dal 73% al 53% con la media mobile.

Il motivo è nella natura delle singole azioni. Un indice è un paniere che segue l'economia, e i suoi movimenti lunghi sono dovuti a fasi di mercato che durano mesi o anni. Una singola azione invece si muove per notizie specifiche: un trimestre deludente, un prodotto nuovo, un'acquisizione. I cali sono più frequenti e più bruschi, i rimbalzi altrettanto, e la media mobile li insegue tutti. Sui titoli che hanno avuto un successo straordinario, come Apple, Microsoft o Meta, ogni uscita è stata un'occasione persa.

Le regole funzionano solo sui titoli che sono **crollati senza più riprendersi**: Xerox, Nokia, Deutsche Bank, Citigroup. Tuttavia, saperlo in anticipo è proprio il problema che queste regole dovrebbero risolvere. Per questo, da qui in avanti, il nostro esperimento quantitativo si concentra solo sugli indici. Magari in futuro espanderemo il test a 100 o 500 single stocks e vedremo se i risultati sono diversi. 

## Cosa ci portiamo al capitolo 3

Senza leva, la media mobile a 10 mesi e la golden cross **non battono il mercato**. Su un secolo di S&P 500 rendono 0,1-0,3 punti l'anno in meno del comprare e tenere, e in alcuni indici molto di più. Chi cerca un modo per guadagnare di più comprando e vendendo un ETF di tanto in tanto non lo troverà qui ma fanno un'altra cosa, in modo molto costante: **riducono il rischio lasciando il rendimento quasi invariato**. Volatilità di un terzo inferiore, perdita massima dimezzata, Sharpe più alto in cinque indici su sei.

Questo è proprio questa la condizione per l'idea di Gayed e Bilello che abbiamo presentato nel capitolo 1: se una strategia ha lo stesso rendimento con meno rischio, si può aggiungere la leva fino a riportare il rischio al livello del mercato, e a quel punto il rendimento dovrebbe essere più alto. Nel capitolo 3 la mettiamo alla prova con ETF a leva 1,5x e 2x su S&P 500, Nasdaq-100 e MSCI World, confrontandoli sia con l'indice sia con lo stesso ETF a leva comprato e tenuto.

## Fonti

- S&P 500: prezzi giornalieri dal 1928 da Yahoo Finance (^GSPC); dividendi da Robert Shiller, [Online Data](http://www.econ.yale.edu/~shiller/data.htm), fino al 1987 e dall'indice S&P 500 Total Return dal 1988.
- Nasdaq Composite, DAX, Nikkei 225, FTSE 100 e azioni singole: Yahoo Finance.
- MSCI World: indice MSCI World in dollari, prezzi giornalieri da Yahoo Finance e serie con dividendi reinvestiti di MSCI.
- Tassi a breve: Federal Reserve Bank of St. Louis, [FRED](https://fred.stlouisfed.org/) (Treasury bill a tre mesi, tassi interbancari a tre mesi di Germania e Regno Unito, tassi a breve del Giappone); NBER per gli anni precedenti al 1934.
- Faber, M. (2007, aggiornato 2013), *A Quantitative Approach to Tactical Asset Allocation*, Journal of Wealth Management. [SSRN](https://papers.ssrn.com/abstract=962461)
- Gayed, M., Bilello, C. (2016), *Leverage for the Long Run*. [Sintesi di CXO Advisory](https://www.cxoadvisory.com/volatility-effects/leveraging-the-u-s-stock-market-based-on-sma-rules/)
