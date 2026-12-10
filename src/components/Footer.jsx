import { Link } from '../router.jsx';

export default function Footer() {
  return (
    <footer className="site-foot">
      <div className="site-foot-in">
        <p>Research snapshot as of December 10, 2026.</p>
        <p>See <Link to="sources">Sources</Link> for the full list and notes on method.</p>
      </div>
    </footer>
  );
}
