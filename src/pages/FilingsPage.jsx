import { useState } from 'react';
import { DATA } from '../lib/model.js';
import { shortDate, ExtLink } from '../lib/util.jsx';

const GROUPS = [
  ['incident', 'When something goes wrong'],
  ['regular', 'Regular filings to the government'],
  ['public', 'Published by the developer'],
  ['whistle', 'Employee reports'],
];

function pubTone(p) {
  if (p === 'Public') return 'is-public';
  if (/public/i.test(p)) return 'is-partial';
  return 'is-private';
}

function FilingRow({ r, open, toggle }) {
  const id = 'fil-' + r.id;
  return (
    <li className={'fr-fil' + (open ? ' is-open' : '')}>
      <button type="button" className="fr-fil-head" aria-expanded={open} aria-controls={id} onClick={toggle}>
        <svg className="fr-chev" viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path d="M6 3.5 10.5 8 6 12.5" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" /></svg>
        <span className="fr-fil-name">{r.filing}</span>
        <span className="fr-fil-when">{r.when_short}</span>
        <span className="fr-fil-to">{r.to_short}</span>
        <span className={'fr-fil-pub ' + pubTone(r.public_short)}>{r.public_short}</span>
      </button>
      {open && (
        <div className="fr-fil-body" id={id}>
          <p className="fr-fil-what">{r.what}</p>
          <dl className="fr-dl">
            <dt>Who files</dt><dd>{r.who}</dd>
            <dt>Deadline</dt><dd>{r.when}</dd>
            <dt>Sent to</dt><dd>{r.sent_to}</dd>
            <dt>Public?</dt><dd>{r.visibility}</dd>
            <dt>Starts</dt><dd className="fr-mono">{shortDate(r.starts)}</dd>
          </dl>
          {r.source_url && <p className="fr-src"><ExtLink url={r.source_url}>Source</ExtLink></p>}
        </div>
      )}
    </li>
  );
}

export default function FilingsPage() {
  const laws = [];
  DATA.filings.forEach((r) => { if (!laws.some((l) => l.id === r.law_id)) laws.push({ id: r.law_id, name: r.law }); });
  const [pick, setPick] = useState(laws[0] ? laws[0].id : '');
  const [openIds, setOpenIds] = useState(() => new Set());
  const rows = DATA.filings.filter((r) => r.law_id === pick);
  const allOpen = rows.length > 0 && rows.every((r) => openIds.has(r.id));
  const toggle = (id) => setOpenIds((prev) => { const n = new Set(prev); if (n.has(id)) n.delete(id); else n.add(id); return n; });
  return (
    <div className="fr-stack">
      <h1 className="fr-title">Required filings</h1>
      <div className="fr-fil-bar">
        <div className="fr-seg" role="group" aria-label="Law">
          {laws.map((l) => <button key={l.id} type="button" className={'fr-chip' + (l.id === pick ? ' is-on' : '')} aria-pressed={l.id === pick} onClick={() => setPick(l.id)}>{l.name}</button>)}
        </div>
        <button type="button" className="fr-btn" onClick={() => setOpenIds(allOpen ? new Set() : new Set(rows.map((r) => r.id)))}>
          {allOpen ? 'Hide all details' : 'Show all details'}
        </button>
      </div>
      {GROUPS.map(([g, title]) => {
        const list = rows.filter((r) => r.group === g);
        if (!list.length) return null;
        return (
          <section key={g} className="fr-section fr-fil-group" aria-labelledby={'fg-' + g}>
            <h2 className="fr-h3 fr-fil-gh" id={'fg-' + g}>{title}</h2>
            <div className="fr-fil-cols" aria-hidden="true"><span /><span>Filing</span><span>Deadline</span><span>Sent to</span><span>Public?</span></div>
            <ul className="fr-fil-list">
              {list.map((r) => <FilingRow key={r.id} r={r} open={openIds.has(r.id)} toggle={() => toggle(r.id)} />)}
            </ul>
          </section>
        );
      })}
    </div>
  );
}
