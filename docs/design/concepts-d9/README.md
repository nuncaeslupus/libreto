# Concept screens, draft 9

Static HTML concepts rendered to PNG. Draft 9 redraws the app on `../core-decisions-d9.md` and
`../index-spec.md`: three places (Book · Notebook · Canon), the Inspector, the Prompter's bar and
Pending. Calm and neutral on purpose: only what is on screen is being decided. Magenta marks what is
new or changed since draft 8 and is not part of the app.

- `screens-d9.md`: the document, one `##` per screen with its context and its picture. It opens
  with "what changed since draft 8" and ends with the task table, the rules check, what was carried
  over from draft 8 and the questions.
- `lib.js`, `d9.css`: shared helpers and look. `screens/*.js`: one module per screen,
  `{id, file, title, tag, what, html}`.
- `node build.js [S01 …]` writes `<file>.html` and renders `<file>.png` (Playwright, 2×);
  `python3 shrink.py` then reduces the pictures to a palette.
- `claude-arsenal/scripts/create_reader.py --input docs/design/concepts-d9/screens-d9.md
  --output-dir docs/design/concepts-d9` writes the annotatable reader and its Markdown copy.
