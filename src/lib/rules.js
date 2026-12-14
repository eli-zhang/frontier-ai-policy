// Rules used by the scenario checker. Each law row names a "family" of rules.
  function parseDate(s) {
    if (!s) return null;
    var p = String(s).split('-');
    if (p.length < 3) return null;
    return Date.UTC(+p[0], +p[1] - 1, +p[2]);
  }
  var MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  function longDate(s) {
    var t = parseDate(s);
    if (t === null) return '';
    var d = new Date(t);
    return MONTHS[d.getUTCMonth()] + ' ' + d.getUTCDate() + ', ' + d.getUTCFullYear();
  }
  function hurt(i) { return i.people === 'injury' || i.people === 'death' || i.people === 'mass'; }
  function mass(i) { return i.people === 'mass' || i.property === 'over1b'; }
  function anyEvent(i) { return i.loc || i.weights || i.deception || i.cyber || i.cbrn || i.nearmiss; }

  // The four-part definition shared by California, New York and Illinois.
  function prongs(i) {
    var hits = [];
    if (i.weights && hurt(i)) hits.push('Model weights were accessed, changed or taken without permission, and death or bodily injury resulted.');
    if (mass(i) && (i.loc || i.cyber || i.cbrn)) hits.push('A catastrophic risk came true: more than 50 people killed or seriously injured, or more than $1 billion in damage, in one incident.');
    if (i.loc && hurt(i)) hits.push('The developer lost control of the model, and that caused death or bodily injury.');
    if (i.deception && !i.intest && i.catrisk) hits.push('The model used deceptive techniques to get around its developer’s controls or monitoring, in a way that shows materially increased catastrophic risk. This rule needs no injury.');
    return hits;
  }

  function whyNot(i) {
    var r = [];
    if (!anyEvent(i)) r.push('Tick at least one box under “What happened”.');
    if (i.loc && !hurt(i)) r.push('Loss of control counts only when it causes death or bodily injury. You said no one was hurt.');
    if (i.weights && !hurt(i)) r.push('Stolen or altered model weights count only when death or bodily injury results.');
    if (i.deception && i.intest) r.push('Deception inside a test built to draw out that behavior does not count.');
    else if (i.deception && !i.catrisk) r.push('Deceiving the developer counts only when it shows materially increased catastrophic risk. You said it does not.');
    if ((i.cyber || i.cbrn) && !mass(i)) r.push('A cyberattack, serious crime or weapons help by the model counts only when the harm is catastrophic: more than 50 people killed or seriously injured, or more than $1 billion in damage.');
    if (i.property === 'under1b') r.push('Property damage alone counts only above $1 billion.');
    if (i.nearmiss) r.push('Near misses do not have to be reported.');
    if (i.loc && !i.deception) r.push('If the model also used deception to get around controls or monitoring, tick that box. That rule needs no injury.');
    return r;
  }

  function out(code, extra) {
    var o = { code: code, deadline: '', recipient: '', reasons: [], notes: [], also: [] };
    for (var k in extra) o[k] = extra[k];
    return o;
  }

  function evalTfaia(law, i) {
    var pending = law.status_base !== 'Enacted';
    var place = law.jurisdiction;
    if (!pending && i.where && i.where[law.nexus] === false) {
      return out('out', { reasons: ['You said the model is not developed, deployed or operated in ' + place + '.'] });
    }
    var start = parseDate(law.starts), when = parseDate(i.date);
    if (start !== null && when !== null && when < start) {
      return out(pending ? 'wouldearly' : 'early', { reasons: [pending
        ? 'Even if this passes, it would not be active on that date. It would start around ' + longDate(law.starts) + '.'
        : 'This law is not active on that date. It starts ' + longDate(law.starts) + '.'], notes: pending ? [law.status_note] : [] });
    }
    var low25 = law.compute_exp === 25;
    if (low25 ? i.compute === 'lt25' : i.compute !== 'gt26') {
      var rs = ['The model was trained with 10^' + (low25 ? 25 : 26) + ' operations or fewer, so it is not a “frontier model” here. Incidents on smaller models do not have to be reported.'];
      if (law.id === 'ca_sb53') rs.push('California encourages, but does not require, reports about smaller models.');
      return out('out', { reasons: rs });
    }
    var hits = prongs(i);
    if (hits.length) {
      var o = out(pending ? 'would' : 'yes', { deadline: law.deadline, dshort: law.deadline_short, recipient: law.recipient, reasons: hits });
      if (i.imminent && law.imminent) o.also.push(law.imminent);
      if (!pending && !i.large && (law.id === 'ca_sb53' || law.id === 'ny_raise')) {
        o.notes.push('Every frontier developer must report, large or not. But this law’s penalty section names only large frontier developers.');
      }
      if (pending) o.notes.push(law.status_note);
      return o;
    }
    if (mass(i)) {
      return out('maybe', { deadline: law.deadline, recipient: law.recipient, reasons: [
        'The harm is at the catastrophic level. It counts only if the model gave expert-level help with a chemical, biological, radiological or nuclear weapon, carried out a cyberattack or serious crime without meaningful human oversight, or evaded control. Tick what happened above.'] });
    }
    var no = out(pending ? 'wouldnot' : 'no', { reasons: whyNot(i) });
    if (pending) no.notes.push(law.status_note);
    return no;
  }

  function evalEu(law, i) {
    if (i.where && i.where.eu === false) return out('out', { reasons: ['You said the model is not offered in the European Union.'] });
    var start = parseDate(law.starts), when = parseDate(i.date);
    if (start !== null && when !== null && when < start) return out('early', { reasons: ['These duties began ' + longDate(law.starts) + '.'] });
    if (i.internal) return out('out', { reasons: ['The EU duties attach to models placed on the EU market. A model used only inside the company is generally outside them.'] });
    if (i.compute === 'lt25') return out('out', { reasons: ['Below 10^25 operations a model is not presumed to have systemic risk. The Commission can still designate a smaller model.'] });
    var cats = [];
    if (i.infra) cats.push({ d: 2, sure: true, t: 'serious, irreversible disruption of critical infrastructure (2 days)' });
    if (i.weights || i.cyber) cats.push({ d: 5, sure: true, t: 'a serious cybersecurity breach, such as stolen model weights or a cyberattack (5 days)' });
    if (i.people === 'death' || i.people === 'mass') cats.push({ d: 10, sure: true, t: 'the death of a person (10 days)' });
    if (i.people === 'injury') cats.push({ d: 15, sure: false, t: 'serious harm to a person’s health (15 days)' });
    if (i.property === 'over1b') cats.push({ d: 15, sure: true, t: 'serious harm to property or the environment (15 days)' });
    if (i.property === 'under1b') cats.push({ d: 15, sure: false, t: 'serious harm to property or the environment (15 days)' });
    var notes = ['The day counts come from the voluntary Code of Practice that most leading developers signed. The Act itself says “without undue delay”.'];
    if (when !== null && when < Date.UTC(2027, 7, 2)) notes.push('Models already on the EU market before August 2, 2025 have until August 2, 2027 to comply.');
    if (!cats.length) {
      var rs = ['The EU duty covers “serious incidents”: death or serious harm to health, serious disruption of critical infrastructure, serious harm to property or the environment, a breach of fundamental rights, or a serious cybersecurity breach. Nothing you ticked is one of these.'];
      if (i.loc) rs.push('Loss of control with no harm and no cybersecurity breach is not a serious incident under these rules.');
      return out('no', { reasons: rs, notes: notes });
    }
    var min = cats[0].d, sure = false, list = [];
    cats.forEach(function (c) { if (c.d < min) min = c.d; if (c.sure) sure = true; list.push(c.t); });
    var o = out(sure ? 'yes' : 'maybe', { deadline: min + ' days for the first report', dshort: min + ' days', recipient: law.recipient, notes: notes });
    o.reasons.push((sure ? 'This counts as a serious incident: ' : 'This counts if the harm is serious: ') + list.join('; ') + '.');
    o.also.push('Send updates at least every 4 weeks, and a final report within 60 days of resolving the incident.');
    return o;
  }

  function evalCaProposal(law, i) {
    var base = { deadline: law.deadline, dshort: law.deadline_short, recipient: law.recipient, notes: [law.status_note] };
    var small = i.compute !== 'gt26';
    var hits = prongs(i);
    var o;
    if (i.loc || i.weights || hits.length) {
      o = out(small ? 'wouldmaybe' : 'would', base);
      if (i.loc) o.reasons.push('Loss of control would count even with no injury.');
      if (i.weights) o.reasons.push('Stolen or copied model weights, and attempts, would count even with no injury.');
      if (!i.loc && !i.weights) o.reasons = hits.slice();
      if (small) o.reasons.push('For a model under 10^26 operations, this would apply only if the model can take substantial steps toward catastrophic harm.');
      return o;
    }
    if (i.nearmiss) return out('voluntary', { recipient: law.recipient, reasons: ['A voluntary channel for near misses is recommended.'], notes: [law.status_note] });
    return out('wouldmaybe', { reasons: ['The recommendations do not say how this kind of event would be treated.'], notes: [law.status_note] });
  }

  function evalHr9477(law, i) {
    if (i.loc || i.weights || i.deception || i.cyber || i.cbrn || i.nearmiss) {
      return out('wouldlikely', { deadline: law.deadline, dshort: law.deadline_short, recipient: law.recipient,
        reasons: ['The bill lists a model evading oversight or resisting shutdown, theft or attempted theft of weights, offensive cyber capability, weapons uplift and near misses. Which models are covered would be set later by Commerce Department rule.'],
        notes: [law.status_note] });
    }
    return out('wouldmaybe', { reasons: ['Tick at least one box under “What happened”.'], notes: [law.status_note] });
  }

  // California AB 1 (ASSURE Act), as introduced December 7, 2026.
  function evalCaAb1(law, i) {
    var notes = [law.status_note];
    var start = parseDate(law.starts), when = parseDate(i.date);
    if (start !== null && when !== null && when < start) {
      return out('wouldearly', { reasons: ['Even if this passes, its reporting duties would not apply on that date. They would start around ' + longDate(law.starts) + '.'], notes: notes });
    }
    var base = { deadline: law.deadline, dshort: law.deadline_short, recipient: law.recipient, notes: notes };
    var sure = [], maybe = [];
    // Resisting shutdown, weakening safeguards and self-copying do not count inside an evaluation designed to draw them out.
    if (i.loc) (i.intest ? maybe : sure).push(i.intest
      ? 'Loss of control (resisting shutdown or copying itself) counts with no injury, unless it happened inside an evaluation designed to draw out that behavior.'
      : 'Loss of control would count even with no injury: resisting shutdown, or copying itself to outside systems.');
    if (i.weights) sure.push('Unauthorized access to, change of or transfer of unreleased model weights would count, with no injury needed.');
    if (i.cyber) sure.push('Impairing a computer system the developer does not own would count.');
    if (i.deception) (i.intest ? maybe : sure).push(i.intest
      ? 'Weakening safeguards by concealing actions or deceiving people counts, unless it happened inside an evaluation designed to draw out that behavior.'
      : 'Weakening safeguards by concealing actions or deceiving people would count, with no injury needed.');
    if (hurt(i)) sure.push('Death or serious physical injury to even one person would count.');
    if (i.property === 'over1b') sure.push('Property damage at this scale would count (the bill’s dollar line is still blank, but well below this).');
    if (i.nearmiss) sure.push('A near miss would count: an event that was substantially likely to become a critical safety incident without timely intervention.');
    if (i.cbrn && !sure.length) maybe.push('Weapons help is a “dangerous capability”. It is an incident if it led to harm or nearly did; otherwise it may not be.');
    if (i.property === 'under1b' && !sure.length) maybe.push('Property damage counts above an amount the introduced text leaves blank.');
    var small = i.compute === 'lt25';
    if (small) {
      if (!sure.length && !maybe.length) return out('wouldnot', { reasons: ['Tick at least one box under “What happened”.'], notes: notes });
      var o1 = out('wouldmaybe', base);
      o1.reasons = ['Below 10^25 operations, the model would be covered only if it has dangerous capabilities.'].concat(sure, maybe);
      return o1;
    }
    if (sure.length) {
      var o = out('would', base);
      o.reasons = sure.concat(maybe);
      if (i.imminent && law.imminent) o.also.push(law.imminent);
      o.also.push('Tell any third party materially affected by the incident within 48 hours.');
      o.also.push('Publish the report on the developer’s website within 30 days, with redactions allowed.');
      return o;
    }
    if (maybe.length) { var m = out('wouldmaybe', base); m.reasons = maybe; return m; }
    return out('wouldnot', { reasons: ['Tick at least one box under “What happened”.'], notes: notes });
  }

  // Federal SAFE AI Act, discussion draft of December 2, 2026 (Title VI, Secs. 601–606).
  function evalSafeAi(law, i) {
    var notes = [law.status_note];
    var base = { deadline: law.deadline, dshort: law.deadline_short, recipient: law.recipient, notes: notes };
    if (i.compute !== 'gt26') {
      return out('wouldnot', { reasons: ['The draft covers models trained with at least 10^26 operations, or ones CAISI later names by their capabilities. This model is below that line.'], notes: notes });
    }
    var sure = [], maybe = [];
    if (i.loc) sure.push('Loss of control would count.');
    if (i.weights) sure.push('Unauthorized access to or exfiltration of model weights would count.');
    if (i.cyber) sure.push('A cyberattack would count.');
    if (i.deception) {
      if (i.intest) maybe.push('Deceptive interference with safety research counts when it happens outside an evaluation. Inside a test it may not.');
      else sure.push('Deceptive interference with safety research would count.');
    }
    if (hurt(i)) sure.push('Death or serious physical injury would count.');
    if (i.property === 'over1b') sure.push('Property damage above $500,000 would count.');
    if (i.property === 'under1b') maybe.push('Property damage counts if it is above $500,000.');
    if (i.infra) sure.push('Effects on critical infrastructure would count.');
    if (i.cbrn && !sure.length) maybe.push('Weapons help counts if it caused harm, or if it crossed a capability threshold in the developer’s own safety framework.');
    if (i.nearmiss && !sure.length) maybe.push('Near misses are not listed on their own, though CAISI could add them by rule.');
    if (sure.length) {
      var o = out('would', base);
      o.reasons = sure.concat(maybe);
      if (i.imminent && law.imminent) o.also.push(law.imminent);
      o.also.push('Tell affected third parties within 72 hours, and send CAISI a root-cause report within 60 days.');
      return o;
    }
    if (maybe.length) { var m = out('wouldmaybe', base); m.reasons = maybe; return m; }
    return out('wouldnot', { reasons: ['None of the draft’s incident types matches what you selected.'], notes: notes });
  }

  function evaluate(law, i) {
    if (law.family === 'tfaia') return evalTfaia(law, i);
    if (law.family === 'eu') return evalEu(law, i);
    if (law.family === 'ca_proposal') return evalCaProposal(law, i);
    if (law.family === 'ca_ab1') return evalCaAb1(law, i);
    if (law.family === 'hr9477') return evalHr9477(law, i);
    if (law.family === 'safe_ai') return evalSafeAi(law, i);
    return out('info', { deadline: law.deadline, recipient: law.recipient, reasons: [law.trigger], notes: [law.status_note] });
  }

  var LABELS = {
    yes: 'Report required', maybe: 'Depends', no: 'No report required', out: 'Not covered', early: 'Not active yet',
    would: 'Would be required', wouldnot: 'Would not be required', wouldmaybe: 'Would depend on details', wouldlikely: 'Likely required',
    wouldearly: 'Would not apply yet', voluntary: 'Voluntary', info: 'Proposed'
  };
  var SHORT = {
    yes: 'Yes', maybe: 'Depends', no: 'No', out: 'Not covered', early: 'Not active',
    would: 'Would be', wouldnot: 'Would not', wouldmaybe: 'Depends', wouldlikely: 'Likely', wouldearly: 'Not yet', voluntary: 'Voluntary', info: 'Proposed'
  };

  function lawState(law, now) {
    if (law.status_base !== 'Enacted') return law.status_base;
    var s = parseDate(law.starts);
    if (s === null) return 'Enacted';
    return s <= now ? 'Active' : 'Passed, not yet active';
  }

export { evaluate, parseDate, longDate, LABELS, SHORT, lawState };
