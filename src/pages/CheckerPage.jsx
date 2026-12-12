import { useState } from 'react';
import Examples, { SideTabs, LoadedNote } from '../components/Examples.jsx';
import { START } from '../lib/start.js';
import { todayIso } from '../lib/util.jsx';
import { EXAMPLES } from '../data/examples.js';
import { evaluate, LABELS } from '../lib/rules.js';
import { reportingLaws, checkedPending } from '../lib/model.js';
import { Rich } from '../lib/util.jsx';
import { LawBadge } from '../components/Bits.jsx';

const REQ = ['yes', 'would'];
const DEP = ['maybe', 'wouldmaybe', 'wouldlikely', 'voluntary'];
const weight = (code) => (REQ.includes(code) ? 'is-req' : DEP.includes(code) ? 'is-dep' : 'is-muted');

// One line beside "Show all information": how many laws require a report, and how many depend.
function tally(items, pending) {
  const req = items.filter((x) => weight(x.r.code) === 'is-req').length;
  const dep = items.filter((x) => weight(x.r.code) === 'is-dep').length;
  const n = items.length;
  let t = pending
    ? req + ' of ' + n + ' proposed bills would require a report'
    : req + ' of ' + n + (n === 1 ? ' law ' : ' laws ') + (req === 1 ? 'requires' : 'require') + ' a report';
  if (dep) t += ', ' + dep + (pending ? ' might' : (dep === 1 ? ' depends on the details' : ' depend on the details'));
  return t;
}

// Compute slider: exponent of training operations, with the EU and state lines marked.
const EXP_MIN = 22, EXP_MAX = 28;
export function bucket(e) { return e > 26 ? 'gt26' : e > 25 ? '25to26' : 'lt25'; }
function expParts(e) {
  const whole = Math.floor(e + 1e-9), m = Math.pow(10, e - whole);
  const mant = m < 1.05 ? '' : (Math.round(m * 10) / 10).toString().replace(/\.0$/, '');
  return { mant, whole };
}
// Spoken form for screen readers, e.g. "3.2 times 10 to the 26".
function expText(e) { const { mant, whole } = expParts(e); return (mant ? mant + ' times ' : '') + '10 to the ' + whole; }
// Visible form with a real superscript in the text font.
function Pow({ n }) { return <span className="fr-pow">10<sup>{n}</sup></span>; }
function ExpLabel({ e }) { const { mant, whole } = expParts(e); return <>{mant && <>{mant} × </>}<Pow n={whole} /></>; }
function InfoTip({ id, children }) {
  return (
    <span className="fr-info">
      <button type="button" className="fr-tip-btn" aria-label="More information" aria-describedby={id}>
        <svg viewBox="0 0 16 16" width="15" height="15" aria-hidden="true"><circle cx="8" cy="8" r="7" fill="none" stroke="currentColor" strokeWidth="1.4" /><circle cx="8" cy="4.9" r="0.95" fill="currentColor" /><path d="M8 7.2v4.4" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" /></svg>
      </button>
      <span role="tooltip" id={id} className="fr-tip-box">{children}</span>
    </span>
  );
}
const pct = (e) => ((e - EXP_MIN) / (EXP_MAX - EXP_MIN)) * 100;

function ComputeSlider({ value, onChange }) {
  return (
    <div className="fr-field">
      <div className="fr-label-row">
        <label htmlFor="f-exp">Compute used to train the model</label>
        <InfoTip id="tip-exp">Includes the compute used for fine-tuning and any other changes made after the first training run.</InfoTip>
      </div>
      <p className="fr-slider-value"><span className="fr-slider-num"><ExpLabel e={value} /></span> operations</p>
      <div className="fr-slider">
        <input type="range" id="f-exp" min={EXP_MIN} max={EXP_MAX} step="0.1" value={value}
          aria-valuetext={expText(value) + ' operations'} onChange={(e) => onChange(parseFloat(e.target.value))} />
        <div className="fr-slider-marks" aria-hidden="true">
          <span className="fr-mark" style={{ left: pct(25) + '%' }}><i /><b className="fr-mark-l">EU line <Pow n={25} /></b></span>
          <span className="fr-mark" style={{ left: pct(26) + '%' }}><i /><b className="fr-mark-r">State line <Pow n={26} /></b></span>
        </div>
        <div className="fr-slider-ends" aria-hidden="true"><span><Pow n={22} /></span><span><Pow n={28} /></span></div>
      </div>
    </div>
  );
}

