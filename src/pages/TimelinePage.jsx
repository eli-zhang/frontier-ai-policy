import { useEffect, useRef, useState } from 'react';
import Tiles from '../components/Tiles.jsx';
import MultiSelect from '../components/MultiSelect.jsx';
import { DATA } from '../lib/model.js';
import { parseDate } from '../lib/rules.js';
import { shortDate } from '../lib/util.jsx';

const LANES = ['California', 'New York', 'Illinois', 'Other states', 'EU', 'Federal'];
const T0 = Date.UTC(2025, 5, 1), T1 = Date.UTC(2029, 3, 1);

function useWidth(ref) {
  const [w, setW] = useState(0);
  useEffect(() => {
    const el = ref.current;
    if (!el) return undefined;
    const update = () => setW(el.clientWidth);
    update();
    if (!window.ResizeObserver) return undefined;
    const sizeWatch = new ResizeObserver(update);
    sizeWatch.observe(el);
    return () => sizeWatch.disconnect();
  }, [ref]);
  return w;
}

export const KIND_LABEL = { signed: 'Signed', effect: 'Takes effect', other: 'Other step' };
const KIND_COLOR = { signed: 'var(--c2)', effect: 'var(--c1)', other: 'var(--color-fg-muted)' };

// Diamond = signed, circle = takes effect, square = other step. Proposed-bill marks are dashed outlines.
function Mark({ kind, big, pending }) {
  const fill = pending ? 'var(--color-bg)' : KIND_COLOR[kind];
  const stroke = pending ? 'var(--color-fg-muted)' : KIND_COLOR[kind];
  const p = { fill, stroke, strokeWidth: 2, strokeDasharray: pending ? '3 2' : undefined, className: 'fr-mark-shape' };
  if (kind === 'signed') { const r = big ? 11 : 8; return <polygon points={`0,${-r} ${r},0 0,${r} ${-r},0`} {...p} />; }
  if (kind === 'other') { const h = big ? 8 : 5; return <rect x={-h} y={-h} width={h * 2} height={h * 2} rx="1.5" {...p} />; }
  return <circle r={big ? 9 : 6} {...p} />;
}

