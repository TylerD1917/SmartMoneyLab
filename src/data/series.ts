/**
 * Registry delle "serie" trasversali del blog. Una serie e' un insieme di
 * articoli che seguono lo stesso format ricorrente. Ogni post puo' opzionalmente
 * dichiarare nel frontmatter `series: "<slug>"` e `seriesOrder: <n>` per
 * comparire nella pagina indice della serie e mostrare un badge.
 */

/** Intestazione di blocco nella pagina-percorso: compare sopra l'episodio
 *  il cui seriesOrder coincide con `da`. Serve alle serie lunghe, dove un
 *  elenco piatto di tredici titoli non fa vedere la struttura. */
export interface SeriesBlock {
  da: number;
  titolo: string;
}

export interface SeriesMeta {
  slug: string;
  title: string;
  shortLabel: string; // versione abbreviata per il badge inline
  description: string;
  blocks?: SeriesBlock[];
}

export const SERIES: Record<string, SeriesMeta> = {
  "le-basi": {
    slug: "le-basi",
    title: "Le basi: tredici episodi per partire da zero",
    shortLabel: "Le basi",
    description:
      "Tredici episodi in quattro blocchi: perche' investire e con quali " +
      "soldi, dove si puo' mettere il denaro, gli strumenti e quanto " +
      "costano, come si leggono i numeri. Vanno letti in ordine: ogni " +
      "blocco da' per noto il precedente.",
    blocks: [
      { da: 1, titolo: "Blocco A, perché investire e con quali soldi" },
      { da: 4, titolo: "Blocco B, dove si può mettere il denaro" },
      { da: 7, titolo: "Blocco C, gli strumenti e quanto costano" },
      { da: 11, titolo: "Blocco D, come si leggono i numeri" },
    ],
  },
  "battere-il-mercato": {
    slug: "battere-il-mercato",
    title: "Strategie per battere il mercato?",
    shortLabel: "Battere il mercato?",
    description:
      "Test di backtest su strategie di investimento famose o meno famose, " +
      "applicando il framework SmartMoneyLab a 6+1 metriche (CAGR, win rate, " +
      "volatilita', max drawdown, Sharpe, Calmar, Sortino) per rispondere alla " +
      "domanda fondamentale: questa strategia batte davvero un investimento " +
      "passivo nel mercato?",
  },
};

// Collana di approfondimento sul trend following (dicembre 2026)
SERIES["trend-following"] = {
  slug: "trend-following",
  title: "Trend following: deep dive e analisi quantitativa",
  shortLabel: "Trend following",
  description:
    "Cinque capitoli sul trend following (time series momentum): cosa dice " +
    "la ricerca, il nostro modello e il suo backtest, cosa serve per " +
    "applicarlo davvero, se si puo' replicare con i prodotti di un broker " +
    "italiano e il confronto con i fondi e gli ETF che lo fanno di mestiere.",
};

export function getSeriesMeta(slug: string | undefined): SeriesMeta | null {
  if (!slug) return null;
  return SERIES[slug] ?? null;
}

// Collana sul trend following long-only: media mobile a 10 mesi e golden cross (dicembre 2026)
SERIES["trend-long-only"] = {
  slug: "trend-long-only",
  title: "Media mobile e golden cross: il trend following con un solo ETF",
  shortLabel: "Media mobile e golden cross",
  description:
    "Cinque capitoli sulle due regole di trend following long-only piu' famose, " +
    "la media mobile a 10 mesi e la golden cross 50/200: cosa dice la ricerca, " +
    "il test su decine di indici, la versione con gli ETF a leva e un caso reale " +
    "per un risparmiatore italiano con tasse e costi.",
};