// Places: a collapsed list of checkboxes with a "Select all" button.
const PLACES = [['ca', 'California'], ['ny', 'New York'], ['il', 'Illinois'], ['eu', 'European Union']];
function PlacePicker({ where, onChange }) {
  const [open, setOpen] = useState(false);
  const chosen = PLACES.filter(([k]) => where[k]);
  const all = chosen.length === PLACES.length;
  const summary = all ? 'Everywhere' : chosen.length ? chosen.map(([, l]) => l).join(', ') : 'No places selected';
  return (
    <div className="fr-field">
      <span className="fr-field-label" id="place-label">Developed, deployed or operated in</span>
      <div className={'fr-dd' + (open ? ' is-open' : '')}>
        <button type="button" className="fr-dd-btn" aria-expanded={open} aria-controls="place-panel" aria-labelledby="place-label place-summary" onClick={() => setOpen(!open)}>
          <span id="place-summary" className="fr-dd-summary">{summary}</span>
          {!all && chosen.length > 0 && <span className="fr-dd-count">{chosen.length} of {PLACES.length}</span>}
          <span className="fr-dd-caret" aria-hidden="true" />
        </button>
        {open && (
          <div className="fr-dd-panel" id="place-panel" role="group" aria-labelledby="place-label">
            <div className="fr-dd-tools">
              <button type="button" className="fr-btn" disabled={all} onClick={() => onChange({ ca: true, ny: true, il: true, eu: true })}>Select all</button>
              <button type="button" className="fr-btn fr-btn-quiet" disabled={!chosen.length} onClick={() => onChange({ ca: false, ny: false, il: false, eu: false })}>Clear</button>
            </div>
            {PLACES.map(([k, l]) => (
              <label key={k} className="fr-opt fr-dd-opt"><input type="checkbox" checked={!!where[k]} onChange={(e) => onChange({ ...where, [k]: e.target.checked })} /> {l}</label>
            ))}
            <button type="button" className="fr-dd-done" onClick={() => setOpen(false)}>Done</button>
          </div>
        )}
      </div>
    </div>
  );
}

function tone(code) {
  if (code === 'yes' || code === 'would') return 'fr-v-yes';
  if (['maybe', 'wouldmaybe', 'wouldlikely', 'voluntary'].includes(code)) return 'fr-v-maybe';
  if (code === 'early' || code === 'wouldearly') return 'fr-v-no fr-v-wait';
  return 'fr-v-no';
}

function ResultCard({ law, r, open, toggle }) {
  const bodyId = 'res-' + law.id;
  return (
    <article className={'fr-card fr-result ' + tone(r.code) + ' ' + weight(r.code) + (open ? ' is-open' : '')}>
      <button type="button" className="fr-card-top fr-res-toggle" aria-expanded={open} aria-controls={bodyId} onClick={toggle}>
        <svg className="fr-chev" viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path d="M6 3.5 10.5 8 6 12.5" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" /></svg>
        <h4 className="fr-card-title">{law.short}</h4>
        <span className={'fr-verdict ' + tone(r.code)}>{LABELS[r.code] || r.code}</span>
      </button>
      {open && <div className="fr-res-body" id={bodyId}>
      {r.reasons.length > 0 && <div className="fr-why">{r.reasons.map((t, i) => <p key={i}><Rich text={t} /></p>)}</div>}
      {(r.deadline || r.recipient || r.also.length > 0) && (
        <dl className="fr-dl">
          {r.deadline && <><dt>Deadline</dt><dd>{r.deadline}</dd></>}
          {r.recipient && <><dt>Send to</dt><dd>{r.recipient}</dd></>}
          {r.also.length > 0 && <><dt>Also</dt><dd>{r.also.join(' ')}</dd></>}
          {r.code === 'yes' && law.penalty && <><dt>If not reported</dt><dd>{law.penalty}</dd></>}
        </dl>
      )}
      {r.notes.filter(Boolean).map((t, i) => <p key={i} className="fr-note">{t}</p>)}
      </div>}
    </article>
  );
}

