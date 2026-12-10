const L = require('../lib');
const tabs = (on) => `<div class="row" style="gap:14px;border-bottom:1px solid var(--line2);padding-bottom:6px">${['Open · 7', 'Done recently · 4', 'Dismissed · 12'].map((t, i) => i === on ? `<b style="border-bottom:2px solid var(--accent);padding-bottom:5px;margin-bottom:-7px">${t}</b>` : `<span class="g2">${t}</span>`).join('')}</div>`;
const pan = (h) => `<div class="win" style="width:360px"><div class="insp" style="width:auto;border:0"><div class="ih">Pending<span class="sp"></span><span class="mut">✕</span></div><div class="ib2">${h}</div></div></div>`;
const done = pan(`${tabs(1)}
${L.card('<span class="dot"></span>Wish · done by the text · Monday', '<div class="mut" style="text-decoration:line-through">Kit must mention the ledger before chapter 5.</div>' + L.qt('“It’s green,” Kit said. “The other book.”') + '<div class="mut sm">Ch. 4 · The quay</div>', L.btn('Show') + L.btn('Undo: it is not done'))}
${L.card('<span class="dot"></span>Typo · fixed by you · Monday', '<div><span class="del">Lnea</span> <span class="ins">Lena</span></div>', L.btn('Show', 'q'))}
${L.card('<span class="dot"></span>Contradiction · gone · Sunday', '<div class="g2">The two passages about the ferry time now agree.</div>', L.btn('Show', 'q'))}
<div class="mut sm">Kept 30 days, then only in History.</div>`);
const dis = pan(`${tabs(2)}
${L.card('Dismissed by you · 2 Dec', '<div>Possible contradiction: Vega’s age (34 / “nearly forty”).</div><div class="mut sm">Hides any new point about <b>Vega · age</b>.</div>', L.btn('Bring it back'))}
${L.card('Don’t suggest this kind · 28 Nov', '<div><b>Worth a look: appearance</b>, whole book.</div>', L.btn('Suggest it again'))}
${L.card('Dismissed by you · 20 Nov', '<div>Marta: “Too slow?” on ch. 1, paragraph 1.</div>', L.btn('Bring it back'))}
<div class="mut sm">Dismissals are yours and are kept with the book. A rebuild of the Index never brings a dismissed point back.</div>`);
const ask = `<div style="width:420px" class="col">${L.lbl('When Libreto is not sure, it asks (one line above the text)', `<div class="toast" style="position:static;transform:none;white-space:normal">Is the wish “the bar closes for good” done in this scene? <u>Yes</u> <u>Not yet</u> <span class="x">✕</span></div>`)}
${L.lbl('When it is sure, it tells', `<div class="toast" style="position:static;transform:none;white-space:normal">Wish done: “Kit must mention the ledger…” <u>See</u> <u>Undo</u> <span class="x">✕</span></div>`)}
<div class="box"><div class="lbl">How a dismissal is matched</div>By <b>subject and kind</b>, not by wording: the same entries and the same property. So “Vega is 34 / nearly forty” dismissed once stays quiet even if the model words it differently next month. A new point about Vega’s <i>eyes</i> still shows.</div></div>`;
module.exports = { id: 'S20', file: 's20-pending-closed', title: 'Points that close themselves, and points you dismissed', tag: 'NEW', what: 'answers “they should appear and disappear when something is fixed” and “will it be suggested again?” (d8 S08, S27)', leg: false,
  html: L.stage(L.lbl('Done recently', done) + L.lbl('Dismissed', dis) + ask, 'gap:22px') };
