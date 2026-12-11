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
function navNotebook(on = 'Lena must be funnier at the start') {
  const n = (t, sub, d, pin) => `<div class="nrow ${t === on ? 'on' : ''}"><b>${pin ? '<i class="pin">●</i> ' : ''}${t}</b><span>${sub}</span><em>${d}</em></div>`;
  return `${fld('⌕ Search the notes')}<div class="r g" style="padding:6px 8px">＋ New note</div>
  ${n('What this book is about', 'A woman waits in a bar for a letter that…', 'pinned', 1)}
  ${n('Lena must be funnier at the start', 'She arrives joking; the fear comes later', 'today')}
  ${n('Old harbour trains', 'wikipedia.org · picture · copy kept', 'today')}
  ${n('Bar work in the 1950s', 'From the Prompter · hours, pay, the till', 'yesterday')}
  ${n('Museum security at night', 'Guards, rounds, and a scene idea', '3 Dec')}
  ${n('“You count other people’s money…”', 'A line for Kit, somewhere', '1 Dec')}
  ${n('Tide tables, Barcelona 1953', 'PDF · 4 pages', '28 Nov')}
  <div class="sp"></div><hr>${r('Archive', 'g', 31)}`;
}
function navCanon(on = 'Lena') {
  const x = (t, n, c = '') => r(t, (t === on ? 'on ' : '') + c, n);
  return `${fld('⌕ Find a name')}
  <div class="row wrap" style="gap:4px;padding:6px 4px">${chip('All', 'a')}${chip('People')}${chip('Places')}${chip('Things')}${chip('Story')}</div>
  ${x('Vega', 212)}${x('Kit', 164)}${x('Lena', 131)}${x('The Blue Lamp', 88)}${x('Inspector Jackson', 57)}${x('Harbor Street', 41)}${x('The green ledger', 39)}${x('Marcel', 22)}${x('The dockers', 17)}
  ${r('▸ Minor', 'g', 23)}${r('▸ No longer in the book', 'g', 2)}<hr>${r('New names?', '', 3)}`;
}
const P = {
  a: 'Rain had been falling on the Blue Lamp since noon, and by six the gutters on Harbor Street had given up. Vega sat at the window table with her coat still on, watching the door the way other people watch a kettle.',
  b: 'She had received no word since half past, and it was a quarter to seven now. The only person who had come in was a boy with wet hair and a green ledger under his arm, who looked at her, looked away, and then walked straight to her table as if someone had sent him.',
  c: 'He put two letters down in front of her and left without a word. One of the envelopes was still sealed, and she did not touch it.',
  d: 'Lena stood in the doorway with the sea still in her hair. Nobody at the bar turned round. She had swum the harbor twice that summer, and she said so before anyone asked.',
};
// Small drawings, one family: thin line, round ends.
const ic = {
  bal: (c = '#c98a1b', f = '#fdf3dc') => `<svg width="15" height="13" viewBox="0 0 15 13"><path d="M2 1h11a1 1 0 0 1 1 1v6a1 1 0 0 1-1 1H6l-3 3V9H2a1 1 0 0 1-1-1V2a1 1 0 0 1 1-1z" fill="${f}" stroke="${c}" stroke-width="1.1"/><path d="M4 4h7M4 6.3h5" stroke="${c}" stroke-width="1"/></svg>`,
  book: `<svg width="13" height="14" viewBox="0 0 13 14"><rect x="2.5" y="1" width="9" height="12" rx="1.2" fill="#fff" stroke="#55585e" stroke-width="1.1"/><path d="M1 3.5h3M1 7h3M1 10.5h3" stroke="#55585e" stroke-width="1.1"/><path d="M6 5h3.5M6 7.5h3.5" stroke="#8a8d93" stroke-width="1"/></svg>`,
  star: (s = 15) => `<svg width="${s}" height="${s}" viewBox="0 0 16 16"><path d="M8 1c.6 3.9 2.1 5.4 6 6-3.9.6-5.4 2.1-6 6-.6-3.9-2.1-5.4-6-6 3.9-.6 5.4-2.1 6-6z" fill="#3b6ea8"/></svg>`,
  bulb: `<svg width="13" height="15" viewBox="0 0 13 15"><path d="M6.5 1a4.2 4.2 0 0 0-2.3 7.700V10.500h4.600V8.700A4.2 4.2 0 0 0 6.5 1z" fill="#f3ebfb" stroke="#8a52c7" stroke-width="1.1"/><path d="M4.8 12.3h3.4M5.4 14h2.2" stroke="#8a52c7" stroke-width="1.1"/></svg>`,
  stat: `<svg width="13" height="12" viewBox="0 0 13 12"><path d="M2 11V7M6.5 11V4M11 11V1" stroke="#55585e" stroke-width="2"/></svg>`,
};
// One comment in the Comments column. who: me | reader | lib
const cm = (who, name, text, o = {}) => `<div class="cm ${who} ${o.sel ? 'sel' : ''}"><div class="k">${who === 'lib' ? ic.star(11) : ''}<b>${name}</b><span>${o.when || ''}</span></div>${o.q ? `<div class="qt">${o.q}</div>` : ''}<div>${text}</div>${o.acts ? `<div class="acts">${o.acts}</div>` : ''}</div>`;
const com = (items, filter = 'All', n = '') => `<div class="comh"><b>Comments</b>${n !== '' ? `<span class="mut">${n}</span>` : ''}<span class="sp"></span><span class="sel2">${filter} ▾</span></div><div class="comb">${items}</div><i class="scr"></i>`;
const half = (title, body) => `<div class="ih">${title}<span class="sp"></span><span class="mut">✕</span></div><div class="ib2">${body}</div>`;
const tip = (text, acts = '', style = '') => `<div class="tip" style="${style}"><div class="k">${ic.star(11)}<b>Libreto</b><span>tip</span></div><div>${text}</div>${acts ? `<div class="acts">${acts}</div>` : ''}</div>`;
const notice = (text, style = '') => `<div class="notice" style="${style}">${text}<span class="x">✕</span></div>`;
// The main window. o: {place, view, crumb, nav, center, com, side, sheet, status, over, w, h, tools}
function win(o = {}) {
  const w = o.w || 1320, h = o.h || 800, place = o.place || 'Book';
  const side = o.side || o.insp, pend = o.pend === undefined ? 7 : o.pend;
  const cb = `<span class="ib t ${o.com ? 'on' : ''}">${ic.bal()} Comments ${pend}</span>`;
  const strip = o.strip !== undefined ? o.strip : `<div class="strip">
    <span class="ib">▤</span><span class="sep"></span><span class="ib">‹</span><span class="ib off">›</span><span class="sep"></span><span class="ib">↶</span><span class="ib off">↷</span>
    <span class="mid">${seg(['Book', 'Notebook', 'Canon'], place)}</span><span class="sp"></span>
    ${o.chgPend ? chg(cb) : cb}<span class="ib t ${o.split || side ? 'on' : ''}">◫ Split</span><span class="ib">⌕</span></div>
  ${o.tools === false ? '' : `<div class="tools"><span class="crumb">${o.crumb || '<b>7. The ledger</b> › The back room'}</span><span class="sp"></span>
    ${place === 'Canon' ? '' : `<span class="ib t">Body ▾</span><span class="ib" title="Center">≡</span><span class="ib" title="List">☰</span><span class="ib">＋</span><span class="sep"></span>`}
    ${place === 'Book' ? `<span class="ib t">${ic.book} Note</span>` : ''}<span class="ib t">Show ▾</span></div>`}`;
  const ask = o.prom === false ? '' : `<div class="askrow">${o.sheet ? `<div class="sheet">${o.sheet}</div>` : ''}<div class="ask ${o.ask ? 'typed' : ''}">${ic.star()}<span class="in">${o.ask || 'Ask the Prompter…'}</span>${o.job ? chip('◔ ' + o.job, 'a') : ''}<span class="send">↑</span></div></div>`;
  const st = o.status !== undefined ? o.status : `<span>Saved</span><span>${o.index || '<span class="dot"></span>All working'}</span><span>${ic.stat} ${place === 'Notebook' ? '48 notes' : place === 'Canon' ? '32 names' : '1,240 words'}</span><span class="sp"></span>${place === 'Book' && o.view !== false ? seg(['Text', 'Board'], o.view || 'Text', 'sm') : ''}<span>Preview</span><span class="zoom">−<i></i>+</span>`;
  const main = o.main !== undefined ? o.main : `<div class="body">${o.nav === false ? '' : `<div class="nav">${o.nav || navBook()}</div>`}
    <div class="center"><div class="scroll">${o.center || ''}</div></div>
    ${o.com ? `<div class="com">${o.com}</div>` : ''}${side ? `<div class="insp" style="${o.sideW ? `width:${o.sideW}px` : ''}">${side}</div>` : ''}${ask}</div>`;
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
const banner = (s) => `<div class="banner"><b>${s.id} · ${s.title}</b><span class="tag ${s.tag === 'AS IN D8' ? 'same' : ''}">${s.tag}</span><span class="what">${s.what || ''}</span>${s.leg === false ? '' : '<span class="leg">┅ magenta = new or changed since draft 8 · this is revision 2</span>'}</div>`;
const stage = (h, style = '') => `<div class="stage" style="${style}">${h}</div>`;
const lbl = (t, h) => `<div><div class="lbl">${t}</div>${h}</div>`;
const strip2 = (h) => `<div class="strip2">${h}</div>`;
const box = (h, style = '') => `<div class="box" style="${style}">${h}</div>`;
const menu = (rows, style = '') => `<div class="menu" style="${style}">${rows.map((x) => x === '-' ? '<hr>' : Array.isArray(x) ? `<div class="${x[2] || ''}">${x[0]}<i>${x[1] || ''}</i></div>` : `<div class="mh">${x}</div>`).join('')}</div>`;
module.exports = { ic, cm, com, half, tip, notice, legend, mark, seg, btn, chip, chg, co, card, qt, r, fld, navBook, navNotebook, navCanon, P, win, page, dialog, workspace, insp, banner, stage, lbl, strip2, box, menu };
