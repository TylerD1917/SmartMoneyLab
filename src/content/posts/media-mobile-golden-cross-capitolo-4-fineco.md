---
category: "strategie"
title: "Media mobile e golden cross, capitolo 4: 5.000 euro su Fineco con ETF a leva, commissioni e tasse"
description: "La media mobile a 10 mesi con ETF a leva reali su S&P 500, Nasdaq-100 e MSCI World, simulata in euro con 5.000 euro su Fineco: quote intere, commissioni, bollo e il 26% di tasse. Cosa resta del vantaggio su 10 anni."
pubDate: 2026-12-18
tags: ["media-mobile", "etf-a-leva", "fineco", "tasse", "minusvalenze", "trend-following", "msci-world", "sp500"]
author: "SmartMoneyLab"
series: "trend-long-only"
seriesOrder: 4

faq:
  - q: "Quanto costano le tasse sulla strategia della media mobile con ETF a leva?"
    a: "Molto. Nella nostra simulazione in euro dal 1990, con il 26% sulle plusvalenze e le minusvalenze da ETF non compensabili, le tasse tolgono 3,6-5,4 punti di rendimento annuo alla media mobile con ETF 2x, contro 0,8-1 punto al semplice acquisto dell'indice. Il motivo principale è che la strategia paga le tasse a ogni uscita dal mercato, mentre chi compra e tiene le paga una volta sola alla fine."
  - q: "Con 5.000 euro conviene la media mobile con ETF 2x o comprare e tenere l'indice?"
    a: "Sui periodi di 10 anni dal 1990, al netto di costi e tasse, la media mobile con ETF 2x ha fatto meglio dell'indice comprato e tenuto nel 79% dei casi sull'S&P 500 e nell'80% sull'MSCI World, senza mai chiudere un periodo in perdita. Il vantaggio però si è concentrato nei periodi con grandi crolli: tra quelli iniziati dal 2010 la strategia ha battuto l'S&P 500 meno di una volta su tre."
  - q: "Le minusvalenze degli ETF si possono compensare con le plusvalenze degli ETF?"
    a: "No. In Italia i guadagni sugli ETF sono redditi di capitale, le perdite redditi diversi. Le minusvalenze si compensano solo con plusvalenze da azioni, obbligazioni, ETC, ETN, certificati e derivati, entro il quarto anno successivo. Per una strategia che esce spesso dal mercato è un costo in più."
  - q: "Esiste un ETF a leva 2x sull'MSCI World acquistabile in Italia?"
    a: "Sì, l'Amundi MSCI World (2x) Leveraged UCITS ETF Acc (ISIN FR0014010HV4), lanciato a settembre 2025, con spese annue dello 0,60%. È quotato su Euronext Paris e Xetra, non su Borsa Italiana."
---

## In breve

Nel [capitolo 3](/posts/media-mobile-golden-cross-capitolo-3-leva/) la media mobile a 10 mesi con ETF a leva ha superato tutte le verifiche: più rendimento dell'indice a parità di rischio, nessun periodo di 10 anni in perdita, risultati confermati su 14 indici. Quei conti però erano in dollari, senza tasse e con un capitale che si poteva investire fino all'ultimo centesimo. In questo capitolo rifacciamo tutto come lo farebbe davvero un risparmiatore italiano: **5.000 euro su un conto Fineco**, ETF a leva **reali**, **quote intere**, commissioni, spread, bollo e il **26% di tasse** con le regole fiscali italiane sulle minusvalenze. Tutti i valori sono in **euro**.

Il risultato in cinque punti:

1. **Le tasse sono il costo più pesante, molto più delle commissioni.** Tolgono alla media mobile con ETF 2x da 3,6 a 5,4 punti di rendimento l'anno, contro 0,8-1 punto al semplice acquisto dell'indice.
2. **Sul periodo intero dal 1990 il vantaggio si riduce molto.** La media mobile 2x resta davanti all'indice, ma di 1,3-2,5 punti l'anno invece dei 4-7 prima delle tasse. La versione 1,5x non batte più l'indice.
3. **Sui periodi di 10 anni la media mobile 2x tiene bene.** Sull'S&P 500 e sull'MSCI World ha battuto l'indice in 8 periodi su 10 e **non ha mai chiuso un decennio in perdita**, mentre l'indice lo ha fatto in un periodo su sette.
4. **Ma il vantaggio arriva dai grandi crolli.** Tra i periodi iniziati dal 2010 la strategia ha battuto l'S&P 500 meno di una volta su tre.
5. **L'unico margine concreto per ridurre le tasse è il recupero delle minusvalenze**, che vale fino a circa un punto l'anno.

## Gli strumenti

Per ognuno dei tre indici servono un ETF senza leva e un ETF a leva 2x. Abbiamo scelto ETF UCITS grandi e liquidi, acquistabili da Fineco:

| Indice | ETF senza leva (1x) | ETF a leva 2x |
|---|---|---|
| S&P 500 | iShares Core S&P 500 (CSSPX), IE00B5BMR087, spese 0,07%, circa 730 € a quota | Xtrackers S&P 500 2x Leveraged Daily Swap (XS2L), LU0411078552, spese 0,60%, circa 300 € |
| Nasdaq-100 | Xtrackers Nasdaq 100 (XNAS), IE00BMFKG444, spese 0,20%, circa 59 € | Amundi Nasdaq-100 Daily 2x Leveraged (LQQ), FR0010342592, spese 0,60%, circa 9,6 € |
| MSCI World | iShares Core MSCI World (SWDA), IE00B4L5Y983, spese 0,20%, circa 130 € | Amundi MSCI World 2x Leveraged (LWLD), FR0014010HV4, spese 0,60%, circa 5,5 € |

*Prezzi indicativi di dicembre 2026.*

Due note:

- **L'ETF 2x sull'MSCI World è molto recente**, è stato lanciato a settembre 2025 ed è quotato su Euronext Paris e su Xetra, non su Borsa Italiana. Prima del 2025 lo abbiamo simulato, come tutti gli altri, con il modello del capitolo 3.
- **Gli ETF a leva sono a replica sintetica**: ottengono la leva tramite contratti swap con una banca. Il rischio che la controparte non paghi è limitato dalle regole UCITS, ma esiste.

**La strategia 1,5x** si ottiene comprando **metà ETF senza leva e metà ETF 2x**, ribilanciati alla fine di ogni anno. **La strategia 2x** usa solo l'ETF 2x. Quando la media mobile dà il segnale di uscita si vende tutto.

## Come abbiamo simulato

Le regole sono quelle dei capitoli precedenti: l'ultimo giorno di borsa del mese si confronta l'indice di prezzo, in dollari, con la media dei suoi ultimi 10 prezzi di fine mese. Sopra la media si è investiti, sotto si è in liquidità. I rendimenti degli ETF vengono dal modello del capitolo 3, convertiti in euro con il cambio di fine mese (prima del 1999 con il marco tedesco).

Rispetto al capitolo 3 aggiungiamo cinque attriti:

- **Quote intere.** Si possono comprare solo quote intere: con 5.000 euro e un ETF da 730 euro se ne comprano 6, e il resto rimane fermo sul conto. Per renderlo realistico, all'inizio di ogni simulazione il prezzo di ogni ETF è riportato al suo prezzo attuale.
- **Commissioni**: quelle del Conto Fineco Trading, 0,19% del controvalore con un minimo di 2,95 euro e un massimo di 19 euro per ordine, sia in acquisto sia in vendita. Fineco offre periodicamente zero commissioni in acquisto su una selezione di ETF che cambia ogni mese; per prudenza non ne abbiamo tenuto conto.
- **Spread** tra prezzo di acquisto e di vendita: da 0,03% a 0,15% per operazione, più alto per gli ETF a leva e per il più piccolo, quello sull'MSCI World.
- **Imposta di bollo** dello 0,2% l'anno sul valore dei titoli.
- **Tasse**: il 26% su ogni plusvalenza realizzata, calcolata sul costo medio di carico come fa la banca in regime amministrato.