// Required first and highlighted, then "depends", then the rest muted.
function Groups({ items, pending, openIds, toggle }) {
  const sets = [
    ['is-req', pending ? 'Would require a report' : 'Report required', items.filter((x) => weight(x.r.code) === 'is-req')],
    ['is-dep', pending ? 'Might require a report' : 'Depends on the details', items.filter((x) => weight(x.r.code) === 'is-dep')],
    ['is-muted', pending ? 'Would not require a report' : 'No report required', items.filter((x) => weight(x.r.code) === 'is-muted')]
  ].filter((s) => s[2].length);
  return sets.map(([cls, title, list]) => (
    <div key={cls} className={'fr-group ' + cls} aria-label={title} role="group">
      {list.map((x) => <ResultCard key={x.law.id} {...x} open={openIds.has(x.law.id)} toggle={() => toggle(x.law.id)} />)}
    </div>
  ));
}

function Check({ id, label, tip, inp, set }) {
  return (
    <label className="fr-opt">
      <input type="checkbox" checked={!!inp[id]} aria-describedby={tip ? 'tip-' + id : undefined} onChange={(e) => set({ [id]: e.target.checked })} />
      <span className="fr-opt-text"><span>{label}</span>{tip && <span role="tooltip" id={'tip-' + id} className="fr-tip-box">{tip}</span>}</span>
    </label>
  );
}

