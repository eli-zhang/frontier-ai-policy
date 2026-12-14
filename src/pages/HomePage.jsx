import Checker from './CheckerPage.jsx';
import { useEffect } from 'react';
import { Link } from '../router.jsx';

export default function HomePage({ asof, setAsof, showPending, sub, inp, setInp, onExploreBills }) {
  useEffect(() => {
    if (sub === 'checker') { const el = document.getElementById('checker'); if (el && el.scrollIntoView) { try { el.scrollIntoView(); } catch (e) { /* ignore */ } } }
  }, [sub]);
  return (
    <div className="fr-stack">
      <p className="fr-notice">
        <span><strong>New in California:</strong> Four frontier AI bills were introduced on December 7, 2026.</span>
        <Link to="laws-ca-ab1" onClick={onExploreBills}>Explore the new bills</Link>
      </p>
      <Checker asof={asof} setAsof={setAsof} showPending={showPending} inp={inp} setInp={setInp} />
    </div>
  );
}
