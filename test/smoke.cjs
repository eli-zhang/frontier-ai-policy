// Smoke test: load the built site in jsdom, visit every page and fail on any error.
// Usage: node test/smoke.cjs dist        (add --hash for a VITE_ROUTER=hash build)
const { JSDOM, VirtualConsole } = require('jsdom');
const fs = require('fs');
const path = require('path');

const dist = process.argv[2] || 'dist';
let html = fs.readFileSync(path.join(dist, 'index.html'), 'utf8');
html = html.replace(/<script type="module" crossorigin src="[^"]+"><\/script>/, '');
const js = fs.readdirSync(path.join(dist, 'assets'))
  .filter((f) => f.endsWith('.js'))
  .map((f) => fs.readFileSync(path.join(dist, 'assets', f), 'utf8'))
  .join('\n');
// A function replacer, so a "$&" or "$'" in the minified code is inserted literally.
html = html.replace('</body>', () => '<script>' + js.replace(/<\/script/g, '<\\/script') + '</script></body>');

let errors = 0;
const vc = new VirtualConsole();
vc.on('jsdomError', (e) => { errors++; console.error('ERROR', e.message.slice(0, 300)); });
vc.on('error', (...a) => { errors++; console.error('ERROR', a.map(String).join(' ').slice(0, 300)); });

const dom = new JSDOM(html, { runScripts: 'dangerously', pretendToBeVisual: true, virtualConsole: vc, url: 'https://example.test/' });
const w = dom.window;
w.scrollTo = () => {};
const wait = (ms) => new Promise((r) => setTimeout(r, ms));

// Clean addresses on the live site; a VITE_ROUTER=hash build (artifact preview) uses #name.
const HASH = process.argv.includes('--hash');
const ROUTES = ['', 'explorer', 'timeline', 'laws', 'laws/il-sb315', 'laws/ca-ab1', 'filings', 'agencies', 'agencies/eu-aia', 'sources'];
const visit = (r) => {
  if (HASH) { w.location.hash = r.replace('/', '-'); return; }
  w.history.pushState(null, '', '/' + r);
  w.dispatchEvent(new w.PopStateEvent('popstate'));
};

(async () => {
  await wait(150);
  for (const r of ROUTES) {
    visit(r);
    await wait(60);
    const h1 = w.document.querySelector('h1');
    const title = h1 ? h1.textContent.trim() : '(no h1)';
    if (!h1) errors++;
    console.log(`/${r}: ${title}`);
    // The root address is the Laws page.
    if (r === '' && title !== 'Frontier AI Laws') { errors++; console.error('ERROR the home page is not the Laws page'); }
  }
  if (!HASH) {
    // Nav links must point at clean addresses and move without a reload.
    const hrefs = [...w.document.querySelectorAll('a.nav-link')].map((a) => a.getAttribute('href'));
    if (hrefs.some((h) => h.startsWith('#'))) { errors++; console.error('ERROR nav links still use #', hrefs); }
    w.document.querySelector('a.nav-link[href="/timeline"]').click();
    await wait(60);
    if (w.location.pathname !== '/timeline') { errors++; console.error('ERROR nav click went to', w.location.pathname); }
    // An old #name link moves to its path.
    w.history.pushState(null, '', '/#laws-ca-sb53');
    w.dispatchEvent(new w.PopStateEvent('popstate'));
    await wait(60);
    console.log('old #laws-ca-sb53 ->', w.location.pathname + w.location.hash);
    if (w.location.pathname !== '/laws/ca-sb53' || w.location.hash) errors++;
  }
  // Open the checker results on the Incident Explorer page.
  visit('explorer');
  await wait(60);
  const go = w.document.querySelector('.fr-btn-go');
  if (go) { go.click(); await wait(30); }
  console.log('checker results:', w.document.querySelectorAll('.fr-result').length);
  console.log(errors ? `FAILED with ${errors} error(s)` : 'OK');
  process.exit(errors ? 1 : 0);
})();