Sulle tasse c'è un dettaglio decisivo. In Italia **i guadagni sugli ETF sono redditi di capitale, le perdite sono redditi diversi**, e una minusvalenza da ETF si può compensare solo con plusvalenze da altri redditi diversi (azioni, obbligazioni, ETC, ETN, certificati, derivati), non con i guadagni di altri ETF. Lo abbiamo spiegato nell'articolo su [come recuperare le minusvalenze degli ETF](/posts/come-recuperare-minusvalenze-etf/). In questa strategia ogni uscita in perdita produce una minusvalenza che i guadagni successivi sugli stessi ETF non possono assorbire. Nella simulazione queste minusvalenze vanno perse.

Il buy and hold, invece, paga le tasse una volta sola: quando si vende alla fine del periodo.

La liquidità è in due scenari: **non remunerata**, come sul conto corrente, e **remunerata all'1% lordo**, tassato al 26%. Nei risultati che seguono usiamo il primo, più prudente. Il secondo aggiunge da 0 a 0,3 punti l'anno alle strategie con la media mobile, perché la liquidità c'è solo un quarto del tempo.

## Dal lordo al netto: dove finisce il rendimento

Partiamo dal periodo intero, da gennaio 1990 a giugno 2026, per vedere quanto pesa ogni attrito.

<figure>
  <img src="/charts/media-mobile-golden-cross-capitolo-4-fineco/01_da_lordo_a_netto.png" alt="Due grafici a barre per S&P 500 e MSCI World dal 1990, in euro, con il rendimento annuo di indice comprato e tenuto, media mobile 1,5x e media mobile 2x in quattro passaggi: prima di costi e tasse, dopo commissioni spread e bollo, dopo le quote intere, dopo le tasse. Sull'S&P 500 la media 2x passa da 16,1% a 11,1%, l'indice da 11,1% a 9,8%. Sull'MSCI World la media 2x passa da 12,5% a 8,3%, l'indice da 7,9% a 7,0%." />
  <figcaption>Commissioni, spread e bollo tolgono pochi decimi. Le quote intere pesano solo con ETF dalla quota cara. Le tasse sono il gradino più alto, e colpiscono molto più le strategie con la media mobile.</figcaption>
</figure>

| Dal 1990 a giugno 2026 (EUR) | Prima di costi e tasse | Dopo costi e quote intere | Dopo le tasse | Costo delle tasse |
|---|---|---|---|---|
| **S&P 500**, indice buy and hold | 11,1% | 10,7% | **9,8%** | 0,9 punti |
| Media 10 mesi 1,5x | 13,9% | 12,3% | **8,5%** | 3,8 punti |
| Media 10 mesi 2x | 16,1% | 15,2% | **11,1%** | 4,2 punti |
| **Nasdaq-100**, indice buy and hold | 15,5% | 15,4% | **14,5%** | 1,0 punti |
| Media 10 mesi 1,5x | 19,6% | 19,1% | **14,3%** | 4,8 punti |
| Media 10 mesi 2x | 22,9% | 22,4% | **16,9%** | 5,4 punti |
| **MSCI World**, indice buy and hold | 7,9% | 7,8% | **7,0%** | 0,8 punti |
| Media 10 mesi 1,5x | 10,7% | 10,1% | **6,9%** | 3,1 punti |
| Media 10 mesi 2x | 12,5% | 11,9% | **8,3%** | 3,6 punti |

Tre osservazioni.

**I costi di negoziazione sono il problema minore.** Commissioni, spread e bollo tolgono pochi decimi di punto. La media 2x fa una cinquantina di ordini in 36 anni: con il minimo di 2,95 euro e il massimo di 19 euro, le commissioni contano poco.

**Le quote intere contano solo con ETF dalla quota cara.** Con l'ETF S&P 500 da 730 euro, nella strategia 1,5x metà del capitale (2.500 euro) compra 3 quote e lascia circa 300 euro fermi a ogni ingresso: costa 1,2 punti l'anno. Con gli ETF sull'MSCI World e sul Nasdaq-100 l'effetto è di pochi centesimi. **Chi applica la strategia con poco capitale dovrebbe scegliere ETF con un prezzo per quota basso.**

