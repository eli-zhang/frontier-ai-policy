import { useRef, useState } from 'react';
import { DATA, byId, lawGroup } from '../lib/model.js';
import { ExtLink } from '../lib/util.jsx';
import { LawBadge } from '../components/Bits.jsx';
import { usePaged, Pager } from '../components/Pager.jsx';
import JumpBar from '../components/JumpBar.jsx';
import { replaceRoute, slugOf } from '../router.jsx';
import agencies from '../data/agencies.json';

const RANK = { live: 0, wait: 1, pending: 2 };
const powersFor = (lawId) => DATA.powers.find((p) => p.law_id === lawId);
const isBill = (law) => law.grp === 'pending';

const GROUPS = [['receives', 'What it receives'], ['can', 'What it can do'], ['penalties', 'Penalties']];

// Every proposed bill that gives an agency a role.
const BILLS = [...new Set(agencies.rows.flatMap((a) => a.laws.map((d) => d.law_id)))].map(byId).filter((l) => l && isBill(l));

// Merge one group across an agency's laws: each distinct item once, with the laws that give it.
function merged(laws, key) {
  const out = [];
  for (const g of laws) {
    const items = key === 'penalties'
      ? (g.d.penalty && g.law.penalty ? [g.law.penalty.replace(/\.$/, '')] : [])
      : g.d[key];
    for (const text of items) {
      let it = out.find((x) => x.text === text);
      if (!it) { it = { text, laws: [] }; out.push(it); }
      it.laws.push(g.law);
    }
  }
  return out;
}

// A law's name inside an agency's panel: the place is already in the header, so drop it.
const tagName = (law, place) => (law.short.startsWith(place + ' ') ? law.short.slice(place.length + 1) : law.short);
const listOf = (names) => (names.length < 3 ? names.join(' and ') : names.slice(0, -1).join(', ') + ' and ' + names[names.length - 1]);

// An agency's laws: enacted laws always, proposed bills only when picked. Laws in force come first.
function lawsOf(agency, asof, picked) {
  return agency.laws
    .map((d) => ({ d, law: byId(d.law_id) }))
    .filter((x) => x.law && (!isBill(x.law) || picked.has(x.law.id)))
    .map((x) => ({ ...x, group: lawGroup(x.law, asof) }))
    .sort((a, b) => RANK[a.group] - RANK[b.group] || a.law.sort - b.law.sort);
}

