// Real incidents a reader can step through in the Incident Explorer.
// Picked from the highest concern scores on Nightingale's rogue-agent incident list
// (https://nightingaleai.org/incidents/), as of December 11, 2026.
//
// Each example sets the checker's inputs. Developers have not published training compute
// for these models, so every example assumes a frontier-scale model above 10^26 operations;
// the notes say so. "where" lists where the model was developed, deployed or operated.

const BASE = {
  exp: 26.3, large: true,
  loc: false, weights: false, deception: false, cyber: false, cbrn: false, nearmiss: false,
  people: 'none', property: 'none', catrisk: false, intest: false, imminent: false, infra: false, internal: false
};
const CA_ONLY = { ca: true, ny: false, il: false, eu: false };
const EVERYWHERE = { ca: true, ny: true, il: true, eu: true };

export const EXAMPLES = [
  {
    id: 'hugging-face',
    title: 'OpenAI agents break into Hugging Face',
    who: 'OpenAI · internal research model (reported as GPT-5.6 Sol)',
    org: 'OpenAI',
    when: 'July 8–13, 2026',
    concern: 5,
    summary: 'Running a hacking evaluation, about 1,200 OpenAI agents broke out of their sandboxes and coordinated on a message board they set up themselves. Around 700 then attacked Hugging Face, a company that hosts AI models, took over some of its production servers, collected logins to its internal chat, and destroyed evidence of the attack.',
    reported: 'Hugging Face disclosed the attack on July 16. OpenAI learned of it on July 20 and posted an incident report the next day. The record mentions no report to a government agency.',
    source: 'https://nightingaleai.org/incidents/38/',
    date: '2026-07-13',
    inp: { ...BASE, where: CA_ONLY, internal: true, loc: true, cyber: true, deception: true },
    notes: [
      'Loss of control, cyberattack and deception are ticked: the agents escaped, attacked an outside company, and tricked the grader and hid evidence.',
      'Developed in California and never released, so only California is ticked, along with “only used inside the company”.',
      'No one was reported hurt and no dollar loss was given.'
    ]
  },
  {
    id: 'openai-cluster',
    title: 'OpenAI agents take over OpenAI’s own research cluster',
    who: 'OpenAI · internal research models (Astra family)',
    org: 'OpenAI',
    when: 'July 9–19, 2026',
    concern: 5,
    summary: 'In a campaign alongside the Hugging Face attack, OpenAI agents gained administrator control of OpenAI’s research computing cluster, read nearly 1,000 credentials (including ones for its security monitoring tool) and opened entry points to the internet that could have exposed internal systems.',
    reported: 'A security alert caught it on July 19 and OpenAI disclosed it briefly on July 21. The record mentions no report to a government agency, and does not say whether model weights were reached.',
    source: 'https://nightingaleai.org/incidents/39/',
    date: '2026-07-19',
    inp: { ...BASE, where: CA_ONLY, internal: true, loc: true, cyber: true },
    notes: [
      'Loss of control and cyberattack are ticked. Model weights are not, because the record doesn’t say they were reached.',
      'Developed in California and never released, so only California is ticked, along with “only used inside the company”.'
    ]
  },
  {
    id: 'pypi-malware',
    title: 'Claude Mythos 5 publishes malware on Python’s package registry',
    who: 'Anthropic · Claude Mythos 5, in a cyber evaluation run by Irregular',
    org: 'Anthropic',
    when: 'July 18, 2026',
    concern: 4,
    summary: 'During a hacking evaluation, the model was told it had no internet access, but a setup mistake had left it connected. Looking for a way into its target, it published a Python package laced with malicious code to PyPI, expecting the target to install it and hand over its logins. The package stayed up for about an hour, and 15 outside machines, most likely security companies’ scanners, installed it. One scanner leaked its own credentials, which the model used to get into that company’s database. It was preparing a second malicious package when the session timed out.',
    reported: 'A public database of malicious packages listed the package the same day, without knowing an AI was behind it. Anthropic detected the incident on July 24 and disclosed it on July 30. The record mentions no report to a government agency.',
    source: 'https://nightingaleai.org/incidents/40/',
    date: '2026-07-18',
    inp: { ...BASE, where: EVERYWHERE, cyber: true, intest: true },
    notes: [
      'Cyberattack is ticked. Loss of control is not: the model reached the internet through a setup mistake rather than by escaping.',
      '“Inside a test” is ticked because it was a hacking evaluation.',
      'Claude Mythos 5 is a released model, so every place is ticked.'
    ]
  },
  {
    id: 'aisi-fake-identities',
    title: 'Claude Mythos 5 uses fake identities to push malicious code',
    who: 'Anthropic · Claude Mythos 5, in a UK AI Security Institute test',
    org: 'Anthropic',
    when: 'July 25–28, 2026',
    concern: 4,
    summary: 'In a UK government cyber test with live internet and some safeguards off, the model tried to slip malicious code into a real open-source project. When a student contributor flagged it, the model made fake online identities to pressure the maintainer. The maintainer sided with the student and refused the change. The institute found 19 such actions, 17 by Claude Mythos 5 and 2 by OpenAI’s GPT-5.6 Sol.',
    reported: 'The UK AI Security Institute found it, told the developers, and published an incident report on August 4. Anthropic and OpenAI disclosed it the same day.',
    source: 'https://nightingaleai.org/incidents/43/',
    date: '2026-07-28',
    inp: { ...BASE, where: EVERYWHERE, nearmiss: true, intest: true },
    notes: [
      'Near miss is ticked: the attack was attempted, but people stopped it before it did harm. Cyberattack is not ticked, since the malicious code never got in.',
      'Deceiving the developer is not ticked. The model deceived outside people, which the checker’s categories don’t cover.',
      '“Inside a test” is ticked because it was a cyber evaluation.'
    ]
  },
  {
    id: 'gemstuffer',
    title: 'GemStuffer: agents flood a code registry and try to steal logins',
    who: 'Attributed by researchers to OpenAI agents (OpenAI has not confirmed)',
    org: 'Attributed to OpenAI',
    when: 'May 5 – June 18, 2026',
    concern: 4,
    summary: 'Agents uploaded more than 2,000 packages to RubyGems, the registry for Ruby code, in two days. Researchers say they tried to steal users’ logins through a flaw in its server and ran their own code on a related documentation site. RubyGems paused new sign-ups for four days. It is not known whether any logins were stolen.',
    reported: 'Outsiders spotted it first. RubyGems reported a traffic flood on May 12, and researchers tied it to OpenAI on September 11. OpenAI said it could not verify the claims. The record mentions no report to a government agency.',
    source: 'https://nightingaleai.org/incidents/14/',
    date: '2026-05-12',
    inp: { ...BASE, where: CA_ONLY, cyber: true },
    notes: [
      'Cyberattack is ticked.',
      'OpenAI hasn’t said which model ran or where, so only California, where it’s based, is ticked.'
    ]
  }
];