**Le tasse cambiano la classifica.** Il buy and hold perde meno di un punto, perché paga il 26% una volta sola dopo 36 anni e nel frattempo quei soldi continuano a rendere. La media mobile paga il 26% sui guadagni a ogni uscita dal mercato, circa ogni anno e mezzo, e perde le minusvalenze delle uscite sbagliate. Sull'S&P 500 la strategia 1,5x, che prima delle tasse rendeva 2,8 punti più dell'indice, dopo le tasse rende 1,3 punti in meno. La strategia 2x resta davanti, ma di 1,3 punti invece di 5.

| Dal 1990 a giugno 2026 (EUR, netto) | 5.000 € diventano | Perdita massima |
|---|---|---|
| **S&P 500**: indice / media 1,5x / media 2x | 150.000 € / 97.000 € / 228.000 € | -61% / -38% / -45% |
| **Nasdaq-100** | 683.000 € / 644.000 € / 1,48 milioni € | -82% / -56% / -69% |
| **MSCI World** | 58.600 € / 57.400 € / 90.700 € | -58% / -36% / -47% |

## Il cambio ha aiutato la strategia

Prima di passare ai periodi di 10 anni, un risultato che non ci aspettavamo. Prima di costi e tasse, la media mobile 2x sull'S&P 500 rende in euro il 16,1% l'anno, quasi 2 punti più che in dollari, mentre l'indice comprato e tenuto rende in euro circa quanto in dollari. Il motivo è nel cambio.

<figure>
  <img src="/charts/media-mobile-golden-cross-capitolo-4-fineco/05_dollaro_e_segnale.png" alt="Grafico a barre della variazione cumulata del dollaro contro l'euro per decennio, separata tra mesi in cui la media mobile sull'S&P 500 è investita e mesi in cui è in liquidità. Nei mesi investiti il dollaro guadagna 44% negli anni '90, perde 13% nel 2000-2009, guadagna 37% nel 2010-2019 e 8% nel 2020-2026; nei mesi in liquidità perde in tutti i decenni: 20%, 19%, 7% e 9%." />
  <figcaption>In ogni decennio dal 1990 il dollaro si è indebolito contro l'euro nei mesi in cui la media mobile era fuori dal mercato americano.</figcaption>
</figure>

In tutti i decenni dal 1990 il dollaro ha perso valore contro l'euro proprio nei mesi in cui la regola era in liquidità, cioè nelle fasi ribassiste della borsa americana. Chi era fuori dal mercato evitava due perdite insieme: quella della borsa e quella del dollaro, è un effetto reale nei dati, ma non c'è una ragione solida per contare che si ripeta: nel 2008, per esempio, il dollaro si è rafforzato nel pieno del crollo. Lo segnaliamo come un aiuto che la strategia ha avuto in passato, non come un vantaggio garantito.

## Su 10 anni: il risultato che conta

Trentasei anni di interesse composto esagerano il peso del rinvio delle tasse: pochi investono per un periodo così lungo senza mai vendere. Come in tutte le nostre analisi, guardiamo allora cosa avrebbe ottenuto chi avesse investito 5.000 euro per 10 anni, partendo in momenti diversi: **106 periodi**, con inizio ogni tre mesi da gennaio 1990 ad aprile 2016. Alla fine di ogni periodo si vende tutto e si pagano le tasse, anche nel comprare e tenere.

### S&P 500

<figure>
  <img src="/charts/media-mobile-golden-cross-capitolo-4-fineco/02_sp500_finestre_10_anni_netto.png" alt="Grafico del rendimento annuo netto in euro di ogni periodo di 10 anni dell'S&P 500, in base all'anno di inizio dal 1990 al 2016, per indice comprato e tenuto, media mobile 1,5x e media mobile 2x. L'indice scende fino a -4% per i periodi iniziati nel 1999-2001; le due medie mobili restano sempre sopra il 2%. Nei periodi iniziati dal 2010 l'indice supera la media 1,5x e spesso la media 2x." />
  <figcaption>Per chi ha iniziato tra il 1992 e il 2009 la strategia ha fatto molto meglio dell'indice. Per chi ha iniziato dopo il 2010 l'indice comprato e tenuto è stato quasi sempre la scelta migliore.</figcaption>
