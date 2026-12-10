const L = require('../lib');
const M = (t, rows, c) => `<div><div class="lbl">${t}</div>${L.menu(rows)}</div>`;
const n = 'hl';
module.exports = { id: 'S36', file: 's36-menus', title: 'All the menus', tag: 'CHANGED', what: 'was d8 S47 · a Book menu is new; tinted rows are new or renamed since draft 8', leg: false,
  html: L.stage(
  M('File', [['New book…', 'Ctrl+N'], ['Open…', 'Ctrl+O'], ['Open recent ▸'], '-', ['Bring in a manuscript…'], ['Send a copy…', '', n], ['Design & export…', '', n], ['Export…', 'Ctrl+E'], ['Print…', 'Ctrl+P'], '-', ['History', '', n], ['Name this moment…', '', n], '-', ['Close the book'], ['Quit', 'Ctrl+Q']]) +
  M('Edit', [['Undo', 'Ctrl+Z'], ['Redo', 'Ctrl+Y'], '-', ['Cut · Copy · Paste'], ['Paste as plain text'], '-', ['Find…', 'Ctrl+F'], ['Replace…', 'Ctrl+H'], ['Rename a name…', '', n], '-', ['Select all', 'Ctrl+A']]) +
  M('View', [['Book', 'Ctrl+1', n], ['Notebook', 'Ctrl+2', n], ['Canon', 'Ctrl+3', n], '-', ['Text', '', n], ['Board', '', n], '-', ['Navigator', 'F9'], ['Inspector', 'F10', n], ['Split', 'Ctrl+\\', n], ['Just the text', 'F11'], '-', ['Show ▸ Notes · Suggestions · Names', '', n], ['Zoom ▸ In · Out · 100 %']]) +
  M('Insert', [['Chapter'], ['Part'], ['Scene break'], '-', ['Note on this passage', 'Ctrl+M', n], ['Quick note (Jot)', 'Ctrl+J', n], '-', ['Picture…'], ['Footnote'], ['Special character…']]) +
  M('Format', [['Italic', 'Ctrl+I'], ['Bold', 'Ctrl+B'], '-', ['Style ▸'], ['Plain (no style)', '', n], ['New style…'], '-', ['This passage is in… ▸', '', n], ['Not numbered (chapter)']]) +
  M('Book', [['Pending', 'F8', n], ['Next point', 'Alt+↓', n], ['Previous point', 'Alt+↑', n], '-', ['Reviews…', '', n], ['Start my own review', '', n], '-', ['Statistics'], ['Book settings…', '', n]]) +
  M('Tools', [['Ask the Prompter', 'Ctrl+K', n], ['New subject', '', n], '-', ['Tidy up…', '', n], ['Check spelling ▸'], ['Tidy the Notebook…', '', n], '-', ['Set up the AI…', '', n], ['Settings…', 'Ctrl+,']]) +
  M('Help', [['Help', 'F1'], ['The two-minute tour', '', n], ['Keys', ''], ['What is new'], '-', ['About Libreto']]) +
  `<div style="width:100%;height:1px;background:var(--line)"></div>` +
  M('Right-click · text', [['Cut · Copy · Paste'], '-', ['Note on this', '', n], ['Ask about this', '', n], ['Style ▸'], '-', ['Story of this paragraph', '', n], ['Set aside', '', n]]) +
  M('Right-click · a name in the text', [['Open its entry', '', n], ['Open in the other half', '', n], '-', ['Make this a name / Not a name', '', n], ['Rename everywhere…'], ['Same as… ▸', '', n]]) +
  M('Right-click · a chapter or scene', [['Rename'], ['New scene below'], ['Not numbered'], '-', ['Open in the other half', '', n], ['Set aside', '', n], ['Delete…']]) +
  M('Right-click · a note', [['Open'], ['Make it a wish / a plain note', '', n], ['Move to theme ▸', '', n], '-', ['Delete']]) +
  M('Right-click · a Canon entry', [['Write a note about it', '', n], ['Ask about it', '', n], '-', ['Always list / Move to Minor', '', n], ['Change its kind ▸', '', n], ['Choose a picture…', '', n]]) +
  M('Right-click · a pending point', [['Show'], ['Dismiss'], ['Don’t suggest this kind…', '', n], ['Why am I seeing this?', '', n]]), 'gap:14px') };
