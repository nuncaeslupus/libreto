# Experiment system for the Index (contradiction finding)

Treat the pipeline like a model being trained: books are split once into **train / dev / test**
(`books.json`), every change is a **config** (`configs/*.json`), every run is scored the same way
and appended to `log.jsonl`. Changes are kept only if they beat the baseline on dev by more than
the noise; test books are opened only at milestones.

Books live outside the repo (`<home>/ixNN/book/chNN.txt`); answer keys too
(`<home>/keys/norm/ixNN.json`, never visible to agents). Outputs go to `$EXP` (default `<home>/exp`).

## Commands

```bash
python3 exp.py plan   configs/base.json dev     # jobs.json: model calls still missing for the next stage
python3 exp.py score  configs/base.json dev     # found / judged / traps / other / chars, appended to log.jsonl
python3 exp.py funnel configs/base.json dev     # code only: where each seed is lost (rows, group, judge, verify)
python3 exp.py compare base base-r1 dev         # paired per-seed comparison: McNemar p + book bootstrap
```

Stages are cached by a hash of their inputs (prompt text, model, rep, code of details.py/names.py),
so a config only pays for the stages it changes. `rep` in a stage makes an independent repeat.
Each job in `jobs.json` is one model call (`{model, description, prompt}`); the prompt forbids
messaging tools and opening the keys folder.

## Config knobs

- `extract`: list of passes `{prompt, model, words_per_call, rep}`
- `group.mode`: `details` | `names` | `details+names` | `cat` (one section per entity word +
  property category; needs `EXP/props/<book>-N.json` from `prop-cat-step.md`)
- `group.order: "property"`: sort rows inside each section by property
- `group.split: N`: cut sections over N chars by entity, pack files of at most N chars
- `judge {prompts, model, rep}`, `verify {prompt, model, rep}`

## Results on dev (4 books, 80 planted errors, 2026-12-29/30)

| config | judged (before verify) | kept | traps |
|---|---|---|---|
| base | 39 | 34 | 0 |
| base, repeated (`base-r1`) | 42 | 39 | 0 |
| union of both | 44 | 40 | 0 |
| rows sorted by property | 37 | – | – |
| giant group split by person (40k files) | 35 | – | – |
| small groups person + property category | 15 | – | – |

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
