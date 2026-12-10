'use strict';
// Shared helpers for the draft 9 concept screens. Every screen is {id,file,title,tag,what,width,html}.
const mark = (s = 14) => `<svg width="${s}" height="${s * 0.8}" viewBox="0 0 16 13"><path d="M1 12 A7 10 0 0 1 15 12 Z" fill="#3b6ea8"/><rect x="0" y="11.5" width="16" height="1.5" fill="#3b6ea8"/></svg>`;
const seg = (items, on, cls = '') => `<span class="seg ${cls}">${items.map((i) => `<span class="${i === on ? 'on' : ''}">${i}</span>`).join('')}</span>`;
const btn = (t, k = '') => `<span class="btn ${k}">${t}</span>`;
const chip = (t, k = '') => `<span class="chip ${k}">${t}</span>`;
const chg = (h, style = '') => `<span class="chg" style="display:inline-flex;${style}">${h}</span>`;
const co = (n, style) => `<div class="co" style="${style}"><b>${n}</b></div>`;
const legend = (items, style = '') => `<div class="legend" style="${style}">${items.map((t, i) => `<div><b>${i + 1}</b><span>${t}</span></div>`).join('')}</div>`;
const card = (k, body, acts = '', cls = '', style = '') => `<div class="card ${cls}" style="${style}">${k ? `<div class="k">${k}</div>` : ''}${body}${acts ? `<div class="acts">${acts}</div>` : ''}</div>`;
const qt = (t) => `<div class="qt">${t}</div>`;
const r = (t, cls = '', n = '') => `<div class="r ${cls}">${t}${n !== '' ? `<span class="n">${n}</span>` : ''}</div>`;
const fld = (t, style = '') => `<div class="fld" style="${style}">${t}</div>`;