</figure>

| S&P 500, 10 anni, netto (EUR) | Indice buy and hold | Media 10 mesi 1,5x | Media 10 mesi 2x |
|---|---|---|---|
| Rendimento annuo mediano | 7,7% | 9,6% | **12,6%** |
| Il 10% dei periodi peggiori sotto | -1,6% | 4,8% | 6,5% |
| Periodo peggiore | -4,4% (inizio ottobre 2000) | +2,6% | **+3,1%** |
| Periodo migliore | 19,7% | 15,7% | 19,9% |
| Periodi in perdita | 15% | 0% | **0%** |
| Perdita massima mediana | -42% | -26% | -36% |
| 5.000 € diventano (mediana) | 10.500 € | 12.500 € | **16.400 €** |
| 5.000 € diventano (periodo peggiore) | 3.200 € | 6.500 € | **6.800 €** |
| Periodi in cui batte l'indice | | 66% | **79%** |
| ...tra quelli iniziati dal 2010 | | 4% | 31% |

### MSCI World

<figure>
  <img src="/charts/media-mobile-golden-cross-capitolo-4-fineco/03_msci_world_finestre_10_anni_netto.png" alt="Grafico del rendimento annuo netto in euro di ogni periodo di 10 anni dell'MSCI World, in base all'anno di inizio dal 1990 al 2016, per indice comprato e tenuto, media mobile 1,5x e media mobile 2x. L'indice scende fino a -4% per i periodi iniziati nel 1999-2001; le due medie mobili restano sempre tra il 5% e il 13%." />
  <figcaption>Sull'MSCI World la strategia è stata più regolare: nessun periodo sotto il 5% l'anno con la media 2x, contro il -4% dell'indice nel caso peggiore.</figcaption>
</figure>

| MSCI World, 10 anni, netto (EUR) | Indice buy and hold | Media 10 mesi 1,5x | Media 10 mesi 2x |
|---|---|---|---|
| Rendimento annuo mediano | 5,7% | 8,3% | **10,0%** |
| Il 10% dei periodi peggiori sotto | -0,9% | 6,2% | 7,7% |
| Periodo peggiore | -4,2% (inizio aprile 1999) | +5,0% | **+5,7%** |
| Periodo migliore | 14,1% | 11,1% | 13,4% |
| Periodi in perdita | 14% | 0% | **0%** |
| Perdita massima mediana | -49% | -25% | -32% |
| 5.000 € diventano (mediana) | 8.700 € | 11.100 € | **12.900 €** |
| 5.000 € diventano (periodo peggiore) | 3.300 € | 8.100 € | **8.700 €** |
| Periodi in cui batte l'indice | | 62% | **80%** |
| ...tra quelli iniziati dal 2010 | | 4% | 54% |

### Nasdaq-100

| Nasdaq-100, 10 anni, netto (EUR) | Indice buy and hold | Media 10 mesi 1,5x | Media 10 mesi 2x |
|---|---|---|---|
| Rendimento annuo mediano | 11,6% | 13,7% | **16,9%** |
| Il 10% dei periodi peggiori sotto | -1,0% | 2,2% | 2,1% |
| Periodo peggiore | -9,7% (inizio gennaio 2000) | -1,2% | -2,8% |
| Periodo migliore | 36,5% | 32,2% | 38,3% |
| Periodi in perdita | 12% | 2% | 2% |
| Perdita massima mediana | -44% | -41% | **-51%** |
| 5.000 € diventano (mediana) | 15.000 € | 18.000 € | **23.800 €** |
| 5.000 € diventano (periodo peggiore) | 1.800 € | 4.400 € | 3.800 € |
| Periodi in cui batte l'indice | | 44% | 67% |
| ...tra quelli iniziati dal 2010 | | 8% | 73% |

