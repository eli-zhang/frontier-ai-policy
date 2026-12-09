import { summary } from '../lib/model.js';

export default function Tiles({ asof }) {
  const s = summary(asof);
  return (
    <section className="fr-tiles" aria-label="Key numbers">
      <div className="fr-tile">
        <div className="fr-tile-head"><p className="fr-tile-label">Active state laws</p><p className="fr-tile-num fr-c-ok">{s.live.length}</p></div>
        <p className="fr-tile-foot">{s.liveNames}</p>
      </div>
      <div className="fr-tile">
        <div className="fr-tile-head"><p className="fr-tile-label">Passed, not yet active</p><p className="fr-tile-num fr-c-warn">{s.wait.length}</p></div>
        <p className="fr-tile-foot">{s.waitNames}</p>
      </div>
      <div className="fr-tile">
        <div className="fr-tile-head"><p className="fr-tile-label">Fastest active reporting deadline</p>
          <p className="fr-tile-num fr-c-primary">{s.fastValue === null ? '—' : s.fastValue} <span className="fr-tile-unit">{s.fastUnit}</span></p></div>
        <p className="fr-tile-foot">{s.fastNames}</p>
      </div>
    </section>
  );
}
