import { DATA } from '../lib/model.js';
import { shortDate, bySort, ExtLink } from '../lib/util.jsx';
import { Pillar } from '../components/Bits.jsx';
import { replaceRoute, slugOf } from '../router.jsx';

const Halt = ({ v, long }) => <span className={'fr-badge ' + (v === 'Yes' ? 'fr-b-live' : 'fr-b-no')}>{long ? (v === 'Yes' ? 'Can order changes' : 'Cannot order a fix') : v}</span>;

export default function AgenciesPage({ sub }) {
  const rows = DATA.powers.slice().sort(bySort);
  const sel = rows.find((r) => slugOf(r.law_id) === sub) || rows[0];
  const pick = (r) => replaceRoute('agencies-' + slugOf(r.law_id));
  return (
    <div className="fr-stack">
      <h1 className="fr-title">Agency powers</h1>
      <div className="fr-ledger-wrap">
        <div className="fr-scroll"><table className="fr-table fr-ledger">
          <thead><tr><th scope="col">Law</th><th scope="col">Receives reports</th><th scope="col">Can order a fix or shutdown?</th><th scope="col">First public report</th></tr></thead>
          <tbody>{rows.map((r) => (
            <tr key={r.law_id} className={sel.law_id === r.law_id ? 'is-on' : undefined} tabIndex={0} aria-selected={sel.law_id === r.law_id}
              onClick={() => pick(r)} onKeyDown={(e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); pick(r); } }}>
              <td><span className="fr-ledger-name">{r.law}</span><span className="fr-ledger-sub">Enforced by {r.enforcer_short}</span></td>
              <td>{r.agency_short}</td>
              <td><Halt v={r.can_halt} /></td>
              <td className="fr-mono fr-nowrap">{r.first_public ? shortDate(r.first_public) : 'None'}</td>
            </tr>))}</tbody>
        </table></div>
        <aside className="fr-card fr-inspector" aria-label="Selected law">
          <header className="fr-insp-head">
            <div className="fr-insp-top"><span className="fr-eyebrow">{('Reports go to ' + sel.agency_short).toUpperCase()}</span><Halt v={sel.can_halt} long /></div>
            <h3 className="fr-insp-title">{sel.law}</h3>
          </header>
          <Pillar icon="send" title="Who receives reports"><p className="fr-pillar-text">{sel.receiver}</p></Pillar>
          <Pillar icon="scope" title="What they can do"><p className="fr-pillar-text">{sel.can_do}</p></Pillar>
          <Pillar icon="shield" title="Limits"><p className="fr-pillar-text">{sel.limits}</p></Pillar>
          <Pillar icon="eye" title="What the public sees"><p className="fr-pillar-text">{sel.public_output}</p></Pillar>
          <footer className="fr-insp-foot"><p className="fr-src">Source: <ExtLink url={sel.source_url}>{sel.source_name}</ExtLink></p></footer>
        </aside>
      </div>
    </div>
  );
}
