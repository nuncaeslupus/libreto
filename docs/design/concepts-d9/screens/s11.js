const L = require('../lib');
const text = L.page(`<h1>7. The ledger</h1><p>${L.P.a}</p>
<p>She had received no word since half past, and it was a quarter to seven now. The only person who had come in was a boy with wet hair and a green ledger under his arm, who looked at her, looked away, and then walked straight to her table as if <span class="nt">someone had sent him</span>.</p>
<p>${L.P.c}</p><p><span class="nm">Lena</span> stood in the doorway with the sea still in her hair. Nobody at the bar turned round. <span class="nt" style="background:#efe6fa">She had swum the harbor twice that summer</span>, and she said so before anyone asked.</p>`);
const items = L.cm('me', 'You', 'Who sent him? Decide before chapter 9.', { when: 'today' }) +
  L.cm('reader', 'Marta', 'Would a boy really walk straight to her?', { when: '3 Mar', acts: L.btn('Reply') + L.btn('Resolve') }) +
  L.cm('lib', 'Libreto', 'In chapter 3 Kit says she cannot swim.', { sel: 1, q: 'She had swum the harbor twice that summer', acts: L.btn('Show both', 'p') + L.btn('Resolve') + L.btn('Ask') }) +
  L.cm('me', 'You', 'Funnier? See my note.', { when: 'yesterday' });
const m = L.menu([['All open', '7', 'hl'], ['Mine', '3'], ['Libreto', '2'], '-', 'Reviews', ['Marta · 3 Mar 2026', '2'], ['Marta · 14 Jun 2026', '0'], ['Joan · 3 Mar 2026', '0'], '-', ['Resolved', '41']], 'position:absolute;left:1128px;top:164px;z-index:9');
module.exports = { id: 'S11', file: 's11-comments', title: 'The Comments column', tag: 'CHANGED', what: 'revision 2 · replaces the Inspector and the Pending list: one column on the paper, everything that waits for you',
  html: L.stage(`<div style="position:relative">${L.win({ center: text, com: L.com(items, 'All open', '7'), w: 1400 })}${m}
  ${L.co(1, 'left:1108px;top:132px')}${L.co(2, 'left:1300px;top:132px')}${L.co(3, 'left:1104px;top:300px')}${L.co(4, 'left:1376px;top:230px')}${L.co(5, 'left:1104px;top:520px')}</div>`) +
  L.legend(['The column sits on the paper, without a frame. It lists every open comment of the book in book order: yours, readers’ and Libreto’s. This is the whole of “Pending”.', 'One choice box, never a row of filters: All open, Mine, Libreto, each review by its sender and full date (a number is added if two arrive the same day), and Resolved.', 'Click a comment and the text goes to its passage and tints it. Move in the text and the column follows.',
    'Its own scrollbar: many comments on one page do not push each other around.', 'A comment by Libreto says so with its sign and its color. It is about the text, never about how to use the app (those are tips, S39).', 'The Comments button shows or hides the column. Hidden, each commented paragraph keeps its small balloon.']) };
