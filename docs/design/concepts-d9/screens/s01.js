const L = require('../lib');
const text = L.page(`<h1>7. The ledger</h1>
<p>${L.P.a}</p>
<p>She had received no word since half past, and it was a quarter to seven now. The only person who had come in was <span class="nm">Marcel</span>, a boy with wet hair and a green ledger under his arm, who looked at her, looked away, and then walked straight to her table as if <span class="nt">someone had sent him</span>.<span class="gut note" style="margin-top:-22px">1</span></p>
<p>He put two <span class="sp1">leters</span> down in front of her and left without a word. One of the envelopes was still sealed, and she did not touch it.</p>
<p>${L.P.d}<span class="gut pend" style="margin-top:-70px"></span></p>`);
const insp = L.insp('This scene', `
<div class="row"><span class="seg sm"><span class="on">This scene</span><span>Whole book</span></span></div>
<div class="lbl" style="margin:4px 0 -3px">Notes · 1</div>
${L.card('', '<div>Who sent him? Decide before chapter 9.</div><div class="mut sm">You · on “someone had sent him”</div>')}
<div class="lbl" style="margin:4px 0 -3px">Pending · 2</div>
${L.card('<span class="dot o"></span>Possible contradiction', `${L.qt('She had swum the harbor twice that summer')}<div class="mut sm">Ch. 3 says Lena cannot swim.</div>`, L.btn('Show both') + L.btn('Dismiss', 'q'))}
${L.card('<span class="dot o"></span>Wish · at risk', '<div>“By chapter 10 the reader must know that Lena fears water.”</div>', L.btn('Open the note') + L.btn('Dismiss', 'q'))}`);
module.exports = { id: 'S01', file: 's01-window', title: 'The window', tag: 'CHANGED', what: 'was d8 S00 and S14 · the whole frame is redrawn',
  html: L.stage(`<div style="position:relative">${L.win({ center: text, insp, chgPlaces: 1, chgUndo: 1, chgJot: 1, chgPend: 1 })}
  ${L.co(1, 'left:36px;top:84px')}${L.co(2, 'left:352px;top:84px')}${L.co(3, 'left:812px;top:84px')}${L.co(4, 'left:1090px;top:84px')}${L.co(5, 'left:1008px;top:120px')}${L.co(6, 'left:256px;top:728px')}${L.co(7, 'left:1040px;top:752px')}
  <div class="chg" style="position:absolute;left:254px;top:739px;width:762px;height:40px"></div>
  <div class="chg" style="position:absolute;left:1022px;top:100px;width:296px;height:670px"></div></div>`) +
  L.legend(['The three places, first level: Book (your text), Notebook (everything else you keep), Canon (what the book says). Codex and Research are gone.',
    'Undo and Redo are back, apart from Back and Forward.', 'Text · Board, second level, only on Book. “Pages” left the switch: it is the workspace Design & export.',
    'Jot: a quick note that belongs to no passage. Split: two editors.', 'The Inspector (was “side panel”): notes and pending points of what is open, or an entry beside the text.',
    'The Prompter: one bar at the foot of the text, the same everywhere. No floating Ask button.', 'Pending: one count for everything that waits. No Review toggle, no goal ring, no style chip.']) };
