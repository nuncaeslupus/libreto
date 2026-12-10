const L = require('../lib');
const mini = (o) => L.win(Object.assign({ w: 860, h: 520, zoom: 0.47 }, o));
const ws = L.workspace('History', '', `<div style="width:200px;background:#fff;border-right:1px solid var(--line);padding:12px" class="col">${['Today', 'Yesterday', 'Last week', 'October'].map((x) => `<div class="b">${x}</div><div class="bar"></div><div class="bar" style="width:70%"></div>`).join('')}</div><div style="flex:1;padding:30px"><div class="box" style="height:100%"></div></div>`);
module.exports = { id: 'S03', file: 's03-surfaces', title: 'Three kinds of surface', tag: 'NEW', what: 'answers “why do I still see Text, Board and Pages under a window?” (d8 S29, S31, S36)', leg: false,
  html: L.stage(`${L.lbl('1 · The main window: where you write', mini({ center: L.page(`<h1>7. The ledger</h1><p>${L.P.a}</p><p>${L.P.b}</p>`) }))}
  ${L.lbl('2 · A workspace: takes the whole window, own header, Back', mini(Object.assign({ status: '<span>History · nothing here changes the book until you press Restore</span>' }, ws)))}
  ${L.lbl('3 · A dialog: over the dimmed window, one decision', mini({ center: L.page(`<h1>7. The ledger</h1><p>${L.P.a}</p>`), over: L.dialog('Send a copy', '<div style="height:90px"></div>', L.btn('Cancel') + L.btn('Save the copy…', 'p'), 420) }))}`) +
  L.strip2(`<div class="box" style="flex:1"><table class="t"><tr><th>Surface</th><th>Used for</th><th>How you leave</th><th>The four workspaces · the dialogs</th></tr>
  <tr><td class="b">Main window</td><td>Book, Notebook, Canon; Inspector; Prompter</td><td>—</td><td></td></tr>
  <tr><td class="b">Workspace</td><td>A job with its own tools that needs the whole window</td><td>“‹ Back to the book” (top left) or Esc</td><td>Design & export · History · Statistics · Settings (and Book settings)</td></tr>
  <tr><td class="b">Dialog</td><td>One question or one short form</td><td>Its buttons, or Esc = Cancel</td><td>New book, Send a copy, Open a copy, Export, Find & replace, New style, Set up the AI, estimates</td></tr></table></div>`) };
