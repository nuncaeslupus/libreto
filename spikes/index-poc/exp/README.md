# Experiment system for the Index (contradiction finding)

Treat the pipeline like a model being trained: books are split once into **train / dev / test**
(`books.json`), every change is a **config** (`configs/*.json`), every run is scored the same way
and appended to `log.jsonl`. Changes are kept only if they beat the baseline on dev by more than
the noise; test books are opened only at milestones.
After the first test set was opened (2026-12-30) its books moved to split `spent` (usable for tuning); a new test set (ix23–ix26: es, fr, nl, en) was seeded by an independent examiner and stays closed.

Books live outside the repo (`<home>/ixNN/book/chNN.txt`); answer keys too
(`<home>/keys/norm/ixNN.json`, never visible to agents). Outputs go to `$EXP` (default `<home>/exp`).

## Commands

```bash
python3 exp.py plan   configs/base.json dev     # jobs.json: model calls still missing for the next stage
python3 exp.py score  configs/base.json dev     # found / judged / traps / other / chars, appended to log.jsonl
python3 exp.py funnel configs/base.json dev     # code only: where each seed is lost (rows, group, judge, verify)
python3 exp.py compare base base-r1 dev         # paired per-seed comparison: McNemar p + book bootstrap
python3 exp.py oracle configs/oracle-text.json dev  # ceiling: judge sees only each seed's rows or paragraphs + decoys
```

Stages are cached by a hash of their inputs (prompt text, model, rep, code of details.py/names.py),
so a config only pays for the stages it changes. `rep` in a stage makes an independent repeat.
Each job in `jobs.json` is one model call (`{model, description, prompt}`); the prompt forbids
messaging tools and opening the keys folder.

Jobs are agentic (the model reads the named files and writes its output file), so any
command-line model with file tools can run them: `python3 run_jobs.py EXP/jobs.json map.json`
with `map.json` giving one command per tier, e.g. `{"haiku": ["gemini", "-m", "<small model>",
"--yolo"], "sonnet": ["claude", "-p", "--model", "sonnet", "--permission-mode", "acceptEdits"]}`.
A non-interactive command cannot ask for permission, so give it the right to read the book and
write in the output folder (as above, or with allow rules). Plan again after each run; jobs that
wrote nothing come back; delete a malformed extraction or judge file first, since the plan skips those when they exist. A config may name any tier; the map decides which model runs it.

## Config knobs

- `extract`: list of passes `{prompt, model, words_per_call, rep}`; `fill: true` adds a coverage
  pass over paragraphs (≥ `fill_min` words, default 25) that got no row, `fill_words` per call
- `group.mode`: `details` | `names` | `details+names` | `cat` (one section per entity word +
  property category; needs `EXP/props/<book>-N.json` from `prop-cat-step.md`) | `slots` (person id ×
  property category; needs `EXP/<er_dir>/<book>.json` from `entity-resolve-step.md` and category maps)
- `group.order: "property"`: sort rows inside each section by property; `"cat"`: by property
  category, then entity, then paragraph (needs `EXP/<cat_dir>/<book>-N.json`, `group.cat_dir`)
- `group.split: N`: cut sections over N chars by entity, pack files of at most N chars
- `judge {prompts, model, rep}`, `verify {prompt, model, rep}`
- `events {gist_prompt, gist_model, rows_per_call, judge_prompt, judge_model}`: every distinct row
  of the judge files goes to `event-gist-step.md` (one short English gist per happening, the same
  whatever the language or the teller), then ONE `event-judge-step.md` call reads all gists of the
  book and flags happenings told twice in ways that clash; its flags join the judge's before verify
- `oracle: "text"` (oracle command only): show paragraphs instead of rows; `oracle_per_file: N`

## Results on dev (4 books, 80 planted errors, 2026-12-29/30)

