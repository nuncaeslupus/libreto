const L = require('../lib');
const col = (t, who, holds, left, mid, can, c) => `<div class="box" style="flex:1;border-top:4px solid ${c}"><div style="font:650 17px var(--ui)">${t}</div><div class="mut" style="margin-bottom:8px">${who}</div>
<table class="t"><tr><th style="width:92px">Holds</th><td>${holds}</td></tr><tr><th>Left list</th><td>${left}</td></tr><tr><th>Center</th><td>${mid}</td></tr><tr><th>You can</th><td>${can}</td></tr></table></div>`;
const node = (t, s, st = '') => `<div class="box" style="text-align:center;min-width:150px;${st}"><div class="b">${t}</div><div class="mut sm">${s}</div></div>`;
const ar = (t) => `<div style="text-align:center;color:var(--ink2);font-size:12px;min-width:120px">${t}<div style="font-size:20px;line-height:14px;color:var(--ink3)">⟶</div></div>`;
module.exports = { id: 'S02', file: 's02-places', title: 'The three places, and how information moves', tag: 'NEW', what: 'revision 2 · Notebook and flow updated · replaces Navigator sections Book · Codex · Research (d8 S06, S07)', leg: false,
  html: L.stage(`<div class="row" style="width:100%;align-items:stretch;gap:14px">
  ${col('Book', 'You write it', 'The manuscript: parts, chapters, scenes, front and back pages', 'Chapters and scenes', 'The text (or the Board)', 'Write, move, set aside', '#3b6ea8')}
  ${col('Notebook', 'You write it. Libreto never edits it', 'Notes of any length: ideas, plans, research, links, pictures, PDF, what you kept from the Prompter', 'A search box and the list of notes', 'One note', 'Write, paste, pin, archive', '#b5651d')}
  ${col('Canon', 'Libreto writes it from the book. Read-only', 'What the book says: people, places, things, and the Story scene by scene', 'Names, the important ones first', 'One entry', 'Read, jump to the scenes, see the notes that mention it, add a picture', '#2f8a66')}</div>
  <div class="box" style="width:100%"><div class="lbl">How information moves, without the writer filing anything</div>
  <div class="row" style="justify-content:center;gap:4px;padding:8px 0">
   <div class="col">${node('Book', 'you type', 'border-color:#3b6ea8')}${node('Notebook', 'you write, paste, keep', 'border-color:#b5651d')}${node('Your decisions', 'confirm a name, “not a problem”', '')}</div>
   ${ar('read on leaving a<br>changed scene')}
   ${node('The Index', 'plain code · small model · large model<br>rebuilt, never patched', 'background:var(--soft);padding:22px 14px')}
   ${ar('shown as')}
   <div class="col">${node('Canon', 'portraits, relations, timeline', 'border-color:#2f8a66')}${node('Comments by Libreto', 'findings and questions, on the passage')}${node('The Prompter’s package', 'a short pack per question, with what Libreto remembers')}</div>
   ${ar('and back to you as')}
   <div class="col">${node('A balloon at the paragraph', 'and a line in the Comments column')}${node('A notice with Undo', 'only for what you just did')}${node('An answer, or a change', 'asked: done with Undo · proposed: you accept')}</div>
  </div></div>`) };
