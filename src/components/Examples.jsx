import { EXAMPLES } from '../data/examples.js';
import { shortDate } from '../lib/util.jsx';

// The tabs at the top of the checker's left panel: "Describe an incident" and "Examples (5)".
export function SideTabs({ tab, setTab }) {
  const tabs = [['form', 'Describe an incident'], ['examples', 'Examples (' + EXAMPLES.length + ')']];
  const onKey = (e) => {
    if (e.key !== 'ArrowLeft' && e.key !== 'ArrowRight') return;
    e.preventDefault();
    const next = tab === 'form' ? 'examples' : 'form';
    setTab(next);
    const el = document.getElementById('side-tab-' + next);
    if (el) el.focus();
  };
  return (
    <div className="fr-side-tabs" role="tablist" aria-label="Checker">
      {tabs.map(([id, label]) => (
        <button key={id} type="button" role="tab" id={'side-tab-' + id} aria-selected={tab === id}
          aria-controls={id === 'form' ? 'checker-form' : 'side-panel-' + id} tabIndex={tab === id ? 0 : -1}
          className={'fr-side-tab' + (tab === id ? ' is-on' : '')} onClick={() => setTab(id)} onKeyDown={onKey}>
          {label}
        </button>
      ))}
    </div>
  );
}

// The first two sentences of a summary, for the short view; the rest goes under "More details".
function splitSummary(text) {
  const parts = text.match(/[^.!?]+[.!?]+(\s|$)/g) || [text];
  return [parts.slice(0, 2).join('').trim(), parts.slice(2).join('').trim()];
}

// The examples tab: five real incidents in a plain list, one open at a time. An open example
// shows a short summary and a button; loading it fills in the form, moves the date to when
// it happened and shows the results.
export default function Examples({ index, loaded, onPick, onLoad, keepDate, setKeepDate }) {
  return (
    <div className="fr-ex-list">
      <fieldset className="fr-ex-date">
        <legend>Set date to:</legend>
        <label className="fr-toggle">
          <input type="radio" name="ex-date" checked={!keepDate} onChange={() => setKeepDate(false)} />
          <span>Original incident date</span>
        </label>
        <label className="fr-toggle">
          <input type="radio" name="ex-date" checked={keepDate} onChange={() => setKeepDate(true)} />
          <span>Currently selected date</span>
        </label>
      </fieldset>
      <ul className="fr-ex-items">
        {EXAMPLES.map((ex, k) => {
          const open = k === index;
          const num = (ex.source.match(/incidents\/(\d+)/) || [])[1];
          const [short, rest] = splitSummary(ex.summary);
          return (
            <li key={ex.id} className={'fr-ex-item' + (open ? ' is-open' : '') + (loaded === k ? ' is-loaded' : '')}>
              <button type="button" className="fr-ex-pick" aria-expanded={open} aria-controls={'ex-body-' + ex.id} onClick={() => onPick(open ? -1 : k)}>
                <span className="fr-ex-row">
                  <span className="fr-ex-title">{ex.title}</span>
                  {loaded === k && <span className="fr-ex-tag">Loaded<span className="fr-sr"> in the form</span></span>}
                </span>
                <span className="fr-ex-meta">{ex.org} · {ex.when}</span>
              </button>
              {open && (
                <div className="fr-ex-body" id={'ex-body-' + ex.id}>
                  <p className="fr-ex-text">{short}</p>
                  <details className="fr-ex-how">
                    <summary>More details</summary>
                    <div className="fr-ex-notes">
                      <p>{ex.who}.</p>
                      {rest && <p>{rest}</p>}
                      <p><span className="fr-ex-label">What was reported: </span>{ex.reported}</p>
                      <p><span className="fr-ex-label">How the checker is filled in: </span>{ex.notes.join(' ')} Training compute hasn’t been published, so the example assumes a frontier-scale model above 10<sup>26</sup> operations. {keepDate ? 'The currently selected date is kept.' : <>The date is set to {shortDate(ex.date)}, when it happened.</>}</p>
                      <p><a href={ex.source} target="_blank" rel="noopener noreferrer">Nightingale record #{num}</a></p>
                    </div>
                  </details>
                  {loaded !== k && (
                    <div className="fr-ex-actions">
                      <button type="button" className="fr-btn" onClick={() => onLoad(k)}>Load into the form</button>
                    </div>
                  )}
                </div>
              )}
            </li>
          );
        })}
      </ul>
    </div>
  );
}

// A one-line note at the top of the form while an example is loaded.
export function LoadedNote({ index, onBack, onClear }) {
  const ex = EXAMPLES[index];
  return (
    <p className="fr-ex-loaded" role="status">
      <span>Example: <span className="fr-ex-loaded-t">{ex.title}</span></span>
      <span className="fr-ex-loaded-links">
        <button type="button" className="fr-linkbtn" onClick={onBack}>All examples</button>
        <button type="button" className="fr-linkbtn" onClick={onClear}>Clear</button>
      </span>
    </p>
  );
}
