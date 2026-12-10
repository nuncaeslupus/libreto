const L = require('../lib');
const st = (when, who, t, k = '') => `<div class="row" style="align-items:flex-start;gap:10px"><div class="mut sm" style="width:92px;text-align:right;flex:none;padding-top:2px">${when}<br>${who}</div><div style="width:9px;height:9px;border-radius:50%;background:var(--accent);margin-top:5px;flex:none"></div><div style="flex:1;font:14px/1.5 var(--text);border-bottom:1px solid var(--line2);padding-bottom:8px">${t} ${k}</div></div>`;
const insp = `<div class="ih">Story of this paragraph<span class="sp"></span><span class="mut">✕</span></div><div class="ib2" style="gap:10px">
${st('Now', '', 'Lena stood in the doorway with the sea still in her hair. Nobody at the bar looked up.')}
${st('Wed 11:05', 'Marta', 'Nobody at the bar <span class="del">turned round</span><span class="ins">looked up</span>.', '<span class="ui chip">suggestion you accepted</span>')}
${st('Tue 16:20', 'You', 'with <span class="del">her hair tied back</span><span class="ins">the sea still in her hair</span>')}
${st('28 Nov', 'the Prompter', '<span class="ins">Lena stood in the doorway with her hair tied back. Nobody at the bar turned round.</span>', '<span class="ui chip">suggestion you accepted</span>')}
<div class="row">${L.btn('Bring back an earlier wording…')}${L.btn('Open in History', 'q')}</div>
<div class="mut sm">Of the words here now: 19 yours, 4 from a reader, 3 from the Prompter.</div></div>`;
const text = L.page(`<h1>7. The ledger</h1><p>${L.P.a}</p><p style="background:var(--atint);box-shadow:0 0 0 4px var(--atint)">Lena stood in the doorway with the sea still in her hair. Nobody at the bar looked up.</p><p>${L.P.c}</p>`);
module.exports = { id: 'S29', file: 's29-paragraph-story', title: 'Story of this paragraph', tag: 'NEW', what: 'answers “is the story of a paragraph visible somewhere?” and “which text is the AI’s?” (d8 S13, S40)',
  html: L.stage(L.win({ center: text, insp, h: 560, crumb: '<b>7. The ledger</b> › Lena at the door' }).replace('class="insp"', 'class="insp chg" style="width:400px"')) +
  L.legend(['Right-click a paragraph ▸ Story of this paragraph. It is History for one paragraph, in the Inspector, without leaving the text.', 'Each step says when, who (you, a reader, the Prompter) and what changed. “Bring back an earlier wording” puts it in the text as a suggestion.', 'The last line counts whose words are here now. Summed over the book it is the “share written with AI” in Statistics: a record you can declare, not a proof.']) };
