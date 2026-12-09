import { useState } from 'react';
import { Link, PAGES } from '../router.jsx';

// Sticky top bar, like the reference site's NavBar, with a menu button on narrow screens.
export default function NavBar({ page }) {
  const [open, setOpen] = useState(false);
  const links = PAGES;
  return (
    <header className="nav">
      <div className="nav-in">
        <Link to="home" className="brand" onClick={() => setOpen(false)}>
          <span className="brand-name">Frontier AI Policy</span>
        </Link>
        <nav className="nav-links" aria-label="Pages">
          {links.map((p) => (
            <Link key={p.id} to={p.id} className={'nav-link' + (page === p.id ? ' is-on' : '')} aria-current={page === p.id ? 'page' : undefined}>{p.label}</Link>
          ))}
        </nav>
        <button type="button" className={'burger' + (open ? ' is-open' : '')} aria-label="Menu" aria-expanded={open} onClick={() => setOpen(!open)}>
          <span /><span /><span />
        </button>
      </div>
      {open && (
        <nav className="nav-mobile" aria-label="Pages">
          {PAGES.map((p) => (
            <Link key={p.id} to={p.id} className={'nav-link' + (page === p.id ? ' is-on' : '')} onClick={() => setOpen(false)}>{p.label}</Link>
          ))}
        </nav>
      )}
    </header>
  );
}
