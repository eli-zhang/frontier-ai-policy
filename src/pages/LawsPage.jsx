import { useRef, useState } from 'react';
import { DATA, lawGroup, GROUP_LABEL } from '../lib/model.js';
import { shortDate, bySort, Rich, ExtLink } from '../lib/util.jsx';
import { LawBadge, Pillar, Pairs } from '../components/Bits.jsx';
import { usePaged, Pager } from '../components/Pager.jsx';
import JumpBar from '../components/JumpBar.jsx';
import { replaceRoute, slugOf, Link } from '../router.jsx';

// For a bill that amends or builds on an earlier law, two sections: the new measures it adds, then
// each rule it changes, shown as now and then. The line on how the bill relates to the earlier law
// opens the changes section, or the new measures when the bill changes nothing.
function Changes({ law, base, onOpen }) {
  const a = law.amends;
  const tag = law.short.replace(law.jurisdiction + ' ', '');
  const baseTag = base ? base.short.replace(base.jurisdiction + ' ', '') : '';
  const intro = (
    <p className="fr-chg-intro">
      {a.intro}{a.keeps ? ' ' + a.keeps : ''}{' '}
      {base && <button type="button" className="fr-linkbtn" onClick={() => onOpen(base)}>See {baseTag}</button>}
    </p>
  );
  return (
    <>
      {a.adds.length > 0 && (
        <Pillar icon="scope" title="New measures">
          {a.changes.length === 0 && intro}
          <div className="fr-adds">
            {a.add_groups && a.add_groups.length
              ? a.add_groups.map((g) => (
                <div key={g.title} className="fr-add-group">
                  <h5>{g.title}</h5>
                  {/* A group with a summary shows it, and keeps its items behind a toggle. */}
                  {g.summary ? (
                    <>
                      <p className="fr-add-sum"><Rich text={g.summary} /></p>
                      <details className="fr-chg-more">
                        <summary aria-label={'Details: ' + g.title}>Details</summary>
                        <ul className="fr-ag-items">{g.items.map((t) => <li key={t}><Rich text={t} /></li>)}</ul>
                      </details>
                    </>
                  ) : <ul className="fr-ag-items">{g.items.map((t) => <li key={t}><Rich text={t} /></li>)}</ul>}
                </div>
              ))
              : <ul className="fr-ag-items">{a.adds.map((t) => <li key={t}><Rich text={t} /></li>)}</ul>}
          </div>
        </Pillar>
      )}
      {a.changes.length > 0 && (
        <Pillar icon="scope" title={'Changes to ' + baseTag}>
          {intro}
          <div className="fr-chg">
            {a.changes.map((c) => (
              <div key={c.topic} className="fr-chg-row">
                <h5>{c.topic}</h5>
                <dl>
                  <dt>{baseTag} now</dt><dd className="is-now"><Rich text={c.now} /></dd>
                  <dt className="is-new">{tag}</dt><dd><Rich text={c.would} /></dd>
                </dl>
                {c.sub.length > 0 && (
                  <details className="fr-chg-more">
                    <summary>Compare each kind</summary>
                    <div className="fr-chg-sub">
                      {c.sub.map((x) => (
                        <div key={x.label}>
                          <h6>{x.label}</h6>
                          <dl>
                            <dt>{baseTag} now</dt><dd className="is-now"><Rich text={x.now} /></dd>
                            <dt className="is-new">{tag}</dt><dd><Rich text={x.would} /></dd>
                          </dl>
                        </div>
                      ))}
                    </div>
                    {c.note && <p className="fr-chg-note">{c.note}</p>}
                  </details>
                )}
                {c.sub.length === 0 && c.note && <p className="fr-chg-note">{c.note}</p>}
              </div>
            ))}
          </div>
        </Pillar>
      )}
    </>
  );
}

