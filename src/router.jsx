// A small hash router. The host keeps only a plain #name in the address,
// so routes are #checker, #laws, #laws-ca-sb53 and so on (no #/paths).
import { useEffect, useState } from 'react';

export const PAGES = [
  { id: 'home', label: 'Dashboard' },
  { id: 'timeline', label: 'Timeline' },
  { id: 'laws', label: 'Laws' },
  { id: 'filings', label: 'Required filings' },
  { id: 'agencies', label: 'Agency powers' },
  { id: 'sources', label: 'Sources' }
];
const IDS = PAGES.map((p) => p.id);
const EVT = 'fr-route';

function parse() {
  let h = '';
  try { h = decodeURIComponent(window.location.hash.slice(1)); } catch (e) { h = ''; }
  const dash = h.indexOf('-');
  const page = dash < 0 ? h : h.slice(0, dash);
  const sub = dash < 0 ? '' : h.slice(dash + 1);
  if (page === 'checker') return { page: 'home', sub: 'checker' };
  return IDS.includes(page) ? { page, sub } : { page: 'home', sub: '' };
}

export function useRoute() {
  const [route, setRoute] = useState(parse);
  useEffect(() => {
    const on = () => setRoute(parse());
    window.addEventListener('hashchange', on);
    window.addEventListener(EVT, on);
    return () => { window.removeEventListener('hashchange', on); window.removeEventListener(EVT, on); };
  }, []);
  return route;
}

// Replace the current address without adding a history entry (used for selections).
export function replaceRoute(name) {
  try { window.history.replaceState(null, '', '#' + name); } catch (e) { /* ignore */ }
  window.dispatchEvent(new Event(EVT));
}

export function Link({ to, className, children, onClick, ...rest }) {
  return <a href={'#' + to} className={className} onClick={onClick} {...rest}>{children}</a>;
}

// Like the reference site's ScrollToTop: jump to the top when the page changes.
export function ScrollToTop({ page }) {
  useEffect(() => { window.scrollTo(0, 0); }, [page]);
  return null;
}

export const slugOf = (id) => String(id).replace(/_/g, '-');
