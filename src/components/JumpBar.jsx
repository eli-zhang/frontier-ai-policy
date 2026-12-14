import { useEffect, useState } from 'react';
import { createPortal } from 'react-dom';

// On a narrow screen the detail panel sits below the table, so picking a row changes nothing in
// view. Once a row has been picked, this bar is pinned to the bottom of the screen: it names what
// is showing and jumps down to it. It goes away as soon as the panel itself is on screen, and it
// never shows on a wide screen, where the panel sits beside the table.
//
//   show      true once the reader has picked a row
//   name      what is showing, for example "Cal OES"
//   label     the button's words, for example "Jump to agency info"
//   listRef   the column that holds the table
//   panelRef  the detail panel
export default function JumpBar({ show, name, label, listRef, panelRef }) {
  const [below, setBelow] = useState(false);
  useEffect(() => {
    if (!show) { setBelow(false); return undefined; }
    let frame = 0;
    const check = () => {
      frame = 0;
      const list = listRef.current;
      const panel = panelRef.current;
      if (!list || !panel) { setBelow(false); return; }
      const l = list.getBoundingClientRect();
      const p = panel.getBoundingClientRect();
      const stacked = p.top >= l.bottom - 1;
      // "Below" means the panel has not come into view yet: at most a sliver of its top shows.
      setBelow(stacked && p.top > window.innerHeight - 96);
    };
    const queue = () => { if (!frame) frame = window.requestAnimationFrame(check); };
    check();
    window.addEventListener('scroll', queue, { passive: true });
    window.addEventListener('resize', queue);
    return () => {
      if (frame) window.cancelAnimationFrame(frame);
      window.removeEventListener('scroll', queue);
      window.removeEventListener('resize', queue);
    };
  }, [show, name, listRef, panelRef]);

  if (!show || !below) return null;
  const jump = () => {
    const panel = panelRef.current;
    if (!panel) return;
    const calm = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    try { panel.scrollIntoView({ behavior: calm ? 'auto' : 'smooth', block: 'start' }); } catch (e) { panel.scrollIntoView(); }
    try { panel.focus({ preventScroll: true }); } catch (e) { /* ignore */ }
  };
  // The page body sits in a size container, which would trap a fixed bar inside it, so the bar is
  // attached to the document itself.
  return createPortal(
    <div className="fr-jump">
      <p className="fr-jump-text" role="status">
        <span className="fr-jump-label">Showing</span>
        <span className="fr-jump-name">{name}</span>
      </p>
      <button type="button" className="fr-jump-btn" onClick={jump}>
        {label}
        <svg aria-hidden="true" width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M8 3v10M3.5 8.5 8 13l4.5-4.5" /></svg>
      </button>
    </div>,
    document.body
  );
}