export default function LawsPage({ asof, sub, status, setStatus, onExploreBills }) {
  const [jur, setJur] = useState('all');
  const [q, setQ] = useState('');
  const RANK = { live: 0, wait: 1, pending: 2 };
  // Active laws first, then passed but not yet active, then proposed bills. Proposed bills run from
  // the most recently proposed to the oldest; the others keep their usual order.
  const all = DATA.laws.filter((l) => l.grp === 'reporting' || l.grp === 'pending').sort(bySort)
    .sort((a, b) => RANK[lawGroup(a, asof)] - RANK[lawGroup(b, asof)]
      || (a.grp === 'pending' && b.grp === 'pending' ? b.proposed.localeCompare(a.proposed) : 0));
  const st = status;
  const qq = q.trim().toLowerCase();
  const list = all.filter((l) => (st === 'all' || lawGroup(l, asof) === st) && (jur === 'all' || l.level === jur) &&
    (!qq || [l.short, l.name, l.jurisdiction, l.recipient, l.covered, l.trigger, l.enforcer].some((v) => String(v || '').toLowerCase().includes(qq))));
  const sel = all.find((l) => slugOf(l.id) === sub) || all[0];
  // On a phone the panel is below the table, so a pick is followed by a bar that jumps down to it.
  const [rowPicked, setRowPicked] = useState(false);
  const listRef = useRef(null);
  const panelRef = useRef(null);
  const pick = (l) => { setRowPicked(true); replaceRoute('laws-' + slugOf(l.id)); };
  const pg = usePaged(list, [st, jur, qq, asof].join('|'), Math.max(0, list.indexOf(sel)));
  const groups = ['all', 'live', 'wait', 'pending'];
  const count = (g) => all.filter((l) => g === 'all' || lawGroup(l, asof) === g).length;
  const kind = (l) => (l.grp === 'pending' ? (l.level === 'State' ? 'State bill' : 'Federal bill') : (l.level === 'EU' ? 'EU regulation' : 'State law'));
  return (
    <div className="fr-stack">
      <p className="fr-notice">
        <span><strong>New in California:</strong> Four frontier AI bills were introduced on December 7, 2026.</span>
        <Link to="laws-ca-ab1" onClick={() => { setRowPicked(true); onExploreBills(); }}>Explore the new bills</Link>
      </p>
      <h1 className="fr-title">Frontier AI Laws</h1>
      <div className="fr-filters">
        <div className="fr-field fr-filter-field">
          <label htmlFor="laws-status">Status</label>
          <select id="laws-status" className="dash-select" value={st} onChange={(e) => setStatus(e.target.value)}>
            {groups.map((g) => <option key={g} value={g}>{(g === 'all' ? 'All' : GROUP_LABEL[g]) + ' (' + count(g) + ')'}</option>)}
          </select>
        </div>
        <div className="fr-field fr-filter-field">
          <label htmlFor="laws-jur">Jurisdiction</label>
          <select id="laws-jur" className="dash-select" value={jur} onChange={(e) => setJur(e.target.value)}>
            {['all', 'State', 'Federal', 'EU'].map((j) => <option key={j} value={j}>{j === 'all' ? 'All' : j}</option>)}
          </select>
        </div>
        <input type="search" className="fr-input fr-search" placeholder="Search laws, agencies, thresholds" aria-label="Search laws" value={q} onChange={(e) => setQ(e.target.value)} />
      </div>
      <div className="fr-ledger-wrap fr-laws-wrap">
        <div className="fr-ledger-col" ref={listRef}>
          <div className="fr-scroll"><table className="fr-table fr-ledger">
            <thead><tr><th scope="col">Law</th><th scope="col">Status</th></tr></thead>
            <tbody>
              {list.length === 0 && <tr><td colSpan="2" className="fr-empty">No laws match these filters. Clear a filter or the search to see them all.</td></tr>}
              {pg.rows.map((l) => (
                <tr key={l.id} className={sel && sel.id === l.id ? 'is-on' : undefined} tabIndex={0} aria-selected={sel && sel.id === l.id}
                  onClick={() => pick(l)} onKeyDown={(e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); pick(l); } }}>
                  <td><span className="fr-ledger-name">{l.short}</span><span className="fr-ledger-sub">{l.jurisdiction}{l.grp === 'pending' ? (l.level === 'Federal' ? ' · Federal bill' : ' · State bill') : ''}</span></td>
                  <td><LawBadge law={l} asof={asof} />{l.starts && l.grp !== 'pending' && <span className="fr-ledger-sub">{(lawGroup(l, asof) === 'live' ? 'Since ' : 'From ') + shortDate(l.starts)}</span>}
                    {l.grp === 'pending' && l.proposed && <span className="fr-ledger-sub">{l.proposed_label + ' ' + shortDate(l.proposed)}</span>}</td>
                </tr>
              ))}
            </tbody>
          </table></div>
          <Pager p={pg} label="laws" id="laws-pager" />
        </div>
        {sel && (
          <aside className="fr-card fr-inspector" aria-label="Selected law" ref={panelRef} tabIndex={-1}>
            <header className="fr-insp-head">
              <div className="fr-insp-top"><span className="fr-eyebrow">{(sel.jurisdiction + ' · ' + kind(sel)).toUpperCase()}</span><LawBadge law={sel} asof={asof} /></div>
              <h3 className="fr-insp-title">{sel.name}</h3>
              {(sel.signed || sel.starts) && <div className="fr-insp-meta fr-mono">{sel.signed && <span>Signed {shortDate(sel.signed)}</span>}{sel.starts && <span className="fr-strong">Starts {shortDate(sel.starts)}</span>}</div>}
              {/* A bill with listed facts (when it was introduced, whether it is an urgency bill) shows those; others show their notes. */}
              {sel.facts && sel.facts.length > 0
                ? <dl className="fr-facts">{sel.facts.map(([k, v]) => [<dt key={k + 't'}>{k}</dt>, <dd key={k + 'd'}>{v}</dd>])}</dl>
                : (
                  <>
                    {sel.status_note && <p className="fr-note">{sel.status_note}</p>}
                    {sel.starts_note && <p className="fr-note">{sel.starts_note}</p>}
                  </>
                )}
            </header>
            {/* A bill that amends an earlier law is shown as new measures and changes; the usual sections would repeat them. */}
            {sel.amends ? <Changes law={sel} base={DATA.laws.find((l) => l.id === sel.amends.base)} onOpen={pick} /> : (
              <>
                <Pillar icon="scope" title="Coverage and criteria"><Pairs items={[['Covers', sel.covered && <Rich text={sel.covered} />], ['Triggers a report', sel.trigger && <Rich text={sel.trigger} />]]} /></Pillar>
                <Pillar icon="send" title="What must be sent, and where">
                  <Pairs items={[['Deadline', sel.deadline], ['Urgent cases', sel.imminent], ['Send to', sel.recipient]]} />
                </Pillar>
                <Pillar icon="shield" title="Enforcement"><Pairs items={[['Maximum penalty', sel.penalty], ['Enforced by', sel.enforcer], ['Also', sel.summary]]} /></Pillar>
              </>
            )}
            <footer className="fr-insp-foot">
              {sel.citation && <p className="fr-note">{sel.citation}</p>}
              <p className="fr-src">Source: <ExtLink url={sel.source_url}>{sel.source_name}</ExtLink></p>
            </footer>
          </aside>
        )}
      </div>
      {sel && <JumpBar show={rowPicked} name={sel.short} label="Jump to law info" listRef={listRef} panelRef={panelRef} />}
    </div>
  );
}