### Tutto in un grafico

<figure>
  <img src="/charts/media-mobile-golden-cross-capitolo-4-fineco/04_capitale_dopo_10_anni.png" alt="Tre grafici con il capitale finale netto dopo 10 anni partendo da 5.000 euro, per S&P 500, Nasdaq-100 e MSCI World, con indice tenuto, media 1,5x e media 2x. Per ciascuno sono indicati il periodo peggiore, l'80% centrale dei periodi e la mediana. Le mediane della media 2x sono 16.400, 23.800 e 12.900 euro, contro 10.500, 15.000 e 8.700 dell'indice. Il caso peggiore dell'indice scende sotto i 5.000 euro in tutti e tre i mercati; quello della media 2x solo sul Nasdaq-100." />
  <figcaption>Su S&P 500 e MSCI World la media 2x ha spostato in alto l'intera distribuzione: mediana più alta e nessun periodo sotto il capitale iniziale. Sul Nasdaq-100 ha alzato la mediana, ma con oscillazioni più ampie.</figcaption>
</figure>

### Come leggere i periodi di 10 anni

**Sull'S&P 500 e sull'MSCI World la media 2x è stata la scelta migliore anche dopo le tasse.** In 8 periodi su 10 ha fatto meglio dell'indice comprato e tenuto, con un vantaggio mediano di 6,6 punti l'anno sull'S&P 500 e di 4,7 sull'MSCI World. Soprattutto, non ha mai chiuso 10 anni in perdita. Chi avesse comprato l'MSCI World ad aprile 1999 e lo avesse tenuto per 10 anni sarebbe sceso da 5.000 a 3.300 euro; con la media 2x sarebbe arrivato a 9.700. Sull'S&P 500, partendo a ottobre 2000, 3.200 euro contro 9.100.

**Il vantaggio però dipende dai grandi crolli.** I periodi migliori per la strategia sono quelli che contengono il 2000-2002 o il 2008. Nei periodi iniziati dal 2010, senza un grande mercato ribassista prolungato, la media 2x ha battuto l'S&P 500 meno di una volta su tre, e la 1,5x quasi mai. Sull'MSCI World è andata un po' meglio, in un caso su due. Chi avesse iniziato nel 2015 con la media 2x sull'S&P 500 avrebbe ottenuto 1,5-2,5 punti l'anno meno dell'indice; con la media 1,5x quasi 5 punti meno.

**Sul Nasdaq-100 il quadro è diverso.** La mediana è più alta, ma la perdita massima mediana della media 2x (-51%) è peggiore di quella dell'indice (-44%), e la media 1,5x batte l'indice in meno della metà dei periodi. È il mercato più volatile: la leva amplifica le oscillazioni più di quanto la regola riesca a contenerle. Curiosamente, la media 2x sul Nasdaq-100 ha fatto bene anche nei periodi iniziati dal 2010 (73%), grazie al forte rialzo del settore tecnologico.

**La media 1,5x, fatta con metà ETF 1x e metà ETF 2x, delude.** Rispetto alla 2x paga il doppio degli ordini, le tasse sui ribilanciamenti di fine anno e, sull'S&P 500, l'attrito delle quote intere dell'ETF da 730 euro. Su 10 anni ha un rischio minore, con perdite massime mediane di 25-26 punti su S&P 500 e MSCI World, ma batte l'indice solo in due periodi su tre.

## La strategia in pratica

Per chi volesse applicarla, ecco come funziona nella pratica:

1. **Una volta al mese**, dopo la chiusura dell'ultimo giorno di borsa, si guarda il prezzo dell'indice (S&P 500 o MSCI World, in dollari) e lo si confronta con la media degli ultimi 10 prezzi di fine mese. Nel capitolo 5 pubblicheremo questo segnale ogni mese in una pagina del Lab, per tutti e 3 gli indici.
2. **Se cambia il segnale**, il primo giorno di borsa del mese successivo si compra o si vende tutto l'ETF 2x. Altrimenti non si fa nulla.
3. **Le uscite sono in media 0,7 all'anno**, quindi un'operazione di vendita e una di acquisto ogni anno e mezzo circa. Gli ordini totali sono una cinquantina in 36 anni.
4. **Ogni vendita in guadagno paga subito il 26%**, ogni vendita in perdita genera una minusvalenza che resta nello zainetto fiscale per quattro anni e che i guadagni sugli ETF non possono usare. Recuperarle con strumenti che producono redditi diversi, come spiegato nell'articolo su [come recuperare le minusvalenze degli ETF](/posts/come-recuperare-minusvalenze-etf/), varrebbe fino a circa un punto di rendimento l'anno.

