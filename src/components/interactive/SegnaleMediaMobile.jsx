/**
 * SegnaleMediaMobile — Lab "Segnale media mobile 10 mesi".
 * Legge /tools/segnale-media-mobile.json (generato ogni sera dalla GitHub Action):
 * segnale ufficiale di fine mese, segnale provvisorio con l'ultima chiusura, grafico 5 anni e storico dei periodi.
 */
import { useState, useEffect, useMemo } from "react";
import {
  ResponsiveContainer, ComposedChart, Line, Area, XAxis, YAxis, Tooltip, CartesianGrid, Legend,
} from "recharts";

const URL = "/tools/segnale-media-mobile.json";
const NAVY = "#1e3a8a", ORO = "#d97706", VERDE = "#047857", ROSSO = "#dc2626";
const MESI = ["gen", "feb", "mar", "apr", "mag", "giu", "lug", "ago", "set", "ott", "nov", "dic"];

const num = (x, d = 2) => x == null ? "—" : Number(x).toLocaleString("it-IT", { minimumFractionDigits: d, maximumFractionDigits: d });
const pct = (x, d = 1) => x == null ? "—" : `${x > 0 ? "+" : x < 0 ? "−" : ""}${num(Math.abs(x), d)}%`;
const data = s => { if (!s) return "—"; const [y, m, g] = s.split("-"); return `${+g} ${MESI[+m - 1]} ${y}`; };
const meseAnno = s => { const [y, m] = s.split("-"); return `${MESI[+m - 1]} ${y.slice(2)}`; };

function Badge({ on, small }) {
  return (
    <span className={`inline-flex items-center rounded-full px-3 py-1 font-semibold ${small ? "text-xs" : "text-sm"} ${on ? "bg-emerald-50 text-emerald-800 ring-1 ring-emerald-200" : "bg-rose-50 text-rose-800 ring-1 ring-rose-200"}`}>
      {on ? "Investito" : "In liquidità"}
    </span>
  );
}

function Scheda({ x, attiva, onClick }) {
  const u = x.ufficiale, p = x.provvisorio;
  const cambia = p.nel_mese_corrente && p.segnale !== u.segnale;
  return (
    <button onClick={onClick}
      className={`w-full rounded-2xl border bg-white p-5 text-left transition ${attiva ? "border-blue-400 shadow-sm" : "border-slate-200 hover:border-blue-300"}`}>
      <div className="flex items-center justify-between gap-2">
        <h3 className="text-lg font-semibold text-slate-900">{x.nome}</h3>
        <Badge on={u.segnale === 1} />
      </div>
      <p className="mt-1 text-xs text-slate-500">Segnale ufficiale del {data(u.data)}, in vigore dal {data(u.dal)}</p>
      <dl className="mt-3 grid grid-cols-3 gap-2 text-sm">
        <div><dt className="text-xs text-slate-500">Chiusura</dt><dd className="font-semibold text-slate-800">{num(u.prezzo)}</dd></div>
        <div><dt className="text-xs text-slate-500">Media 10 mesi</dt><dd className="font-semibold text-slate-800">{num(u.media)}</dd></div>
        <div><dt className="text-xs text-slate-500">Distanza</dt><dd className={`font-semibold ${u.distanza >= 0 ? "text-emerald-700" : "text-rose-700"}`}>{pct(u.distanza, 2)}</dd></div>
      </dl>
      {p.nel_mese_corrente && (
        <div className={`mt-4 rounded-xl p-3 text-sm ${cambia ? "bg-amber-50 ring-1 ring-amber-200" : "bg-slate-50"}`}>
          <p className="text-xs font-semibold uppercase tracking-wide text-slate-500">Provvisorio · chiusura del {data(p.data)}</p>
          <p className="mt-1 text-slate-700">
            Se il mese finisse oggi: <Badge small on={p.segnale === 1} />{cambia && <strong className="ml-1 text-amber-800">cambio di segnale</strong>}
          </p>
          <p className="mt-1 text-xs text-slate-600">
            Il segnale di fine mese sarà <strong>{u.segnale === 1 ? "di uscita" : "di rientro"}</strong> se
            l'indice chiude il mese {u.segnale === 1 ? "sotto" : "sopra"} <strong>{num(p.soglia)}</strong>
            {" "}(oggi è a {pct(p.distanza_soglia, 2)} da questa soglia).
          </p>
        </div>
      )}
    </button>
  );
}