export default function Checker({ asof, setAsof, showPending, inp, setInp }) {
  const [shown, setShown] = useState(false);
  const [exIndex, setExIndex] = useState(-1);
  const [exLoaded, setExLoaded] = useState(null);
  // Load an example: fill in the form, move the date to when it happened, show the results.
  const [keepDate, setKeepDate] = useState(false);
  const loadExample = (k) => {
    const ex = EXAMPLES[k];
    setExIndex(k); setExLoaded(k);
    setInp({ ...ex.inp, where: { ...ex.inp.where } });
    if (setAsof && !keepDate) setAsof(ex.date);
    setOpenIds(new Set());
    setShown(true);
  };
  // Stepping keeps following along once an example has been loaded.
  const [tab, setTab] = useState('form');
  const loadAndShow = (k) => { loadExample(k); setTab('form'); };
  const clearExample = () => { setExLoaded(null); setInp({ ...START, where: { ...START.where } }); if (setAsof) setAsof(todayIso()); setShown(false); };
  const [openIds, setOpenIds] = useState(() => new Set());
  const toggle = (id) => setOpenIds((prev) => { const n = new Set(prev); if (n.has(id)) n.delete(id); else n.add(id); return n; });
  const set = (patch) => { setExLoaded(null); setInp({ ...inp, ...patch }); };
  const full = { ...inp, compute: bucket(inp.exp), date: asof };
  // Laws already active on the chosen date come first; the rest keep their usual order.
  const isActive = (l) => !!l.starts && l.starts <= full.date;
  const now = reportingLaws()
    .slice().sort((a, b) => (isActive(b) ? 1 : 0) - (isActive(a) ? 1 : 0))
    .map((l) => ({ law: l, r: evaluate(l, full) }));
  const later = checkedPending().map((l) => ({ law: l, r: evaluate(l, full) }));
  const visibleIds = now.concat(showPending ? later : []).map((x) => x.law.id);
  const allOpen = visibleIds.every((id) => openIds.has(id));
  return (
    <section className="fr-section" id="checker" aria-labelledby="checker-h">
      <h1 className="fr-h2 home-h2" id="checker-h">What does it take for an incident to be reported?</h1>
      <div className="fr-check">
        <div className="fr-side">
        <SideTabs tab={tab} setTab={setTab} />
        <div role="tabpanel" id="side-panel-examples" aria-labelledby="side-tab-examples" hidden={tab !== 'examples'}>
          <Examples index={exIndex} loaded={exLoaded} onPick={setExIndex} onLoad={loadAndShow} keepDate={keepDate} setKeepDate={setKeepDate} />
        </div>
        <form className="fr-form" id="checker-form" role="tabpanel" aria-labelledby="side-tab-form" hidden={tab !== 'form'} onSubmit={(e) => { e.preventDefault(); setShown(true); }}>
          {exLoaded !== null && <LoadedNote index={exLoaded} onBack={() => setTab('examples')} onClear={clearExample} />}
          <ComputeSlider value={inp.exp} onChange={(v) => set({ exp: v })} />
          <PlacePicker where={inp.where} onChange={(w) => set({ where: w })} />
          <fieldset className="fr-field">
            <legend>What happened (select all that apply)</legend>
            <Check id="loc" inp={inp} set={set} label="Loss of control" tip="The model acted outside its developer’s control, for example it left its test environment or resisted shutdown." />
            <Check id="weights" inp={inp} set={set} label="Model weights stolen or changed" tip="Model weights were accessed, changed or taken without permission, including by the model itself." />
            <Check id="deception" inp={inp} set={set} label="Deceived its developer" tip="The model used deception to get around its developer’s controls or monitoring." />
            <Check id="cyber" inp={inp} set={set} label="Cyberattack or serious crime" tip="The model carried out a cyberattack or a serious crime, such as theft or extortion, without meaningful human oversight." />
            <Check id="cbrn" inp={inp} set={set} label="Weapons help" tip="The model gave expert-level help with a chemical, biological, radiological or nuclear weapon." />
            <Check id="nearmiss" inp={inp} set={set} label="Near miss" tip="A safeguard failed, but the problem was caught before anyone was harmed." />
          </fieldset>
          <div className="fr-row2">
          <div className="fr-field">
            <label htmlFor="f-people">People harmed</label>
            <select className="dash-select" id="f-people" value={inp.people} onChange={(e) => set({ people: e.target.value })}>
              <option value="none">No one</option>
              <option value="injury">Bodily injury, no deaths</option>
              <option value="death">At least one death</option>
              <option value="mass">Over 50 killed or seriously injured</option>
            </select>
          </div>
          <div className="fr-field">
            <label htmlFor="f-property">Property damage</label>
            <select className="dash-select" id="f-property" value={inp.property} onChange={(e) => set({ property: e.target.value })}>
              <option value="none">None or trivial</option>
              <option value="under1b">Some, up to $1 billion</option>
              <option value="over1b">More than $1 billion</option>
            </select>
          </div>
          </div>
          <div className="fr-field">
            <label htmlFor="f-large">Developer’s revenue last year, with affiliates</label>
            <select className="dash-select" id="f-large" value={inp.large ? 'yes' : 'no'} onChange={(e) => set({ large: e.target.value === 'yes' })}>
              <option value="yes">Over $500 million (“large”)</option>
              <option value="no">$500 million or less</option>
            </select>
          </div>
          <details className="fr-more">
            <summary>
              <span className="fr-more-caret" aria-hidden="true" />
              Other facts
              {(() => { const n = ['catrisk', 'intest', 'imminent', 'infra', 'internal'].filter((k) => inp[k]).length; return n ? <span className="fr-more-count">{n} selected</span> : null; })()}
            </summary>
          <fieldset className="fr-field">
            <legend className="fr-sr">Other facts</legend>
            <Check id="catrisk" inp={inp} set={set} label="The event shows a materially increased catastrophic risk (the developer’s judgment)" />
            <Check id="intest" inp={inp} set={set} label="It happened inside a test designed to draw out this behavior" />
            <Check id="imminent" inp={inp} set={set} label="There is still an imminent risk of death or serious physical injury" />
            <Check id="infra" inp={inp} set={set} label="Critical infrastructure was seriously and irreversibly disrupted" />
            <Check id="internal" inp={inp} set={set} label="The model was only used inside the company and never released" />
          </fieldset>
          </details>
        </form>
        </div>
        <div className="fr-cards" aria-live="polite">
          {!shown ? (
            <div className="fr-reveal">
              <div className="fr-reveal-in">
                <p className="fr-field-label">Laws this will check</p>
                <ul className="fr-reveal-list">
                  {now.concat(showPending ? later : []).map(({ law }) => (
                    <li key={law.id}>
                      <span className="fr-reveal-name">{law.short}</span>
                      <LawBadge law={law} asof={asof} />
                    </li>
                  ))}
                </ul>
                <button type="submit" form="checker-form" className="fr-btn-go">Check this incident</button>
              </div>
            </div>
          ) : (
            <>
              <div className="fr-res-bar">
                <p className="fr-res-tally" role="status">
                  {tally(now)}
                  {showPending && <><br />{tally(later, true)}</>}
                </p>
                <button type="button" className="fr-btn" onClick={() => setOpenIds(allOpen ? new Set() : new Set(visibleIds))}>
                  {allOpen ? 'Hide all information' : 'Show all information'}
                </button>
              </div>
              <Groups items={now} openIds={openIds} toggle={toggle} />
              {showPending && (
                <div className="fr-cards fr-later">
                  <h3 className="fr-h3">If proposed bills became law</h3>
                  <Groups items={later} pending openIds={openIds} toggle={toggle} />
                </div>
              )}
            </>
          )}
        </div>
      </div>
    </section>
  );
}
