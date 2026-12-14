import { useEffect, useState } from 'react';

const SIZES = [5, 10, 25, 0]; // 0 = all

// Splits a list into pages. Starts on the page holding `startIndex` (the selected row), and
// returns to that page whenever `resetKey` changes (for example when a filter changes).
export function usePaged(items, resetKey, startIndex = 0) {
  const [size, setSize] = useState(5);
  const [page, setPage] = useState(() => (startIndex > 0 ? Math.floor(startIndex / 5) + 1 : 1));
  const [lastKey, setLastKey] = useState(resetKey);
  useEffect(() => {
    if (resetKey !== lastKey) { setLastKey(resetKey); setPage(startIndex > 0 ? Math.floor(startIndex / (size || items.length || 1)) + 1 : 1); }
  }, [resetKey, lastKey, startIndex, size, items.length]);
  const per = size || items.length || 1;
  const pages = Math.max(1, Math.ceil(items.length / per));
  const cur = Math.min(page, pages);
  const from = (cur - 1) * per;
  return {
    rows: items.slice(from, from + per),
    page: cur, pages, size, total: items.length, from,
    setPage,
    setSize: (n) => { setSize(n); setPage(1); },
  };
}

export function Pager({ p, label = 'results', id }) {
  if (!p.total) return null;
  const first = p.from + 1;
  const last = p.from + p.rows.length;
  return (
    <nav className="fr-pager" aria-label={'Pages of ' + label}>
      <p className="fr-pager-count" aria-live="polite">{first === 1 && last === p.total ? `Showing all ${p.total}` : `Showing ${first}–${last} of ${p.total}`}</p>
      <label className="fr-pager-size" htmlFor={id + '-size'}>Show
        <select id={id + '-size'} className="fr-input" value={p.size} onChange={(e) => p.setSize(Number(e.target.value))}>
          {SIZES.map((n) => <option key={n} value={n}>{n || 'All'}</option>)}
        </select>
      </label>
      {p.pages > 1 && (
        <div className="fr-pager-nav">
          <button type="button" className="fr-btn" disabled={p.page <= 1} onClick={() => p.setPage(p.page - 1)}>Previous</button>
          <span className="fr-pager-of">Page {p.page} of {p.pages}</span>
          <button type="button" className="fr-btn" disabled={p.page >= p.pages} onClick={() => p.setPage(p.page + 1)}>Next</button>
        </div>
      )}
    </nav>
  );
}