export default function SegnaleMediaMobile() {
  const [state, setState] = useState({ loading: true });
  const [sel, setSel] = useState(0);
  useEffect(() => {
    fetch(URL).then(r => r.ok ? r.json() : Promise.reject("Dati non disponibili"))
      .then(d => setState({ loading: false, d }))
      .catch(e => setState({ loading: false, error: String(e) }));
  }, []);

  const x = state.d?.indici?.[sel];
  const chart = useMemo(() => (x?.grafico ?? []).map(g => ({
    ...g, fuori: g.s === 0 ? g.p : null, label: g.provvisorio ? "oggi" : meseAnno(g.d),
  })), [x]);

  if (state.loading) return <Box>Caricamento del segnale…</Box>;
  if (state.error) return <Box err>Il segnale non è ancora disponibile: {state.error}</Box>;

  const d = state.d;
  const st = x.statistiche;
  return (
    <div className="not-prose my-8 space-y-6">
      <div className="grid gap-4 md:grid-cols-3">
        {d.indici.map((y, i) => <Scheda key={y.chiave} x={y} attiva={i === sel} onClick={() => setSel(i)} />)}
      </div>
      <p className="text-xs text-slate-500">
        Aggiornato il {new Date(d.aggiornato).toLocaleString("it-IT", { dateStyle: "long", timeStyle: "short" })}.
        Indici di prezzo in dollari (Yahoo Finance). Clicca su un indice per vedere grafico e storico.
      </p>

      <div className="rounded-2xl border border-slate-200 bg-white p-5">
        <h3 className="text-sm font-semibold text-slate-700">{x.nome}: indice e media mobile a 10 mesi, ultimi 5 anni</h3>
        <p className="mt-1 text-xs text-slate-500">Chiusure di fine mese. I punti rossi sono i mesi chiusi sotto la media (segnale in liquidità). L'ultimo punto è la chiusura più recente.</p>
        <div className="mt-3 h-72">
          <ResponsiveContainer width="100%" height="100%">
            <ComposedChart data={chart} margin={{ top: 5, right: 10, left: 0, bottom: 0 }}>
              <CartesianGrid stroke="#e2e8f0" vertical={false} />
              <XAxis dataKey="label" tick={{ fontSize: 11 }} interval={Math.max(0, Math.floor(chart.length / 10))} />
              <YAxis tick={{ fontSize: 11 }} domain={["auto", "auto"]} tickFormatter={v => num(v, 0)} width={62} />
              <Tooltip formatter={(v, n) => [num(v), n]} labelFormatter={l => l} />
              <Legend wrapperStyle={{ fontSize: 12 }} />
              <Line type="monotone" dataKey="p" name="Indice" stroke={NAVY} strokeWidth={2} dot={false} />
              <Line type="monotone" dataKey="sma" name="Media 10 mesi" stroke={ORO} strokeWidth={2} dot={false} strokeDasharray="5 3" />
              <Line dataKey="fuori" name="Mese sotto la media" stroke="none" dot={{ r: 3, fill: ROSSO, stroke: ROSSO }} legendType="circle" isAnimationActive={false} />
            </ComposedChart>
          </ResponsiveContainer>
        </div>
      </div>

      <div className="rounded-2xl border border-slate-200 bg-white p-5">
        <h3 className="text-sm font-semibold text-slate-700">{x.nome}: tutti i periodi dal {data(st.dal)}</h3>
        <p className="mt-1 text-xs text-slate-500">
          {st.uscite} uscite dal mercato ({num(st.uscite_anno, 2)} all'anno), investito il {num(st.tempo_investito, 0)}% del tempo.
          La variazione è quella dell'indice di prezzo nel periodo, senza dividendi: nei periodi in liquidità è ciò che la regola ha evitato (o perso).
        </p>
        <div className="mt-3 max-h-96 overflow-y-auto">
          <table className="w-full text-sm">
            <thead className="sticky top-0 bg-white text-left text-xs text-slate-500">
              <tr><th className="py-2">Stato</th><th>Dal</th><th>Al</th><th className="text-right">Mesi</th><th className="text-right">Indice nel periodo</th></tr>
            </thead>
            <tbody>
              {x.periodi.map((p, i) => (
                <tr key={i} className="border-t border-slate-100">
                  <td className="py-1.5"><Badge small on={p.stato === "investito"} /></td>
                  <td>{data(p.dal)}</td>
                  <td>{p.in_corso ? <em className="text-slate-500">in corso</em> : data(p.al)}</td>
                  <td className="text-right">{p.mesi}</td>
                  <td className={`text-right font-medium ${p.var_indice >= 0 ? "text-emerald-700" : "text-rose-700"}`}>{pct(p.var_indice)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}

function Box({ children, err }) {
  return <div className={`not-prose my-8 rounded-2xl border p-5 text-sm ${err ? "border-rose-200 bg-rose-50 text-rose-800" : "border-slate-200 bg-white text-slate-600"}`}>{children}</div>;
}
