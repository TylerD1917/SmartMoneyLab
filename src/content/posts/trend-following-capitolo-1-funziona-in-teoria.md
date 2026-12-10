---
category: "strategie"
title: "Trend following, capitolo 1: funziona davvero? Cosa dicono un secolo di dati e la ricerca accademica"
description: "Cos'è il trend following, cosa dice la ricerca accademica (a favore e contro), perché dopo il 2010 ha reso meno e quali fondi ed ETF lo applicano. Primo capitolo della collana."
pubDate: 2026-12-08
tags: ["trend-following", "time-series-momentum", "managed-futures", "cta", "ricerca-accademica", "etf", "diversificazione"]
author: "SmartMoneyLab"
series: "trend-following"
seriesOrder: 1
faq:
  - q: "Che cos'è il trend following?"
    a: "È una strategia che compra i mercati saliti negli ultimi mesi e vende allo scoperto quelli scesi, su decine di mercati diversi: indici azionari, titoli di Stato, valute e materie prime. Nella letteratura accademica si chiama time series momentum: ogni mercato viene confrontato con il proprio passato, non con gli altri."
  - q: "Il trend following funziona davvero?"
    a: "La ricerca accademica documenta rendimenti positivi su oltre un secolo di dati e su quasi tutti i mercati, con un comportamento particolarmente buono nelle grandi crisi azionarie. Due studi critici sostengono però che gran parte del risultato dipenda dal modo in cui le posizioni vengono dimensionate e che la capacità di prevedere il singolo mercato sia debole. Dal 2010 i rendimenti sono stati molto più bassi della media storica."
  - q: "Perché il trend following ha reso poco dopo il 2010?"
    a: "Secondo uno studio di AQR la causa principale è stata la mancanza di grandi movimenti di mercato, non un peggioramento della strategia. Un altro studio attribuisce il calo all'aumento dei punti di svolta, cioè dei cambi di direzione improvvisi, nella lunga fase di espansione dopo la crisi del 2008."
  - q: "Esistono ETF di trend following acquistabili in Europa?"
    a: "Sì, ma da poco. Dopo la chiusura del fondo di JP Morgan nel 2020, il primo ETF UCITS di questo tipo è stato l'iMGP DBi Managed Futures, quotato a marzo 2025 con un costo dello 0,75% annuo. Nel 2026 sono arrivati altri prodotti, tra cui uno di Man Group. Negli Stati Uniti esistono ETF e fondi comuni con storia più lunga."
---

## In breve

Il **trend following** è una delle strategie quantitative più antiche e più studiate: si compra ciò che sta salendo, si vende allo scoperto ciò che sta scendendo, su decine di mercati diversi. In Italia se ne parla quasi solo nei corsi di trading, raramente con i dati alla mano. Questa collana prova a colmare il vuoto: in cinque capitoli verifichiamo se funziona in teoria, costruiamo un nostro modello e lo testiamo, misuriamo cosa serve per applicarlo davvero e se un risparmiatore italiano può replicarlo. Questo primo capitolo è il punto di partenza: cosa dice la ricerca. Cinque punti:

1. **Il fenomeno è documentato su oltre un secolo e su quasi tutti i mercati.** Gli studi più citati lo trovano su 58 future negli ultimi decenni e su 67 mercati dal 1880, con risultati positivi in ogni decennio.
2. **Il suo pregio principale è la diversificazione.** La strategia ha fatto bene in otto delle dieci peggiori crisi di un portafoglio 60/40, perché i grandi ribassi di solito si sviluppano in mesi, non in giorni, e lasciano il tempo di girarsi short.
3. **Le critiche sono serie.** Secondo alcuni ricercatori gran parte del risultato dipende dal modo in cui le posizioni vengono dimensionate, e la capacità di prevedere il singolo mercato è statisticamente debole.
4. **Dal 2010 i rendimenti sono stati molto più bassi della media storica.** La spiegazione più accreditata è la mancanza di grandi movimenti e l'aumento dei cambi di direzione improvvisi, non un "esaurimento" della strategia.
5. **Per investirci esistono fondi ed ETF**, molti americani e, da marzo 2025, anche alcuni UCITS acquistabili in Europa.

