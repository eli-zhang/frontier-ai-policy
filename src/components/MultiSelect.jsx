import { useEffect, useRef, useState } from 'react';

// A collapsed dropdown of checkboxes with Select all / Clear / Done, like the checker's place picker.
// options: [{ key, label, count? }]; selected: Set of keys.
export default function MultiSelect({ id, label, options, selected, onChange, allText = 'All', float = false }) {
  const [open, setOpen] = useState(false);
  const box = useRef(null);
  useEffect(() => {
    if (!open || !float) return undefined;
    const away = (e) => { if (box.current && !box.current.contains(e.target)) setOpen(false); };
    const esc = (e) => { if (e.key === 'Escape') setOpen(false); };
    document.addEventListener('pointerdown', away);
    document.addEventListener('keydown', esc);
    return () => { document.removeEventListener('pointerdown', away); document.removeEventListener('keydown', esc); };
  }, [open, float]);
  const chosen = options.filter((o) => selected.has(o.key));
  const all = chosen.length === options.length;
  const summary = all ? allText : chosen.length ? chosen.map((o) => o.label).join(', ') : 'None selected';
  return (
    <div className={'fr-field' + (float ? ' fr-dd-wrap' : '')} ref={box}>
      <span className="fr-field-label" id={id + '-label'}>{label}</span>
      <div className={'fr-dd' + (open ? ' is-open' : '') + (float ? ' fr-dd-float' : '')}>
        <button type="button" className="fr-dd-btn" aria-expanded={open} aria-controls={id + '-panel'} aria-labelledby={id + '-label ' + id + '-summary'} onClick={() => setOpen(!open)}>
          <span id={id + '-summary'} className="fr-dd-summary">{summary}</span>
          {!all && chosen.length > 0 && <span className="fr-dd-count">{chosen.length} of {options.length}</span>}
          <span className="fr-dd-caret" aria-hidden="true" />
        </button>
        {open && (
          <div className="fr-dd-panel" id={id + '-panel'} role="group" aria-labelledby={id + '-label'}>
            <div className="fr-dd-tools">
              <button type="button" className="fr-btn" disabled={all} onClick={() => onChange(new Set(options.map((o) => o.key)))}>Select all</button>
              <button type="button" className="fr-btn fr-btn-quiet" disabled={!chosen.length} onClick={() => onChange(new Set())}>Clear</button>
            </div>
            {options.map((o) => (
              <label key={o.key} className="fr-opt fr-dd-opt">
                <input type="checkbox" checked={selected.has(o.key)} onChange={(e) => { const n = new Set(selected); if (e.target.checked) n.add(o.key); else n.delete(o.key); onChange(n); }} />
                <span className="fr-dd-opt-label">{o.label}</span>
                {o.count != null && <span className="fr-dd-opt-count">{o.count}</span>}
              </label>
            ))}
            <button type="button" className="fr-dd-done" onClick={() => setOpen(false)}>Done</button>
          </div>
        )}
      </div>
    </div>
  );
}