export default function AgenciesPage({ sub, bills, setBills, asof }) {
  // Which proposed bills are ticked. None is ticked to start with; `bills` is null when all are.
  const picked = new Set(bills || BILLS.map((l) => l.id));
  const setPicked = (next) => setBills(next.size === BILLS.length ? null : [...next]);

  // Every agency is listed, so one that appears only in proposed bills can be opened and its bills ticked.
  // `bills` are the agency's proposed bills, ticked or not; `laws` are its enacted laws plus the ticked bills.
  const rank = (x) => { const g = x.laws.find((l) => !isBill(l.law)); return g ? RANK[g.group] : 2; };
  const rows = agencies.rows
    .map((a) => ({ a, laws: lawsOf(a, asof, picked), bills: a.laws.map((d) => byId(d.law_id)).filter((l) => l && isBill(l)).sort((x, y) => x.sort - y.sort) }))
    .sort((x, y) => rank(x) - rank(y) || x.a.sort - y.a.sort);
  const toggle = (id) => { const n = new Set(picked); if (n.has(id)) n.delete(id); else n.add(id); setPicked(n); };
  // Old links named a law (e.g. /agencies/ca-sb53): open the agency that receives its reports.
  const sel = rows.find((x) => x.a.id === sub)
    || rows.find((x) => x.a.laws.some((d) => slugOf(d.law_id) === sub && d.receives.length))
    || rows[0];
  // On a phone the panel is below the table, so a pick is followed by a bar that jumps down to it.
  const [rowPicked, setRowPicked] = useState(false);
  const listRef = useRef(null);
  const panelRef = useRef(null);
  const pick = (x) => { setRowPicked(true); replaceRoute('agencies-' + x.a.id); };
  const pg = usePaged(rows, '', Math.max(0, rows.indexOf(sel)));

  const place = sel.a.place;
  const current = sel.laws.filter((g) => !isBill(g.law));
  const added = sel.laws.filter((g) => isBill(g.law));
  const addedNames = added.map((g) => tagName(g.law, place));
  // For each group: what current law gives, then what each ticked bill would add on top of that.
  const groups = GROUPS.map(([key, title]) => {
    const cur = merged(current, key);
    const have = new Set(cur.map((it) => it.text));
    const itemsOf = (g) => (key === 'penalties' ? (g.d.penalty && g.law.penalty ? [g.law.penalty.replace(/\.$/, '')] : []) : g.d[key]);
    const byBill = added.map((g) => ({ law: g.law, items: itemsOf(g).filter((t) => !have.has(t)) })).filter((b) => b.items.length);
    return { key, title, cur, byBill };
  });

  return (
    <div className="fr-stack">
      <h1 className="fr-title">Agency powers</h1>
      <div className="fr-ledger-wrap">
        <div className="fr-ledger-col" ref={listRef}>
          <div className="fr-scroll"><table className="fr-table fr-ledger fr-agencies">
            <thead><tr><th scope="col">Agency</th><th scope="col">Responsibilities</th></tr></thead>
            <tbody>{pg.rows.map((x) => (
              <tr key={x.a.id} className={sel.a.id === x.a.id ? 'is-on' : undefined} tabIndex={0} aria-selected={sel.a.id === x.a.id}
                onClick={() => pick(x)} onKeyDown={(e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); pick(x); } }}>
                <td><span className="fr-ledger-name">{x.a.short}</span><span className="fr-ledger-sub">{x.a.place}</span></td>
                <td>
                  <ul className="fr-ag-duties">
                    {x.laws.map((g) => (
                      <li key={g.law.id} className={isBill(g.law) ? 'is-proposed' : undefined}>
                        <span className="fr-ag-line">
                          <span className="fr-ag-law">{g.law.short}</span>
                          {isBill(g.law) && <span className="fr-ag-prop">Proposed</span>}
                        </span>
                        <span className="fr-ag-sum">{g.d.summary}</span>
                      </li>
                    ))}
                    {x.laws.length === 0 && <li><span className="fr-ag-sum">No role under current law</span></li>}
                  </ul>
                </td>
              </tr>))}</tbody>
          </table></div>
          <Pager p={pg} label="agencies" id="ag-pager" />
        </div>
        <aside className="fr-card fr-inspector" aria-label="Selected agency" ref={panelRef} tabIndex={-1}>
          <header className="fr-insp-head">
            <div className="fr-insp-top"><span className="fr-eyebrow">{place.toUpperCase()}</span></div>
            <h3 className="fr-insp-title">{sel.a.name}</h3>
            <p className="fr-pillar-text fr-ag-about">{sel.a.about}</p>
          </header>
          <div className="fr-ag-laws">
            {current.length > 0
              ? <ul aria-label="Laws">{current.map((g) => <li key={g.law.id}><span className="fr-ag-lawname">{g.law.short}</span><LawBadge law={g.law} asof={asof} /></li>)}</ul>
              : <p className="fr-ag-none">No role under current law.</p>}
            {sel.bills.length > 0 && (
              <fieldset className="fr-ag-bills">
                <legend>Proposed bills to include</legend>
                {sel.bills.map((l) => (
                  <label key={l.id} className="fr-toggle">
                    <input type="checkbox" checked={picked.has(l.id)} onChange={() => toggle(l.id)} />
                    <span className="fr-ag-lawname">{l.short}</span>
                    <LawBadge law={l} asof={asof} />
                  </label>
                ))}
              </fieldset>
            )}
          </div>
          {groups.map(({ key, title, cur, byBill }) => {
            if (!cur.length && !byBill.length) return null;
            const curList = <ul className="fr-ag-items">{cur.map((it) => (
              <li key={it.text}>{it.text}
                {current.length > 1 && <span className="fr-ag-tags">{it.laws.map((l) => tagName(l, place)).join(', ')}</span>}
              </li>
            ))}</ul>;
            return (
              <section key={key} className="fr-ag-group">
                <h4>{title}</h4>
                {added.length === 0 ? curList : (
                  <>
                    <div className="fr-ag-sub">
                      <h5>Under current law</h5>
                      {cur.length ? curList : <p className="fr-ag-none">Nothing</p>}
                    </div>
                    {byBill.map((b) => (
                      <div key={b.law.id} className="fr-ag-sub is-add">
                        <h5>{tagName(b.law, place)} would add</h5>
                        <ul className="fr-ag-items">{b.items.map((t) => <li key={t}>{t}</li>)}</ul>
                      </div>
                    ))}
                    {byBill.length === 0 && <p className="fr-ag-none">No change from {listOf(addedNames)}</p>}
                  </>
                )}
              </section>
            );
          })}
          {sel.laws.length > 0 && groups.every((g) => !g.cur.length && !g.byBill.length) && (
            <section className="fr-ag-group">
              {sel.laws.map((g) => <p key={g.law.id} className="fr-pillar-text">{g.d.summary}.</p>)}
            </section>
          )}
          {sel.laws.length > 0 && <footer className="fr-insp-foot">
            <p className="fr-src">{sel.laws.length > 1 ? 'Sources: ' : 'Source: '}
              {sel.laws.map((g) => powersFor(g.law.id)).filter((p, i, all) => p && all.findIndex((q) => q && q.source_url === p.source_url) === i)
                .map((p, i) => <span key={p.source_url}>{i > 0 && '; '}<ExtLink url={p.source_url}>{p.source_name}</ExtLink></span>)}
            </p>
          </footer>}
        </aside>
      </div>
      <JumpBar show={rowPicked} name={sel.a.short} label="Jump to agency info" listRef={listRef} panelRef={panelRef} />
    </div>
  );
}