function navBook(on = 'The ledger') {
  const ch = (n, t, w) => r(`${n}. ${t}`, t === on ? 'on' : '', w);
  return `${fld('⌕ Find in the book')}
  <div class="h">Front</div>${r('Title page')}${r('Dedication')}<hr>
  <div class="h">Part One</div>${ch(1, 'Rain on Harbor Street', '2.1k')}${ch(2, 'The boy with the ledger', '3.4k')}${ch(3, 'What Kit saw', '2.8k')}
  <div class="h">Part Two</div>${ch(6, 'A room above the bar', '3.0k')}${r('7. The ledger', on === 'The ledger' ? 'on' : '', '4.2k')}
  ${r('The back room', 's' + (on === 'The back room' ? ' on' : ''))}${r('Lena at the door', 's' + (on === 'Lena at the door' ? ' on' : ''))}${r('Closing time', 's')}
  ${ch(8, 'Low tide', '1.2k')}${r('+ New chapter', 'g')}<hr>
  <div class="h">Back</div>${r('Acknowledgements')}<div class="sp"></div><hr>${r('Set aside', 'g', 4)}`;
}
function navNotebook(on = '') {
  const x = (t, n, c = '') => r(t, (t === on ? 'on ' : '') + c, n);
  return `${fld('⌕ Find in the notebook')}
  ${x('All notes', 48)}${x('Wishes', 6)}${x('Recent', '')}<hr>
  <div class="h">Themes</div>${x('▸ Characters', 14)}${x('▾ Plot', 9)}${x('The letters', '', 's')}${x('How it ends', '', 's')}${x('Lena must fear water', '', 's')}
  ${x('▸ Places', 5)}${x('▸ Barcelona, 1950s', 11)}${x('▸ Ideas', 7)}${x('▸ From conversations', 2)}
  ${r('+ New theme', 'g')}<div class="sp"></div><hr>${r('Tidy the Notebook…', 'g')}`;
}
function navCanon(on = 'Lena') {
  const x = (t, n, c = '') => r(t, (t === on ? 'on ' : '') + c, n);
  return `${fld('⌕ Find a name')}
  <div class="row wrap" style="gap:4px;padding:6px 4px">${chip('All', 'a')}${chip('People')}${chip('Places')}${chip('Things')}${chip('Groups')}</div>
  ${x('Vega', 212)}${x('Kit', 164)}${x('Lena', 131)}${x('The Blue Lamp', 88)}${x('Inspector Jackson', 57)}${x('Harbor Street', 41)}${x('The green ledger', 39)}${x('Marcel', 22)}${x('The dockers', 17)}
  ${r('▸ Minor', 'g', 23)}${r('▸ No longer in the book', 'g', 2)}<hr>${r('New names?', '', 3)}`;
}
const P = {
  a: 'Rain had been falling on the Blue Lamp since noon, and by six the gutters on Harbor Street had given up. Vega sat at the window table with her coat still on, watching the door the way other people watch a kettle.',
  b: 'She had received no word since half past, and it was a quarter to seven now. The only person who had come in was a boy with wet hair and a green ledger under his arm, who looked at her, looked away, and then walked straight to her table as if someone had sent him.',
  c: 'He put two letters down in front of her and left without a word. One of the envelopes was still sealed, and she did not touch it.',
  d: 'Lena stood in the doorway with the sea still in her hair. Nobody at the bar turned round. She had swum the harbor twice that summer, and she said so before anyone asked.',
};
// The main window. o: {place, view, crumb, nav, center, insp, prom, sheet, status, over, w, h, off}
function win(o = {}) {
  const w = o.w || 1320, h = o.h || 800, place = o.place || 'Book';
  const strip = o.strip !== undefined ? o.strip : `<div class="strip">
    <span class="ib">▤</span>${o.chgPlaces ? chg(seg(['Book', 'Notebook', 'Canon'], place)) : seg(['Book', 'Notebook', 'Canon'], place)}
    <span class="sep"></span><span class="ib">‹</span><span class="ib off">›</span><span class="sep"></span>
    ${o.chgUndo ? chg('<span class="ib">↶</span><span class="ib off">↷</span>') : '<span class="ib">↶</span><span class="ib off">↷</span>'}
    <span class="crumb">${o.crumb || '<b>7. The ledger</b> › The back room'}</span>
    <span class="sp"></span>${place === 'Book' && o.view !== false ? seg(['Text', 'Board'], o.view || 'Text', 'sm') : ''}<span class="sp"></span>${o.chgJot ? chg('<span class="ib t">✎ Jot</span>') : '<span class="ib t">✎ Jot</span>'}<span class="ib t ${o.split ? 'on' : ''}">◫ Split</span><span class="ib">⌕</span><span class="ib ${o.insp ? 'on' : ''}">▥</span></div>`;
  const prom = o.prom === false ? '' : `<div class="prom">${mark()}${chip(o.look || 'Looking at: The back room')}<div class="in ${o.ask ? 'typed' : ''}">${o.ask || 'Ask the Prompter, or tell it what you need…'}</div>${o.job ? chip('◔ ' + o.job, 'a') : ''}<span class="ib">▴</span></div>`;
  const st = o.status !== undefined ? o.status : `<span>${place === 'Notebook' ? '<b>48</b> notes · 6 wishes' : place === 'Canon' ? '<b>32</b> names · 9 listed' : '<b>1,240</b> words in this scene · 61,300 in the book'}</span><span>Saved</span><span class="sp"></span>${o.chgPend ? chg(`<span><span class="dot o"></span><b>Pending ${o.pend || 7}</b></span>`) : `<span><span class="dot o"></span><b>Pending ${o.pend || 7}</b></span>`}<span>${o.index || '<span class="dot"></span>Index up to date'}</span><span>− 100% +</span>`;
  const main = o.main !== undefined ? o.main : `<div class="body">${o.nav === false ? '' : `<div class="nav">${o.nav || navBook()}</div>`}
    <div class="center"><div class="scroll">${o.center || ''}</div>${o.sheet ? `<div class="sheet">${o.sheet}</div>` : ''}${prom}</div>
    ${o.insp ? `<div class="insp">${o.insp}</div>` : ''}</div>`;
  return `<div class="win" style="width:${w}px;height:${h}px;${o.zoom ? `zoom:${o.zoom};` : ''}">
  <div class="tb">${o.title || 'The Blue Lamp — Libreto'}<i>–□✕</i></div>
  <div class="mb">${['File', 'Edit', 'View', 'Insert', 'Format', 'Book', 'Tools', 'Help'].map((m) => `<span class="${o.menu === m ? 'open' : ''}">${m}</span>`).join('')}</div>
  ${strip}${main}<div class="status">${st}</div>${o.over || ''}</div>`;
}
const page = (h, cls = '') => `<div class="page ${cls}">${h}</div>`;
const dialog = (title, body, foot, w = 460) => `<div class="dim"><div class="dlg" style="width:${w}px"><div class="dh">${title}</div><div class="db">${body}</div>${foot ? `<div class="df">${foot}</div>` : ''}</div></div>`;
// A workspace takes the whole window: its own header with Back, no places switch.
const workspace = (title, head, body) => ({ strip: '', main: `<div class="ws"><div class="wsh"><span class="btn">‹ Back to the book</span><span class="t">${title}</span>${head || ''}</div><div class="wsb">${body}</div></div>` });
const insp = (title, body, back) => `<div class="ih">${back ? `<span class="ib" style="height:20px">‹</span>` : ''}${title}<span class="sp"></span><span class="mut">✕</span></div><div class="ib2">${body}</div>`;
const banner = (s) => `<div class="banner"><b>${s.id} · ${s.title}</b><span class="tag ${s.tag === 'AS IN D8' ? 'same' : ''}">${s.tag}</span><span class="what">${s.what || ''}</span>${s.leg === false ? '' : '<span class="leg">┅ magenta = new or changed since draft 8</span>'}</div>`;
const stage = (h, style = '') => `<div class="stage" style="${style}">${h}</div>`;
const lbl = (t, h) => `<div><div class="lbl">${t}</div>${h}</div>`;
const strip2 = (h) => `<div class="strip2">${h}</div>`;
const box = (h, style = '') => `<div class="box" style="${style}">${h}</div>`;
const menu = (rows, style = '') => `<div class="menu" style="${style}">${rows.map((x) => x === '-' ? '<hr>' : Array.isArray(x) ? `<div class="${x[2] || ''}">${x[0]}<i>${x[1] || ''}</i></div>` : `<div class="mh">${x}</div>`).join('')}</div>`;
module.exports = { legend, mark, seg, btn, chip, chg, co, card, qt, r, fld, navBook, navNotebook, navCanon, P, win, page, dialog, workspace, insp, banner, stage, lbl, strip2, box, menu };