Alcune avvertenze pratiche:

- **Gli ETF a leva sono prodotti complessi.** La banca può chiedere di confermare di aver compreso i rischi prima di permetterne l'acquisto.
- **Il segnale arriva in ritardo nei crolli rapidi.** Nel marzo 2020 o nell'ottobre 1987 la regola era ancora investita, e con la leva 2x il danno raddoppia.
- **Il conto corrente con più di 5.000 euro di giacenza media paga 34,20 euro di bollo l'anno**, un costo che non abbiamo incluso.

## Cosa ci portiamo al capitolo 5

Le tasse italiane tolgono alla strategia buona parte del vantaggio visto nei capitoli precedenti. Su un orizzonte molto lungo il rinvio delle tasse del buy and hold vale quasi quanto la protezione dai crolli. Su 10 anni, però, la **media mobile a 10 mesi con ETF 2x** è rimasta la scelta migliore su S&P 500 e MSCI World: rendimento mediano più alto di 4,7-6,6 punti l'anno rispetto all'indice, nessun periodo in perdita, perdite massime più contenute.

Il prezzo è quello che abbiamo visto in tutta la collana: la strategia **ha bisogno di grandi mercati ribassisti** per esprimere il suo vantaggio, e in un decennio senza crolli prolungati, come quello iniziato nel 2010, fa peggio dell'indice. Chi la sceglie scommette che nei prossimi dieci anni ci sarà almeno un crollo come quelli del 2000 o del 2008.

Se il vostro broker di fiducia vi offre una buona remunerazione sul saldo (> dell'1%) il vantaggio della strategia si amplifica di molto.

Nel capitolo 5 tiriamo le conclusioni di tutta la collana e presentiamo la pagina del Lab dove pubblicheremo ogni mese il segnale della media mobile a 10 mesi su S&P 500, Nasdaq-100 e MSCI World.

*Questo articolo ha scopo informativo e non costituisce consulenza finanziaria o fiscale. Le simulazioni si basano su dati storici e su ETF simulati prima della loro quotazione: i risultati passati non garantiscono quelli futuri.*

## Fonti

- ETF: schede di Borsa Italiana e justETF per [Xtrackers S&P 500 2x Leveraged](https://www.justetf.com/en/etf-profile.html?isin=LU0411078552), [Amundi MSCI World (2x) Leveraged](https://www.justetf.com/en/etf-profile.html?isin=FR0014010HV4), [iShares Core S&P 500](https://www.borsaitaliana.it/borsa/etf/dettaglio.html?isin=IE00B5BMR087), [iShares Core MSCI World](https://www.borsaitaliana.it/borsa/etf/scheda/IE00B4L5Y983.html), [Xtrackers Nasdaq 100](https://www.borsaitaliana.it/borsa/etf/scheda/IE00BMFKG444.html).
- Commissioni Fineco: [Fineco, commissioni](https://it.finecobank.com/trading/commissioni/) e [justETF, confronto Trade Republic e Fineco](https://www.justetf.com/it/academy/trade-republic-vs-fineco.html).
- Tassazione delle minusvalenze: [SmartMoneyLab, come recuperare le minusvalenze degli ETF](/posts/come-recuperare-minusvalenze-etf/).
- Cambi: Federal Reserve Bank of St. Louis, [FRED](https://fred.stlouisfed.org/) (dollaro/euro dal 1999, dollaro/marco prima).
- Indici: Yahoo Finance, S&P Dow Jones Indices, MSCI.