function Chart({ rows, asof }) {
  const box = useRef(null);
  const W = Math.max(300, useWidth(box) || 640);
  const [tip, setTip] = useState(null);
  const narrow = W < 560;
  const m = { top: 28, right: 16, bottom: 30, left: narrow ? 74 : 96 };
  const lanes = LANES.filter((l) => rows.some((r) => r.lane === l));
  const rowH = 38, H = m.top + lanes.length * rowH + m.bottom;
  const x = (t) => m.left + ((t - T0) / (T1 - T0)) * (W - m.left - m.right);
  const y = (lane) => m.top + lanes.indexOf(lane) * rowH + rowH / 2;
  const clusters = [];
  lanes.forEach((lane) => {
    ['signed', 'effect', 'other'].forEach((kind) => {
    let cur = null;
    rows.filter((r) => r.lane === lane && r.kind === kind).forEach((r) => {
      const px = x(parseDate(r.date));
      if (cur && px - cur.x0 < 15) { cur.items.push(r); cur.xs.push(px); }
      else { cur = { lane, kind, x0: px, xs: [px], items: [r] }; clusters.push(cur); }
    });
    });
  });
  clusters.forEach((c) => {
    c.x = c.xs.reduce((a, b) => a + b, 0) / c.xs.length;
    c.pending = c.items.every((r) => r.status === 'pending');
  });
  // Marks of different kinds on nearly the same date: nudge later ones right so none hide another.
  const half = (c) => (c.kind === 'signed' ? 8 : c.kind === 'other' ? 5 : 6) + (c.items.length > 1 ? 3 : 0);
  lanes.forEach((lane) => {
    const lc = clusters.filter((c) => c.lane === lane).sort((a, b) => a.x - b.x);
    for (let i = 1; i < lc.length; i++) {
      const min = lc[i - 1].x + half(lc[i - 1]) + half(lc[i]) + 3;
      if (lc[i].x < min) lc[i].x = min;
    }
  });
  // For a signed mark: the first "takes effect" date for the same law, and where that mark sits.
  const effectOf = (r) => rows.filter((e) => e.kind === 'effect' && e.law_id === r.law_id && e.date > r.date)
    .sort((a, b) => (a.date < b.date ? -1 : 1))[0];
  const spans = [];
  if (tip && tip.kind === 'signed') {
    tip.items.forEach((r) => {
      const e = effectOf(r);
      if (!e) return;
      const ec = clusters.find((c) => c.items.includes(e));
      if (ec && !spans.some((sp) => sp.to === ec)) spans.push({ from: tip, to: ec, date: e.date });
    });
  }
  const tx = x(parseDate(asof));
  const tw = Math.min(280, W - 16);
  return (
    <div className="fr-chart" ref={box}>
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} role="img" className="fr-tl-svg"
        aria-label="Timeline of frontier AI reporting laws from 2025 to 2029, by jurisdiction. The tables below list every date.">
        {[2026, 2027, 2028, 2029].map((yr) => {
          const px = x(Date.UTC(yr, 0, 1));
          return (<g key={yr}><line x1={px} x2={px} y1={m.top - 6} y2={H - m.bottom} stroke="var(--cds-chart-grid)" />
            <text x={px} y={H - 8} textAnchor="middle" className="fr-tick">{yr}</text></g>);
        })}
        {lanes.map((lane) => (
          <g key={lane}><line x1={m.left} x2={W - m.right} y1={y(lane)} y2={y(lane)} stroke="var(--cds-chart-axis)" />
            <text x={m.left - 10} y={y(lane) + 4} textAnchor="end" className="fr-lane">{narrow && lane === 'Other states' ? 'Others' : lane}</text></g>
        ))}
        {tx >= m.left && tx <= W - m.right && (
          <g><line x1={tx} x2={tx} y1={m.top - 10} y2={H - m.bottom} stroke="var(--cds-chart-reference)" strokeDasharray="4 3" />
            <text x={tx} y={m.top - 14} textAnchor="middle" className="fr-tick">Selected date</text></g>
        )}
        {clusters.map((c, i) => (
          <g key={i} className="fr-dot" tabIndex={0} role="button" transform={`translate(${c.x},${y(c.lane)})`}
            aria-label={c.lane + ': ' + c.items.map((r) => shortDate(r.date) + ', ' + KIND_LABEL[r.kind] + ', ' + r.event).join('; ')}
            onPointerEnter={() => setTip(c)} onPointerLeave={() => setTip(null)} onFocus={() => setTip(c)} onBlur={() => setTip(null)} onClick={() => setTip(c)}>
            <Mark kind={c.kind} big={c.items.length > 1} pending={c.pending} />
            {c.items.length > 1 && <text textAnchor="middle" y="3.5" className="fr-dot-n" fill={c.pending ? 'var(--color-fg)' : 'var(--color-bg)'}>{c.items.length}</text>}
          </g>
        ))}
        {spans.map((sp, i) => {
          const yy = y(sp.from.lane), x1 = sp.from.x, x2 = sp.to.x, mid = (x1 + x2) / 2;
          return (
            <g key={'sp' + i} className="fr-span" aria-hidden="true">
              <line x1={x1} x2={x2} y1={yy} y2={yy} stroke="var(--c2)" strokeWidth="6" strokeLinecap="round" opacity="0.55" />
              <circle cx={x2} cy={yy} r="14" fill="none" stroke="var(--c2)" strokeWidth="2" />
              <text x={Math.max(m.left + 40, Math.min(W - m.right - 40, mid))} y={yy - 12} textAnchor="middle" className="fr-span-label">Takes effect {shortDate(sp.date)}</text>
            </g>
          );
        })}
        {spans.map((sp, i) => [sp.from, sp.to].map((c, j) => (
          <g key={'top' + i + '-' + j} className="fr-span-top" aria-hidden="true" transform={`translate(${c.x},${y(c.lane)})`}>
            <Mark kind={c.kind} big={c.items.length > 1} pending={c.pending} />
            {c.items.length > 1 && <text textAnchor="middle" y="3.5" className="fr-dot-n" fill={c.pending ? 'var(--color-fg)' : 'var(--color-bg)'}>{c.items.length}</text>}
          </g>
        )))}
      </svg>
      {tip && (
        <div className="fr-tip" role="status" style={{ width: tw, left: Math.max(8, Math.min(W - tw - 8, tip.x - tw / 2)), top: y(tip.lane) + 14 }}>
          <div className="fr-tip-head">{tip.lane}</div>
          {tip.items.map((r) => (
            <div key={r.id} className="fr-tip-row">
              <p className="fr-tip-meta">
                <span className="fr-tip-date">{shortDate(r.date)}</span>
                <span className={'fr-kind fr-kind-' + r.kind}><Swatch kind={r.kind} />{KIND_LABEL[r.kind]}</span>
                {r.status === 'pending' && <span className="fr-tip-prop">Proposed</span>}
              </p>
              <p className="fr-tip-event">{r.event}</p>
              {r.kind === 'signed' && effectOf(r) ? <p className="fr-tip-eff">Takes effect {shortDate(effectOf(r).date)}</p> : null}
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

function Swatch({ kind, pending }) {
  return <svg width="18" height="18" viewBox="-9 -9 18 18" aria-hidden="true" className="fr-swatch-svg"><Mark kind={kind} pending={pending} /></svg>;
}

function DateTable({ rows, past }) {
  return (
    <div className="fr-scroll"><table className="fr-table fr-dates">
      <thead><tr><th scope="col">Date</th><th scope="col">Where</th><th scope="col">Type</th><th scope="col">{past ? 'What happened' : 'What happens'}</th></tr></thead>
      <tbody>{rows.map((r) => (
        <tr key={r.id} className={r.status === 'pending' ? 'fr-row-pending' : undefined}>
          <td className="fr-mono fr-nowrap">{shortDate(r.date)}</td><td>{r.lane}</td>
          <td className="fr-nowrap">{r.status === 'pending' && r.kind === 'effect' ? 'Would take effect' : KIND_LABEL[r.kind]}</td>
          <td>{r.status === 'pending' && <span className="fr-ag-prop fr-tl-prop">Proposed</span>}{r.event}</td>
        </tr>))}</tbody>
    </table></div>
  );
}

export default function TimelinePage({ asof, showPending }) {
  const rows = DATA.timeline.filter((r) => showPending || r.status !== 'pending').slice().sort((a, b) => (a.date < b.date ? -1 : a.date > b.date ? 1 : 0));
  const t = parseDate(asof);
  const next = rows.filter((r) => parseDate(r.date) >= t), past = rows.filter((r) => parseDate(r.date) < t);
  const [off, setOff] = useState(() => new Set());
  const [q, setQ] = useState('');
  const places = LANES.filter((l) => next.some((r) => r.lane === l));
  const needle = q.trim().toLowerCase();
  const picked = new Set(places.filter((l) => !off.has(l)));
  const pick = (set) => setOff(new Set(LANES.filter((l) => !set.has(l))));
  const shown = next.filter((r) => picked.has(r.lane)
    && (!needle || (r.event + ' ' + r.lane + ' ' + KIND_LABEL[r.kind]).toLowerCase().includes(needle)));
  return (
    <div className="fr-stack">
      <h1 className="fr-title">Policy Timeline</h1>
      <Tiles asof={asof} />
      <div className="fr-section">
        <Chart rows={rows} asof={asof} />
        <p className="fr-legend">
          <span><Swatch kind="signed" /> Signed</span>
          <span><Swatch kind="effect" /> Takes effect</span>
          <span><Swatch kind="other" /> Other step</span>
          {showPending && <span><Swatch kind="effect" pending /> Proposed (dashed)</span>}
          <span>Numbers mark several dates close together</span>
        </p>
      </div>
      <div className="fr-section">
        <h2 className="fr-h2">Events after selected date</h2>
        {next.length ? (
          <>
            <div className="fr-filters">
              <MultiSelect id="tl-where" label="Where" allText="Everywhere" float
                options={places.map((l) => ({ key: l, label: l, count: next.filter((r) => r.lane === l).length }))}
                selected={picked} onChange={pick} />
              <input type="search" className="fr-input fr-search" placeholder="Search events" aria-label="Search events after the selected date" value={q} onChange={(e) => setQ(e.target.value)} />
            </div>
            {shown.length ? <DateTable rows={shown} /> : <p className="fr-note">No events match. Try other places or another search term.</p>}
            <p className="fr-count">Showing {shown.length} of {next.length}</p>
          </>
        ) : <p className="fr-note">No dates on record after this one.</p>}
      </div>
      <details className="fr-details">
        <summary>Before the selected date ({past.length})</summary>
        <DateTable rows={past} past />
      </details>
    </div>
  );
}
