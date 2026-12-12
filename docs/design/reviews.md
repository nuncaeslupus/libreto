# Design reviews

Every round of the Libreto concept was reviewed on an annotatable reader (claude-arsenal's `create_reader.py`): one HTML page with the document, a picture per screen and a note field under each section. The owner's notes were exported and committed next to the reader, and a baked copy keeps them read-only. GitHub shows those HTML files as source, so each record also has a **Markdown copy** with the pictures beside it, which GitHub renders at its link. Since claude-arsenal 5.28.0, `create_reader.py` writes that copy on every run: `<stem>-reader.md`, or `<stem>-reviewed.md` with `--bake`, and the pictures in `<stem>-img/`. The rounds up to draft 7 were converted once, from their finished readers, by a script that did the same; it went with the upgrade to 5.28.0 and is in the history at `5c49d4e`.

| Round | Reviewed | Document with the notes | Notes | Annotatable reader |
|---|---|---|---|---|
| Specification v1 | 2026-11-04 | [libreto-spec-v2 (reviewed)](../../status/libreto-spec-v2-2026-11-04-2150-reviewed.md) | 8 | [HTML](../../status/libreto-spec-v2-2026-11-04-2150-reader.html) |
| Concept 1 | 2026-11-06 | [libreto-screens-c1 (reviewed)](concepts/libreto-screens-c1-v1-2026-11-11-0004-reviewed.md) | 13 | [HTML](concepts/libreto-screens-c1-v1-2026-11-11-0004-reviewed.html) |
| Concept 2 | 2026-11-07 | [libreto-screens-c2 (reviewed)](concepts/libreto-screens-c2-v1-2026-11-11-0004-reviewed.md) | 20 | [HTML](concepts/libreto-screens-c2-v1-2026-11-11-0004-reviewed.html) |
| Walkthrough, draft 3 | 2026-11-08 | [libreto-screens-d3 (reviewed)](concepts/libreto-screens-d3-v1-2026-11-11-0005-reviewed.md) | 32 | [HTML](concepts/libreto-screens-d3-v1-2026-11-11-0005-reviewed.html) |
| Walkthrough, draft 4 | 2026-11-08 | [libreto-screens-d4 (reviewed)](concepts/libreto-screens-d4-v1-2026-11-11-0005-reviewed.md) | 9 | [HTML](concepts/libreto-screens-d4-v1-2026-11-11-0005-reviewed.html) |
| Walkthrough, draft 5 | 2026-11-13 | [libreto-screens-d5 (reviewed)](concepts-d4/libreto-screens-d5-v1-2026-11-11-0006-reviewed.md) | 73 | [HTML](concepts-d4/libreto-screens-d5-v1-2026-11-11-0006-reader.html) |
| Walkthrough, draft 6 | 2026-11-15 | [libreto-screens-d6 (reviewed)](concepts-d4/libreto-screens-d6-v1-2026-11-13-1917-reviewed.md) | 80 | [HTML](concepts-d4/libreto-screens-d6-v1-2026-11-13-1917-reader.html) |
| Walkthrough, draft 7 | in review | [libreto-screens-d7](concepts-d4/libreto-screens-d7-v1-2026-11-15-1931-reader.md) | — | [HTML](concepts-d4/libreto-screens-d7-v1-2026-11-15-1931-reader.html) |
| Walkthrough, draft 8 | 2026-12-09 | [libreto-screens-d8 (reviewed)](concepts-d8/libreto-screens-d8-v1-2026-12-12-1126-reviewed.md) | [132](concepts-d8/libreto-screens-d8-v1-2026-12-09-0219-notes.md) | outside the repository (57 MB); the reader is on PR #12 |
| Core questions before draft 9 | 2026-12-09 | [libreto-core-rethink-d9 (reviewed)](libreto-core-rethink-d9-v1-2026-12-09-1421-reviewed.md) | [44](libreto-core-rethink-d9-v1-2026-12-09-1509-notes.md) | [HTML](libreto-core-rethink-d9-v1-2026-12-09-1421-reviewed.html) |
| Core questions before draft 9, round 2 | 2026-12-09 | [libreto-core-rethink-d9-r2 (reviewed)](libreto-core-rethink-d9-r2-v1-2026-12-09-1542-reviewed.md) | [32](libreto-core-rethink-d9-r2-v1-2026-12-09-1638-notes.md) | [HTML](libreto-core-rethink-d9-r2-v1-2026-12-09-1542-reviewed.html) |
| Core questions before draft 9, round 3 | 2026-12-09 | [libreto-core-rethink-d9-r3 (reviewed)](libreto-core-rethink-d9-r3-v1-2026-12-09-1625-reviewed.md) | [23](libreto-core-rethink-d9-r3-v1-2026-12-09-1723-notes.md) | [HTML](libreto-core-rethink-d9-r3-v1-2026-12-09-1625-reviewed.html) |
| Core questions before draft 9, round 4 | 2026-12-09 | [libreto-core-rethink-d9-r4 (reviewed)](libreto-core-rethink-d9-r4-v1-2026-12-09-1647-reviewed.md) | [8](libreto-core-rethink-d9-r4-v1-2026-12-09-1745-notes.md) | [HTML](libreto-core-rethink-d9-r4-v1-2026-12-09-1647-reviewed.html) |
| Index specification v1 | 2026-12-10 | [libreto-index-spec v1 (reviewed)](libreto-index-spec-v1-2026-12-10-0029-reviewed.md) | 22 | [HTML](libreto-index-spec-v1-2026-12-10-0029-reviewed.html) |
| Index specification v2 | 2026-12-10, approved in the project thread with no new notes | [libreto-index-spec v2](libreto-index-spec-v2-2026-12-10-0055-reader.md) | 0 | [HTML](libreto-index-spec-v2-2026-12-10-0055-reader.html) |
| Screens, draft 9 (revision 1) | 2026-12-10 | [libreto-screens-d9 (reviewed)](concepts-d9/libreto-screens-d9-v1-2026-12-12-1126-reviewed.md) | [18](concepts-d9/libreto-screens-d9-v1-2026-12-10-1918-notes.md) | [HTML](concepts-d9/libreto-screens-d9-v1-2026-12-12-1126-reviewed.html) |

The notes exports themselves are in `concepts/review-notes-*.md` and `../../status/*-notes.md`; the current text of the walkthrough is `walkthrough.md`, and its screens are built from `concepts-d4/`.

To add a round: build the reader (`create_reader.py --input <the screens document> --output-dir <its folder>` writes `<stem>-reader.html` and, beside it, `<stem>-reader.md` with the pictures in `<stem>-img/`), review it and export the notes, then

```bash
python3 claude-arsenal/scripts/create_reader.py --input <the screens document>.md --notes <the notes export>.md --bake --output-dir <the reader's folder>
```

writes `<stem>-reviewed.html` and `<stem>-reviewed.md`, the notes under their sections. Commit the export, both reviewed files and the pictures in one commit, and link the `.md` here. The draft 7 row links its `-reader.md` until its notes come back. Rounds still on an open pull request (the outside critique of draft 7 and the screens of draft 8 on #12; the notes rethink and draft 9 revision 2 on #21) add their rows when it merges.
