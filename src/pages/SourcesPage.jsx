import { DATA } from '../lib/model.js';
import { ExtLink } from '../lib/util.jsx';

export default function SourcesPage() {
  return (
    <div className="fr-stack">
      <h1 className="fr-title">Sources</h1>
      <div className="fr-scroll"><table className="fr-table fr-sources">
        <thead><tr><th scope="col">Document</th><th scope="col">Type</th><th scope="col">Publisher</th><th scope="col">Used for</th></tr></thead>
        <tbody>{DATA.sources.map((r) => (
          <tr key={r.id}><td className="fr-src-title"><ExtLink url={r.url}>{r.title}</ExtLink></td><td className="fr-nowrap">{r.kind}</td><td>{r.publisher}</td><td>{r.used_for}</td></tr>
        ))}</tbody>
      </table></div>
      <section className="fr-section">
        <h2 className="fr-h2">Notes on method</h2>
        <ul className="fr-list fr-method">
          <li>Research snapshot as of December 10, 2026. Information was aggregated using artificial intelligence and may contain inaccuracies.</li>
          <li>California’s statute site and Congress.gov block automated reading, so those pages were checked against the state reports, the Governor’s announcements and other official copies.</li>
        </ul>
      </section>
    </div>
  );
}
