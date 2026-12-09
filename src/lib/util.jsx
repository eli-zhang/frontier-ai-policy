import { parseDate } from './rules.js';

const MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
export function shortDate(s) {
  const t = parseDate(s);
  if (t === null) return '';
  const d = new Date(t);
  return MON[d.getUTCMonth()] + ' ' + d.getUTCDate() + ', ' + d.getUTCFullYear();
}
export function todayIso() {
  const n = new Date();
  const p = (v) => (v < 10 ? '0' : '') + v;
  return n.getFullYear() + '-' + p(n.getMonth() + 1) + '-' + p(n.getDate());
}
export const bySort = (a, b) => (a.sort || 0) - (b.sort || 0);

// Shows "10^26" as 10 with a superscript.
export function Rich({ text }) {
  const parts = String(text == null ? '' : text).split(/10\^(\d+)/);
  return parts.map((p, i) => (i % 2 ? <span key={i}>10<sup>{p}</sup></span> : p));
}

export function ExtLink({ url, children }) {
  if (/^https?:\/\//.test(url || '')) return <a href={url} target="_blank" rel="noopener noreferrer">{children}</a>;
  return <span>{children}</span>;
}