## Che cos'è il trend following

L'idea è antica. All'inizio dell'Ottocento l'economista David Ricardo raccomandava di "tagliare le perdite e lasciar correre i profitti", e un secolo dopo il più grande investitore della prima metà del novecento, lo speculatore morto suicida Jesse Livermore, sosteneva che i soldi veri non si fanno sulle oscillazioni dei singoli titoli ma capendo la tendenza dell'intero mercato. Entrambe le citazioni aprono uno degli studi più citati sul tema, quello di [Hurst, Ooi e Pedersen](https://www.aqr.com/Insights/Research/Journal-Article/A-Century-of-Evidence-on-Trend-Following-Investing).

Nella versione moderna e quantitativa, la regola è questa: per ogni mercato si guarda il rendimento degli ultimi mesi. Se è positivo si va **long** (si scommette che continui a salire), se è negativo si va **short** (si scommette che continui a scendere). La regola si applica a decine di mercati contemporaneamente: indici azionari, titoli di Stato, valute, materie prime. Le posizioni si aprono di solito con **contratti future**, che permettono di andare long e short con la stessa facilità e di controllare esposizioni ampie versando solo un margine. Come funziona questo meccanismo, e cosa comporta, lo vedremo nel dettaglio nel capitolo 3.

Nella letteratura accademica la strategia si chiama **time series momentum**: ogni mercato viene confrontato con il proprio passato. È diversa dal **momentum relativo** (cross-sectional), che invece confronta i mercati tra loro e compra i migliori. Con il momentum relativo si può essere long anche su un mercato che scende, purché scenda meno degli altri; con il time series momentum no.

I gestori professionali che applicano questa strategia si chiamano **CTA** (commodity trading advisor) e i loro fondi **managed futures**. Nati intorno agli anni Settanta, hanno attirato l'attenzione del grande pubblico  dopo il 2008, quando molti di questi fondi hanno guadagnato bene mentre le borse crollavano.

## Cosa dice la ricerca a favore

### Il fenomeno esiste su quasi tutti i mercati

