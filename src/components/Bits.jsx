import { Icon } from './Icons.jsx';
import { lawGroup, GROUP_LABEL } from '../lib/model.js';

export function LawBadge({ law, asof }) {
  const g = lawGroup(law, asof);
  return <span className={'fr-badge fr-b-' + g}>{g === 'pending' ? law.status_base : GROUP_LABEL[g]}</span>;
}

export function Pillar({ icon, title, children }) {
  const I = Icon[icon];
  return (
    <div className="fr-pillar">
      <div className="fr-pillar-head"><span className="fr-icon"><I /></span><h4>{title}</h4></div>
      <div className="fr-pillar-body">{children}</div>
    </div>
  );
}

// A definition list that skips empty values.
export function Pairs({ items }) {
  const rows = items.filter(([, v]) => v);
  if (!rows.length) return null;
  return <dl className="fr-dl">{rows.map(([k, v]) => [<dt key={k + 't'}>{k}</dt>, <dd key={k + 'd'}>{v}</dd>])}</dl>;
}
