const L = require('../lib');
const cardHtml = `<div class="card" style="width:560px;padding:4px 2px;gap:8px;border:0">
<div class="row"><b style="font-size:14px">Welcome back.</b> <span class="mut">You last wrote on Tuesday, in “The back room”.</span></div>
<table class="t"><tr><td style="width:150px"><b>3 new comments by Libreto</b></td><td>1 possible contradiction (Lena and the water) · 1 reminder you asked for · 1 question about a name</td></tr>
<tr><td><b>A long job finished</b></td><td>“Compare my notes with the book”: 3 comments, 4 notes that look done</td></tr>
<tr><td><b>Marta’s review</b></td><td>arrived on Wednesday: 14 comments, 9 edits</td></tr></table>
<div class="acts">${L.btn('Go on writing', 'p')}${L.btn('Open Comments')}${L.btn('See Marta’s review')}<span class="sp"></span><span class="mut sm">Don’t show this at start ☐</span></div></div>`;
module.exports = { id: 'S09', file: 's09-coming-back', title: 'Coming back', tag: 'CHANGED', what: 'revision 2 · now a dialog · was d8 S05 · no “catch up”, no goal, no session summary: only what waits',
  html: L.stage(L.win({ center: L.page(`<h1>7. The ledger</h1><p>${L.P.a}</p><p>${L.P.b}</p><p>${L.P.c}</p><p>${L.P.d}</p>`) + '', h: 600, pend: 10, over: L.dialog('', cardHtml, '', 600) })) +
  L.legend(['A plain dialog, as you asked: no fading, no moving. At most three lines and three buttons, made by plain rules, no AI: new comments, finished long jobs, reviews that arrived.', '“Don’t show this at start” turns it off. Book ▸ Welcome back shows it at will.', 'A review stays listed here while it has open comments.']) };