Il lavoro di riferimento è [Time Series Momentum](https://papers.ssrn.com/abstract=2089463) di Moskowitz, Ooi e Pedersen, pubblicato nel 2012 sul *Journal of Financial Economics*. Gli autori trovano un effetto significativo su **ciascuno dei 58 future** che analizzano, tra indici azionari, valute, materie prime e titoli di Stato. I rendimenti tendono a persistere da 1 a 12 mesi e si invertono in parte su orizzonti più lunghi. Un portafoglio diversificato su tutti i mercati produce rendimenti anomali elevati, è poco esposto ai fattori di rischio tradizionali e dà il meglio nei mercati estremi.

### Un secolo di dati

Il dubbio ovvio è che si tratti di una fortuna degli ultimi decenni. [Hurst, Ooi e Pedersen](https://www.aqr.com/Insights/Research/Journal-Article/A-Century-of-Evidence-on-Trend-Following-Investing) (*Journal of Portfolio Management*, 2017) ricostruiscono la strategia dal **1880** su **67 mercati**: 29 materie prime, 11 indici azionari, 15 mercati obbligazionari e 12 coppie di valute. Il segnale è una media di tre orizzonti (1, 3 e 12 mesi) e ogni posizione è dimensionata in base alla volatilità del mercato. Il risultato: rendimenti positivi in ogni decennio, attraverso la Grande Depressione, guerre mondiali, inflazione e deflazione.

Ancora più lungo è lo studio di [Lempérière e coautori](https://econpapers.repec.org/RePEc:rsk:journ6:2349968) del fondo CFM, intitolato *Two centuries of trend following*, che arriva a due secoli di dati. Due risultati sono utili per noi. Il primo è un effetto di **saturazione**: oltre una certa soglia, un trend più forte non rende proporzionalmente di più. Il secondo riguarda il periodo recente: i **trend lunghi non mostrano segni di indebolimento**, mentre quelli brevi sì.

### La "protezione nelle crisi"

Il pregio più citato della strategia è il comportamento nei momenti peggiori. Hurst, Ooi e Pedersen mostrano che il trend following ha guadagnato in **8 delle 10 peggiori crisi** di un portafoglio 60/40 dell'ultimo secolo. Il motivo è abbastanza intuitivo: i grandi bear market di solito si sviluppano in diversi mesi, non in pochi giorni. Il trend follower ha il tempo di accorgersi del ribasso, girarsi short e guadagnare sulla parte successiva della discesa.

Empiricamente di è soliti dire che i rendimenti della strategia sono migliori quando l'azionario fa movimenti estremi, in entrambe le direzioni, e peggiori quando il mercato si muove poco. Il caso opposto, il crollo improvviso seguito da un rimbalzo immediato, è lo scenario peggiore possibile: il trend follower entra short tardi ed esce tardi. Nella nostra ricerca abbiamo trovato decine di regole di trend: rendimento passato, incrocio di medie mobili, breakout dei massimi, filtri statistici. [Levine e Pedersen](https://doi.org/10.2469/faj.v72.n3.3) (*Financial Analysts Journal*, 2016) dimostrano che nelle loro forme generali sono **rappresentazioni equivalenti** dello stesso fenomeno. Le differenze vere stanno nell'orizzonte temporale e nell'esecuzione: costi di transazione, dimensionamento delle posizioni, diversificazione, gestione del rischio. Insomma, tralasciando la fuffa dei "sistemi segreti" venduti nei corsi dai traderini di Dubai, esiste una dimensione studiata, istituzionale e scientificamente documentata di questa strategia che non dipende dal metodo prescelto per identificare il trend in atto.

## Le critiche

Siccome siamo un blog serio - e siccome lo studio serve anche a me per capire se ha senso investirci o no! - diamo spazio anche agli studi che ridimensionano la strategia. Due sono particolarmente importanti.

**Il ruolo del dimensionamento.** [Kim, Tse e Wald](https://econpapers.repec.org/RePEc:eee:finmar:v:30:y:2016:i:c:p:103-124) (*Journal of Financial Markets*, 2016) rifanno i conti di Moskowitz, Ooi e Pedersen e sostengono che gran parte del risultato venga dal dimensionare le posizioni in base alla volatilità, non dal segnale di trend in sé. Senza quel dimensionamento, il trend following e un semplice buy & hold avrebbero rendimenti cumulati simili. In pratica: una parte del merito andrebbe al modo in cui si costruisce il portafoglio, non alla capacità di seguire le tendenze.

**La prevedibilità statistica.** [Huang, Li, Wang e Zhou](https://doi.org/10.1016/j.jfineco.2019.08.004) (*Journal of Financial Economics*, 2020) analizzano i mercati uno per uno e trovano poca evidenza che il rendimento degli ultimi 12 mesi preveda quello del mese successivo. Secondo gli autori, la statistica che nello studio originale sembrava forte non è affidabile una volta corretta per alcune distorsioni tecniche. La strategia resta redditizia, ma quasi quanto una che usa solo la media storica di ciascun mercato, senza alcuna capacità predittiva.

Nessuna delle due critiche dice che la strategia non guadagni. Dicono che il "perché" è meno chiaro di quanto sembri, è una distinzione importante: nel capitolo 2 la useremo per capire quale parte del risultato del nostro modello viene dal segnale e quale dal dimensionamento.

## Perché dovrebbe funzionare

Le spiegazioni proposte in letteratura sono di due tipi.

- **Comportamentali.** Gli investitori reagiscono con ritardo alle notizie (sottoreazione), poi inseguono i movimenti già avvenuti e li prolungano oltre il dovuto (sovrareazione). Questa è la spiegazione preferita da Moskowitz, Ooi e Pedersen, coerente con la persistenza fino a 12 mesi e l'inversione successiva.
- **Strutturali.** Alcuni operatori comprano o vendono per motivi diversi dal prezzo: banche centrali che intervengono gradualmente su tassi e cambi, aziende che coprono il rischio sulle materie prime, fondi che ribilanciano. Il loro operare graduale può allungare i movimenti e creare tendenze.

In entrambi i casi, la strategia guadagna finché questi comportamenti esistono e finché i mercati si muovono abbastanza da creare tendenze sfruttabili.

## Perché dopo il 2010 ha reso meno (bella domanda)

Dopo il 2008 il trend following ha attraversato un lungo periodo deludente. Due studi lo spiegano in modo complementare.

[Babu e coautori](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3487134), ricercatori di AQR (*Journal of Portfolio Management*, 2020), scompongono i risultati degli ultimi 140 anni e concludono che **l'efficacia della strategia non è cambiata**: quando ci sono stati grandi movimenti, il trend following ha continuato a sfruttarli. Il problema del periodo 2010-2018 è che i movimenti di mercato sono stati **più contenuti del solito**. Detto in modo semplice: senza tendenze non c'è niente da seguire.

[Garg e coautori](https://people.duke.edu/~charvey/Research/Published_Papers/P167_Breaking_bad_trends.pdf), tra cui Campbell Harvey della Duke University, guardano lo stesso fenomeno da un altro lato: nella lunga espansione dopo il 2008 sono aumentati i **punti di svolta**, cioè i cambi di direzione improvvisi. A ogni svolta il trend follower si trova posizionato nel verso sbagliato, perché il suo segnale riflette ancora la tendenza precedente.

Il 2022, con il rialzo dei tassi più rapido da decenni, ha mostrato l'altra faccia: molti fondi trend following hanno fatto uno degli anni migliori della loro storia mentre azioni e obbligazioni scendevano insieme. Nel capitolo 5 vedremo i numeri.

## Come si investe oggi nel trend following

Chi non vuole costruirsi una strategia da solo (quello che proveremo a simulare noi pazzi) può comprare un fondo che la applica. I prodotti si dividono in tre gruppi (e nessuno ci ha pagato per essere qui).

**ETF americani.** Gli Stati Uniti hanno la gamma più ampia. Il più grande è l'iMGP DBi Managed Futures Strategy ETF (DBMF), nato nel 2019, che [secondo ETF Stream](https://www.etfstream.com/news/dbi-launches-managed-futures-etf-in-europe) è diventato il più grande ETF managed futures al mondo. Ci sono poi KMLM (KFA Mount Lucas, che replica un indice di trend), CTA (Simplify), WTMF (WisdomTree) e FMF (First Trust). Esistono anche fondi comuni con storia più lunga, come AQR Managed Futures (AQMIX), AlphaSimplex Managed Futures (ASFYX) e PIMCO TRENDS (PQTIX). Per un investitore italiano questi prodotti non sono in genere acquistabili, perché non rispettano le regole europee per i fondi destinati al pubblico.

**Fondi UCITS europei.** Diverse case offrono fondi trend following UCITS, tra cui [AQR, Winton, Man AHL, Pimco e Deka](https://www.hedgeweek.com/europes-first-managed-futures-hedge-fund-etf-launches/). Sono fondi comuni tradizionali, spesso con costi più alti e minimi di investimento variabili.

**ETF UCITS.** La novità degli ultimi due anni. [ETF Stream](https://www.etfstream.com/news/dbi-launches-managed-futures-etf-in-europe) ricorda che dopo la chiusura del fondo di JP Morgan nel 2020 in Europa non c'era più nessun ETF managed futures. Il primo a tornare è stato l'**iMGP DBi Managed Futures Fund UCITS ETF**, [lanciato il 7 marzo 2025](https://www.justetf.com/en-it/etf-profile.html?isin=LU2951555585) con un costo dello 0,75% annuo. Da [maggio 2026](https://www.justetf.com/en/etf-profile.html?isin=LU3359622902) esiste anche una classe in euro con copertura del cambio. Un dettaglio importante: DBMF non applica direttamente un sistema di trend, ma cerca di [replicare il rendimento, prima dei costi, di un gruppo rappresentativo dei principali hedge fund managed futures](https://www.cashmarket.deutsche-boerse.com/cash-en/Stay-Informed/newsroom/press-releases/Deutsche-B-rse-Welcomes-iM-Global-Partner-as-New-ETF-Issuer-4934364). Altri prodotti sono arrivati dopo: [BNP Paribas Asset Management e Mandatum](https://www.etfstream.com/news/mandatum-launches-managed-futures-etf-via-waystone) hanno lanciato fondi simili, e a novembre 2026 Man Group ha quotato il Man Active Trend Enhanced UCITS ETF, che combina l'MSCI World con una componente di trend following, a un costo dello 0,95%.

Prima di comprare qualsiasi di questi prodotti va verificato che sia effettivamente negoziabile presso il proprio intermediario e su quale borsa. I costi, la storia breve dei prodotti europei e la grande differenza di risultati tra un fondo e l'altro sono temi che riprenderemo nel capitolo 5, confrontando i loro rendimenti con quelli del nostro modello.

## Cosa vedremo nei prossimi capitoli

1. **Capitolo 1, funziona in teoria?** Questo articolo.
2. **Capitolo 2, la nostra analisi quantitativa.** Costruiamo un modello di trend following seguendo la letteratura, su 25 mercati dal 1976, e ne analizziamo i risultati: rendimento, rischio, correlazione con l'azionario, comportamento nelle crisi e nel periodo recente.
3. **Capitolo 3, come si applica in concreto?** Come si costruisce davvero un portafoglio di trend following con i future e quanto capitale serve per farlo.
4. **Capitolo 4, si può fare in casa?** Proviamo a replicare il sistema con i certificati a leva disponibili per un risparmiatore italiano su una piattaforma diffusa come Fineco.
5. **Capitolo 5, cosa porto a casa.** Il confronto tra il nostro modello e i fondi e gli ETF reali, e il ruolo che il trend following può avere in un portafoglio.

## Fonti

- Moskowitz, T., Ooi, Y. H., Pedersen, L. H. (2012), *Time Series Momentum*, Journal of Financial Economics. [SSRN](https://papers.ssrn.com/abstract=2089463)
- Hurst, B., Ooi, Y. H., Pedersen, L. H. (2017), *A Century of Evidence on Trend-Following Investing*, Journal of Portfolio Management. [AQR](https://www.aqr.com/Insights/Research/Journal-Article/A-Century-of-Evidence-on-Trend-Following-Investing)
- Lempérière, Y., Deremble, C., Seager, P., Potters, M., Bouchaud, J.-P. (2014), *Two centuries of trend following*, Journal of Investment Strategies. [EconPapers](https://econpapers.repec.org/RePEc:rsk:journ6:2349968)
- Levine, A., Pedersen, L. H. (2016), *Which Trend Is Your Friend?*, Financial Analysts Journal. [DOI](https://doi.org/10.2469/faj.v72.n3.3)
- Kim, A. Y., Tse, Y., Wald, J. K. (2016), *Time series momentum and volatility scaling*, Journal of Financial Markets. [EconPapers](https://econpapers.repec.org/RePEc:eee:finmar:v:30:y:2016:i:c:p:103-124)
- Huang, D., Li, J., Wang, L., Zhou, G. (2020), *Time series momentum: Is it there?*, Journal of Financial Economics. [DOI](https://doi.org/10.1016/j.jfineco.2019.08.004)
- Babu, A., Hoffman, B., Levine, A., Ooi, Y. H., Schroeder, S., Stamelos, E. (2020), *You Can't Always Trend When You Want*, Journal of Portfolio Management. [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3487134)
- Garg, A., Goulding, C. L., Harvey, C. R., Mazzoleni, M. G. (2021), *Breaking Bad Trends*, Financial Analysts Journal. [PDF](https://people.duke.edu/~charvey/Research/Published_Papers/P167_Breaking_bad_trends.pdf)
