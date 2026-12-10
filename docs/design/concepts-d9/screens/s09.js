const L = require('../lib');
const cardHtml = `<div class="pop card chg" style="left:50%;transform:translateX(-50%);top:26px;width:560px;padding:14px 16px;gap:8px">
<div class="row"><b style="font-size:14px">Welcome back.</b> <span class="mut">You last wrote on Tuesday, in “The back room”.</span><span class="sp"></span><span class="mut">✕</span></div>
<table class="t"><tr><td style="width:150px"><span class="dot o"></span><b>3 new in Pending</b></td><td>1 possible contradiction (Lena and the water) · 1 wish at risk · 1 question about a name</td></tr>
<tr><td><span class="dot"></span><b>2 closed by themselves</b></td><td>“Kit must mention the ledger before ch. 5”: done in chapter 4 · a typo fixed by you</td></tr>
<tr><td><b>Marta’s review</b></td><td>arrived on Wednesday: 14 comments, 9 edits</td></tr></table>
<div class="acts">${L.btn('Go on writing', 'p')}${L.btn('Open Pending')}${L.btn('See Marta’s review')}<span class="sp"></span><span class="mut sm">Don’t show this at start ☐</span></div></div>`;
module.exports = { id: 'S09', file: 's09-coming-back', title: 'Coming back', tag: 'CHANGED', what: 'was d8 S05 · no “catch up”, no goal, no session summary: only what waits',
  html: L.stage(L.win({ center: L.page(`<h1>7. The ledger</h1><p>${L.P.a}</p><p>${L.P.b}</p><p>${L.P.c}</p><p>${L.P.d}</p>`) + cardHtml, h: 600, pend: 10 })) +
  L.legend(['The card says three things at most: what is new in Pending, what closed by itself, and what arrived (a review, a finished long job).', 'It stays until ✕ or a button. It leaves with a short fade. It never comes back in the same session.', 'The cursor is already where you stopped, so “Go on writing” just closes the card. Typing also works under it: the card moves aside, it does not vanish.']) };
