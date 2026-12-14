// A small router with clean addresses: / (the Laws page), /laws/ca-sb53, /explorer, /timeline and so on.
// Inside the code a route is still named "page" or "page-sub" (laws-ca-sb53);
// toPath() turns that name into an address.
//
// The Claude artifact preview cannot serve paths other than its own, so a build made
// with VITE_ROUTER=hash keeps the old #name addresses there.
import { useEffect, useState } from 'react';

export const PAGES = [
  { id: 'laws', label: 'Frontier AI Laws' },
  { id: 'explorer', label: 'Incident Explorer' },
  { id: 'timeline', label: 'Timeline' },
  { id: 'filings', label: 'Required filings' },
  { id: 'agencies', label: 'Agency powers' },
  { id: 'sources', label: 'Sources' }
];
const IDS = PAGES.map((p) => p.id);
// The page shown at the site's root address.
const HOME = 'laws';
const EVT = 'fr-route';
const HASH = import.meta.env.VITE_ROUTER === 'hash';

// "laws-ca-sb53" -> { page: "laws", sub: "ca-sb53" }; anything unknown is the home page.
function split(name) {
  const dash = name.indexOf('-');
  const page = dash < 0 ? name : name.slice(0, dash);
  const sub = dash < 0 ? '' : name.slice(dash + 1);
  // Old links to the checker, from when it was the home page.
  if (page === 'checker') return { page: 'explorer', sub: '' };
  return IDS.includes(page) ? { page, sub } : { page: HOME, sub: '' };
}

// Route name -> address.
export function toPath(name) {
  const { page, sub } = split(String(name || ''));
  // The home page with nothing selected is the root address; a selected law keeps /laws/<law>.
  const home = page === HOME && !sub;
  if (HASH) return home ? '#' : '#' + page + (sub ? '-' + sub : '');
  return home ? '/' : '/' + page + (sub ? '/' + sub : '');
}

function readHash() {
  try { return decodeURIComponent(window.location.hash.slice(1)); } catch (e) { return ''; }
}

function parse() {
  if (HASH) return split(readHash());
  // Old #name links (from before clean addresses) move to the matching path.
  const old = readHash();
  if (old && /^[a-z]/.test(old)) {
    const target = toPath(old);
    try { window.history.replaceState(null, '', target); } catch (e) { /* ignore */ }
    return split(old);
  }
  const parts = window.location.pathname.replace(/^\/+|\/+$/g, '').split('/').filter(Boolean);
  if (!parts.length || parts[0] === 'index.html') return { page: HOME, sub: '' };
  return split(parts[0] + (parts[1] ? '-' + parts[1] : ''));
}

export function useRoute() {
  const [route, setRoute] = useState(parse);
  useEffect(() => {
    const on = () => setRoute(parse());
    window.addEventListener('popstate', on);
    window.addEventListener('hashchange', on);
    window.addEventListener(EVT, on);
    return () => {
      window.removeEventListener('popstate', on);
      window.removeEventListener('hashchange', on);
      window.removeEventListener(EVT, on);
    };
  }, []);
  return route;
}

function go(name, replace) {
  const target = toPath(name);
  try {
    if (HASH && target === '#') window.history[replace ? 'replaceState' : 'pushState'](null, '', window.location.pathname + window.location.search);
    else window.history[replace ? 'replaceState' : 'pushState'](null, '', target);
  } catch (e) { /* ignore */ }
  window.dispatchEvent(new Event(EVT));
}

// Go to a page, adding a history entry.
export const navigate = (name) => go(name, false);

// Replace the current address without adding a history entry (used for selections).
export const replaceRoute = (name) => go(name, true);

export function Link({ to, className, children, onClick, ...rest }) {
  const click = (e) => {
    if (onClick) onClick(e);
    if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    e.preventDefault();
    navigate(to);
  };
  return <a href={toPath(to)} className={className} onClick={click} {...rest}>{children}</a>;
}

// Jump to the top when the page changes.
export function ScrollToTop({ page }) {
  useEffect(() => { window.scrollTo(0, 0); }, [page]);
  return null;
}

export const slugOf = (id) => String(id).replace(/_/g, '-');