| config | judged (before verify) | kept | traps |
|---|---|---|---|
| base | 39 | 34 | 0 |
| base, repeated (`base-r1`) | 42 | 39 | 0 |
| union of both | 44 | 40 | 0 |
| rows sorted by property | 37 | – | – |
| giant group split by person (40k files) | 35 | – | – |
| small groups person + property category | 15 | – | – |
| Haiku judge (`base-hj`) | 26 | – | – |
| running-sheet judge (`track`, prompt written after seeing dev misses) | 36 | – | – |
| coverage fill (`fill`) | 44 | 42 | 0 |
| coverage fill, repeated (`fill-r1`) | 43 | 38 | 0 |
| oracle: judge sees only the rows of each seed + as many decoy groups | 48 | – | 5 decoy flags |
| oracle: judge reads the paragraphs (±1) of each seed + decoys (`oracle-text`) | 54 | – | 2 decoy flags |
| Opus judge (`opus-judge`, ~5× judge cost) | 42 | 38 | 0 |

Model as a feature, other books:

| config | books | kept | base kept |
|---|---|---|---|
| Haiku verifier (`haiku-verify`) | ix3, ix13, ix15 (dev) | 17/60 | 27/60 |
| coverage fill (`fill`) | ix16, ix21, ix22 (train) | 36/62 | 34/62 (p 0.77) |
| Sonnet extraction (`sonnet-extract`) | all dev | 48/80, 0 traps | 34/80 (p 0.003) |
| Sonnet extraction (`sonnet-extract`) | ix16, ix21, ix22 (train) | 38/62, 0 traps | 34/62 (p 0.45) |
| Sonnet extraction, rows as TAB lines (`sonnet-tsv`, `format: tsv`) | ix13, ix15 (dev) | 25/40, 0 traps | 23/40 with JSON rows (p 0.69); 44 % fewer written characters |
| Sonnet TSV rows, two judge passes united (`sonnet-tsv-2j`) | ix13, ix15 | 25/40 (judged 27 vs 26) | no gain |
| Sonnet TSV rows sorted by property inside each name section (`sonnet-tsv-prop`) | ix13, ix15 | judged 23 vs 26 | worse, not verified |
| Sonnet TSV rows, files over 60k cut in 3 runs judged pair by pair (`sonnet-tsv-pairs3`, 2× judge reading) | ix13, ix15 | judged 27 vs 26 | no gain, not verified |
| Sonnet TSV rows plus one short section per name (`sonnet-tsv-names`, +15 judge calls) | ix13, ix15 | 25/40 vs 25/40 (judged 28 vs 26), p 1.0 | no gain on dev |
| **Final test** (opened once, 2026-12-30): base vs `sonnet-tsv` | ix4, ix5, ix6, ix14 (test, es+it) | 29/80 → 46/80, 0 traps both; every book +3 to +6; McNemar p 0.003 | Sonnet TSV extraction confirmed on unseen books |
| **Cost** (6 opened books; tokens ≈ chars/3.6; relative prices Haiku 1/5, Sonnet 3/15 per M in/out; verifier not counted) | ix4, ix5, ix6, ix14, ix13, ix15 | base 3.2 vs `sonnet-tsv` 10.2 (3.2×); extraction output = 59 % of the Sonnet recipe | dropping rows of one-row entities and repeated rows cuts judge input 10 % and loses no seed (code check, not adopted yet) |
| Haiku with the TSV prompt in small calls (`haiku-tsv-small`, 2,500 words per call) as a cheaper extractor | ix13 | rows hold 14/20 seeds vs 20/20 Sonnet TSV and 19/20 Haiku JSON base | dropped before judging |
| Sonnet TSV rows with empty fields for "same as the row above" (para, entity) and defaults (`when` scene, `account` story) (`sonnet-tsv-lean`, `fact-step-tsv-lean.md`) | ix3, ix13, ix15, ix17 (dev) | 48/80, 0 traps, every seed still in the rows; = Sonnet JSON extraction 48/80; ix13+ix15 27/40 vs 25/40 `sonnet-tsv` | written characters −30 % against `sonnet-tsv` (ix13, ix15), judge input −13 % against Sonnet JSON (fewer, tighter rows): about 20 % cheaper overall → **production recipe** |
| `sonnet-tsv-lean` on two new train books, novels in letters (ix27 German, 27k words, no chapter headings → `prepare.py` cuts ~3,000-word parts; ix28 Portuguese, 65k words, 44 letters) | ix27, ix28 (train) | 16/20 and 11/20, 0 traps | book type adds no visible penalty; across 6 books the score falls with length (27k → 16, 45k → 15/12, 65k → 11, 106k → 11/10), not with language |
| Judge files cut to ≤ 25k chars on the long books (`lean-split25`, `group.split`) | ix3, ix17, ix28 | 27/60 vs 32/60 lean, 0 traps; one seed lost in grouping | worse: smaller files do not fix the length effect → dropped |
| Giant file sorted by property category (Haiku `prop-cat-step`, `lean-catorder`) | ix3, ix17, ix28 | 30/60 vs 32/60 lean, 0 traps | no gain → dropped. Duplicate rows (36 of 2,735) and code pairs by shared rare words (≤ 5 of 23 misses within a sane budget) not worth a run |
| Event layer (`lean-events`): Haiku writes an English gist per happening row (`event-gist-step.md`), one Sonnet call per book reads all gists (`event-judge-step.md`) and flags happenings told twice that clash; flags join the judge's before verify | 6 books (ix3, ix13, ix15, ix17 dev; ix27, ix28 train) | 80/120 vs 75/120 lean (long books 36 vs 32/60, every one +1/+2; short 44 vs 43), 0 traps; McNemar p 0.23, book-bootstrap 90 % [+1, +9]. Re-verified after merging both descriptions of a pair flagged by judge and event judge: 79/120 (long 35/60), p 0.39, [0, +8] | Misses in long books were the same happening retold far apart with other names and words; gists make them comparable. Cost: Haiku reads about the judge's input once (gists out ~20 % of it), the event judge reads ~⅓ of it → roughly +15 % per book. **Disclosed**: both prompts were written after reading ix17's misses (placeholder examples only); ix3, ix28 and the short books were not looked at → **candidate for production**, confirm on new books |
| Canonical slots instead of the default groups (`lean-slots`, `group.mode: slots`): person id from `entity-resolve-step.md` (one Sonnet call per book) × property category, slots that span ≥ 2 chapters, files ≤ 20k chars | ix3, ix17, ix28 | before verify 25 vs 35/60 (with the event judge 31 vs 39), 0 traps; judge input −42 % | cheaper but loses clashes that cross categories or person ids → dropped as a replacement; notes in `../research/storage-and-comparison-techniques.md` |
| Embedding candidate pairs (`embed_cover.py`, no LLM): each row's k nearest rows from other chapters with a small local multilingual model (`intfloat/multilingual-e5-small`, CPU, ~1 min per book) | ix3, ix17, ix28 | Seeds with both sides in one pair (exact paragraph): k=1 24/60 (one draw of random pairs of the same count: 2), k=2 30/60 (4), k=5 41/60 (7). Of the 25 `lean-events` misses: k=1 7, k=2 8, k=5 13; ix17 (worst book) 0 at k≤2. Pair text: k=1 1.3M chars, k=2 2.6M, k=5 6.3M, vs 1.0M judge input for the three books today | Real signal (far above random; at ±3 paragraphs random pairs already cover 13/20, so that loose count misleads), better than rare words (≤ 5 of 23 misses), but the pairs cost 1.3–6× today's judge input to reach 7–13 misses, and the judge flags about half of what it sees → expected +3..+6/60 for more than double the cost. Not judged with Sonnet → dropped as a pair source for now; could return as a filter (only pairs that also share an entity, or cross-language books) |
| Learned blocking inside the giant main-character group (`blocking/lb_rank.py`, no LLM): pair features (IDF word similarity of row / value / property / entity, property-to-value, chapter distance), logistic regression trained leave-one-book-out on the other five books | ix27, ix28, ix3, ix13, ix15, ix17 | Seeds with both sides (±1 paragraph) among the top pairs: 1 partner per row 34/99 (plain word similarity 40, random 15), 3 per row 52 (56, 28), 10 per row 68 (74, 54). The learned weights only rediscover overall word similarity | Clashing rows rarely share words, entity or property, so no cheap pair feature finds them; 10 partners per row already costs ~20× the giant file in pair text → dropped |
| Topics discovered per book (`prop-topic-step.md`, one Sonnet call per book on the giant group's property list; `blocking/lb_topics.py`) | same six | Seeds kept inside one topic: 77/99 (random topics of the same sizes: 72). Topic files ≤ 15k chars, but an edited chapter touches topics holding 38–81 % (median ~65 %) of the giant group | Small files, but −22 % seeds and no real cut for incremental checking: the main character's facts in one chapter reach most topics → dropped |
| Incremental check (`inc-judge-step.md` + the lean judge prompts; `blocking/inc_build.py`, `inc_score.py`): for each chapter holding the later side of a seed, the judge gets every judge section the chapter touches, older rows first and the chapter's rows under `### new`, and reports only clashes with a new row (one Sonnet call per edited chapter) | ix13, ix15 (25 edited chapters) | Seeds flagged before verify: 28/40, same as the whole-book lean judge (28/40); flags 67 vs 45. Input per edit: median ~75 % of the full judge input (the main-character section is touched by almost every chapter) | Checking only an edited chapter keeps recall. It saves about a quarter of the input per edit, not more, so re-checking after every edit costs nearly a full check. Prompt caching (cache read 0.1×, write 1.25× for 5 min or 2× for 1 h) only pays when several checks share the same cached index within that window, e.g. checking a batch of edited chapters together: then each extra chapter costs ~0.1× of its old rows plus its new rows |
| oracle on Sonnet TSV rows (`oracle-rows-sonnet`) | ix13, ix15 | 31/40, 0 decoy flags | ceiling of one judge pass on these rows |
| Haiku extraction + Sonnet fill (`fill-sonnet`, 16 Sonnet calls instead of 49) | all dev | 41/80, 0 traps | 34/80 (p 0.07) |

Almost every seed (hit or miss) sits in the one giant file of main-character rows (150–450k chars); a second judge pass, property order and smaller pairwise files do not recover the oracle gap (31 vs 25/40), so the judge misses are not attention noise. Sonnet extraction reaches ~60 % on both splits (train books were already higher with Haiku: earlier prompts were shaped on them). It writes ~3× the rows and leaves 14 % of ≥25-word paragraphs without a row (Haiku: 48–52 %).

- **Noise**: the same config run twice gives 34 vs 39 kept (McNemar p = 0.125). A single run
  cannot show a gain under about 6/80; compare repeats or unions.
- **Funnel**: rows hold both sides of 79/80 seeds (60/80 with a shared entity word in rows at
  ±1 paragraph); every judge file that holds a seed's rows exists; the judge flags about half.
  The judge is the bottleneck, not grouping.
- **Unions of judge passes**: 1 → 39, 2 → 44, 3 → 47, 4 → 48 (any mix of views). Diminishing.
- **Smaller or more focused judge input did not help**: the judge finds fewer seeds in small
  groups than in the big ones. Long-list dilution is not the main cause here.
- **Property language is mixed** (38–76 % of properties in the book's language; the rest English).
- Code candidate pairs by shared words or by (entity, property category) reach only 9–34/80 seeds.
- **Oracles** (`exp.py oracle`): even when the judge is shown only the right rows, it finds 48/80;
  reading the paragraphs themselves, 54/80 (10 groups per file: same). So the ceiling of one judge
  pass is ~60–65 %, and reading text beats reading rows by ~6 seeds. Never found even with the
  text: mostly knowledge clashes (who was present needs the whole scene) and clashes the judge
  excuses.
- **Coverage gap**: 37–52 % of paragraphs with ≥25 words get no row from the fact pass. `fill`
  sends only those paragraphs again (one more Haiku pass, about half the book): judged 44/43 vs
  39/42 for base, kept 42/38 vs 34/39. Mean gain about +3: positive but inside the noise; keep it
  as a candidate and re-test on train books.

