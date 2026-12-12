import laws from '../data/laws.json';
import filings from '../data/filings.json';
import powers from '../data/powers.json';
import timeline from '../data/timeline.json';
import sources from '../data/sources.json';
import { parseDate, lawState } from './rules.js';

export const DATA = { laws: laws.rows, filings: filings.rows, powers: powers.rows, timeline: timeline.rows, sources: sources.rows };

export const byId = (id) => DATA.laws.find((l) => l.id === id);
export const reportingLaws = () => DATA.laws.filter((l) => l.grp === 'reporting').sort((a, b) => a.sort - b.sort);
export const checkedPending = () => DATA.laws
  .filter((l) => l.grp === 'pending' && ['tfaia', 'ca_ab1', 'hr9477', 'safe_ai'].includes(l.family))
  .sort((a, b) => a.sort - b.sort);

// Headline numbers for a given date.
export function summary(asofIso) {
  const t = parseDate(asofIso);
  const states = DATA.laws.filter((l) => l.grp === 'reporting' && l.level === 'State');
  const live = states.filter((l) => parseDate(l.starts) !== null && parseDate(l.starts) <= t);
  const wait = states.filter((l) => parseDate(l.starts) !== null && parseDate(l.starts) > t);
  const hours = live.map((l) => l.deadline_hours).filter((v) => typeof v === 'number');
  const fast = hours.length ? Math.min(...hours) : null;
  const eu = DATA.laws.find((l) => l.id === 'eu_aia');
  const names = (list) => list.map((l) => l.jurisdiction).join(', ');
  return {
    live, wait,
    nextStart: wait.map((l) => l.starts).sort()[0] || '',
    fastValue: fast === null ? null : (fast <= 72 ? fast : fast / 24),
    fastUnit: fast === null ? '' : (fast <= 72 ? 'hours' : 'days'),
    fastNames: fast === null ? 'No state law active on this date' : names(live.filter((l) => l.deadline_hours === fast)),
    liveNames: names(live) || 'None',
    waitNames: names(wait) || 'None',
    stateExp: states[0] ? states[0].compute_exp : 26,
    euExp: eu ? eu.compute_exp : 25
  };
}

// Active / not yet / pending, for a law on a given date.
export function lawGroup(l, asofIso) {
  const s = lawState(l, parseDate(asofIso));
  return s === 'Active' ? 'live' : s === 'Passed, not yet active' ? 'wait' : 'pending';
}
export const GROUP_LABEL = { live: 'Active', wait: 'Not yet active', pending: 'Proposed' };
