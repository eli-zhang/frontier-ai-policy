// Smoke test: load the built site in jsdom, visit every page and fail on any error.
// Usage: node test/smoke.cjs dist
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
html = html.replace('</body>', '<script>' + js.replace(/<\/script/g, '<\\/script') + '</script></body>');

let errors = 0;
const vc = new VirtualConsole();
vc.on('jsdomError', (e) => { errors++; console.error('ERROR', e.message.slice(0, 300)); });
vc.on('error', (...a) => { errors++; console.error('ERROR', a.map(String).join(' ').slice(0, 300)); });

const dom = new JSDOM(html, { runScripts: 'dangerously', pretendToBeVisual: true, virtualConsole: vc, url: 'https://example.test/' });
const w = dom.window;
w.scrollTo = () => {};
const wait = (ms) => new Promise((r) => setTimeout(r, ms));

const ROUTES = ['', 'checker', 'timeline', 'laws', 'laws-il-sb315', 'filings', 'agencies', 'agencies-eu-aia', 'sources'];

(async () => {
  await wait(150);
  for (const r of ROUTES) {
    w.location.hash = r;
    await wait(60);
    const h1 = w.document.querySelector('h1');
    const title = h1 ? h1.textContent.trim() : '(no h1)';
    if (!h1) errors++;
    console.log(`#${r || '(home)'}: ${title}`);
  }
  // Open the checker results on the home page.
  w.location.hash = '';
  await wait(60);
  const go = w.document.querySelector('.fr-btn-go');
  if (go) { go.click(); await wait(30); }
  console.log('checker results:', w.document.querySelectorAll('.fr-result').length);
  console.log(errors ? `FAILED with ${errors} error(s)` : 'OK');
  process.exit(errors ? 1 : 0);
})();
