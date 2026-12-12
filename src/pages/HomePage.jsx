import Checker from './CheckerPage.jsx';
import { useEffect } from 'react';

export default function HomePage({ asof, setAsof, showPending, sub, inp, setInp }) {
  useEffect(() => {
    if (sub === 'checker') { const el = document.getElementById('checker'); if (el && el.scrollIntoView) { try { el.scrollIntoView(); } catch (e) { /* ignore */ } } }
  }, [sub]);
  return (
    <div className="fr-stack">
      <Checker asof={asof} setAsof={setAsof} showPending={showPending} inp={inp} setInp={setInp} />
    </div>
  );
}
