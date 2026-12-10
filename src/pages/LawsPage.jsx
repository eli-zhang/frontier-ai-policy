import { useState } from 'react';
import { DATA, lawGroup, GROUP_LABEL } from '../lib/model.js';
import { shortDate, bySort, Rich, ExtLink } from '../lib/util.jsx';
import { LawBadge, Pillar, Pairs } from '../components/Bits.jsx';
import { usePaged, Pager } from '../components/Pager.jsx';
import { replaceRoute, slugOf } from '../router.jsx';

export default function LawsPage({ asof, showPending, sub }) {
  const [status, setStatus] = useState('all');
  const [jur, setJur] = useState('all');
  const [q, setQ] = useState('');
  const RANK = { live: 0, wait: 1, pending: 2 };
  // Active laws first, then passed but not yet active, then proposed bills; usual order within each.
  const all = DATA.laws.filter((l) => l.grp === 'reporting' || (l.grp === 'pending' && showPending)).sort(bySort)
    .sort((a, b) => RANK[lawGroup(a, asof)] - RANK[lawGroup(b, asof)]);
  const st = status === 'pending' && !showPending ? 'all' : status;
  const qq = q.trim().toLowerCase();
  const list = all.filter((l) => (st === 'all' || lawGroup(l, asof) === st) && (jur === 'all' || l.level === jur) &&
    (!qq || [l.short, l.name, l.jurisdiction, l.recipient, l.covered, l.trigger, l.enforcer].some((v) => String(v || '').toLowerCase().includes(qq))));
  const sel = all.find((l) => slugOf(l.id) === sub) || all[0];
  const pick = (l) => replaceRoute('laws-' + slugOf(l.id));
  const pg = usePaged(list, [st, jur, qq, showPending, asof].join('|'), Math.max(0, list.indexOf(sel)));
  const groups = ['all', 'live', 'wait'].concat(showPending ? ['pending'] : []);
  const count = (g) => all.filter((l) => g === 'all' || lawGroup(l, asof) === g).length;
  const kind = (l) => (l.grp === 'pending' ? (l.level === 'State' ? 'State bill' : 'Federal bill') : (l.level === 'EU' ? 'EU regulation' : 'State law'));
  return (
    <div className="fr-stack">
      <h1 className="fr-title">Laws</h1>
      <div className="fr-filters">
        <div className="fr-chipset" role="group" aria-label="Status"><span className="fr-chip-label">Status</span>
          {groups.map((g) => <button key={g} type="button" className={'fr-chip' + (st === g ? ' is-on' : '')} aria-pressed={st === g} onClick={() => setStatus(g)}>{(g === 'all' ? 'All' : GROUP_LABEL[g]) + ' (' + count(g) + ')'}</button>)}
        </div>
        <div className="fr-chipset" role="group" aria-label="Jurisdiction"><span className="fr-chip-label">Jurisdiction</span>
          {['all', 'State', 'Federal', 'EU'].map((j) => <button key={j} type="button" className={'fr-chip' + (jur === j ? ' is-on' : '')} aria-pressed={jur === j} onClick={() => setJur(j)}>{j === 'all' ? 'All' : j}</button>)}
        </div>
        <input type="search" className="fr-input fr-search" placeholder="Search laws, agencies, thresholds" aria-label="Search laws" value={q} onChange={(e) => setQ(e.target.value)} />
      </div>
      <div className="fr-ledger-wrap fr-laws-wrap">
        <div className="fr-ledger-col">
          <div className="fr-scroll"><table className="fr-table fr-ledger">
            <thead><tr><th scope="col">Law</th><th scope="col">Deadline</th><th scope="col">Status</th></tr></thead>
            <tbody>
              {list.length === 0 && <tr><td colSpan="3" className="fr-empty">No laws match these filters. Clear a filter or the search to see them all.</td></tr>}
              {pg.rows.map((l) => (
                <tr key={l.id} className={sel && sel.id === l.id ? 'is-on' : undefined} tabIndex={0} aria-selected={sel && sel.id === l.id}
                  onClick={() => pick(l)} onKeyDown={(e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); pick(l); } }}>
                  <td><span className="fr-ledger-name">{l.short}</span><span className="fr-ledger-sub">{l.jurisdiction}{l.grp === 'pending' ? (l.level === 'Federal' ? ' · Federal bill' : ' · State bill') : ''}</span></td>
                  <td className="fr-mono fr-nowrap">{l.deadline_short || '—'}</td>
                  <td><LawBadge law={l} asof={asof} />{l.starts && <span className="fr-ledger-sub">{(lawGroup(l, asof) === 'live' ? 'Since ' : 'From ') + shortDate(l.starts)}</span>}</td>
                </tr>
              ))}
            </tbody>
          </table></div>
          <Pager p={pg} label="laws" id="laws-pager" />
        </div>
        {sel && (
          <aside className="fr-card fr-inspector" aria-label="Selected law">
            <header className="fr-insp-head">
              <div className="fr-insp-top"><span className="fr-eyebrow">{(sel.jurisdiction + ' · ' + kind(sel)).toUpperCase()}</span><LawBadge law={sel} asof={asof} /></div>
              <h3 className="fr-insp-title">{sel.name}</h3>
              {(sel.signed || sel.starts) && <div className="fr-insp-meta fr-mono">{sel.signed && <span>Signed {shortDate(sel.signed)}</span>}{sel.starts && <span className="fr-strong">Starts {shortDate(sel.starts)}</span>}</div>}
              {sel.status_note && <p className="fr-note">{sel.status_note}</p>}
              {sel.starts_note && <p className="fr-note">{sel.starts_note}</p>}
            </header>
            <Pillar icon="scope" title="Coverage and criteria"><Pairs items={[['Covers', sel.covered && <Rich text={sel.covered} />], ['Triggers a report', sel.trigger && <Rich text={sel.trigger} />]]} /></Pillar>
            <Pillar icon="send" title="What must be sent, and where">
              <Pairs items={[['Deadline', sel.deadline], ['Urgent cases', sel.imminent], ['Send to', sel.recipient]]} />
            </Pillar>
            <Pillar icon="shield" title="Enforcement"><Pairs items={[['Maximum penalty', sel.penalty], ['Enforced by', sel.enforcer], ['Also', sel.summary]]} /></Pillar>
            <footer className="fr-insp-foot">
              {sel.citation && <p className="fr-note">{sel.citation}</p>}
              <p className="fr-src">Source: <ExtLink url={sel.source_url}>{sel.source_name}</ExtLink></p>
            </footer>
          </aside>
        )}
      </div>
    </div>
  );
}
