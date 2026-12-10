import { useEffect, useState } from 'react';
import { todayIso } from '../lib/util.jsx';

// The shared "as of" date and the pending-bills switch.
export default function ControlBar({ asof, setAsof, showPending, setShowPending, noDate }) {
  const [draft, setDraft] = useState(asof);
  useEffect(() => { setDraft(asof); }, [asof]);
  return (
    <div className="fr-controls">
      {!noDate && <div className="fr-asof">
        <label htmlFor="fr-asof">Show the rules as of</label>
        <input className="fr-input" type="date" id="fr-asof" min="2025-01-01" max="2030-12-31" value={draft}
          onChange={(e) => { setDraft(e.target.value); if (e.target.value && e.target.validity.valid) setAsof(e.target.value); }}
          onBlur={() => setDraft(asof)} />
        <button type="button" className="fr-btn" onClick={() => setAsof(todayIso())}>Today</button>
      </div>}
      <label className="fr-toggle"><input type="checkbox" checked={showPending} onChange={(e) => setShowPending(e.target.checked)} /> Show proposed bills</label>
    </div>
  );
}
