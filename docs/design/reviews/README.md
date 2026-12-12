# Design reviews: how Libreto is being designed

Libreto is designed in short rounds between one person who decides and an AI that drafts. The AI writes a
document or draws the screens; the owner reads it in an annotatable reader and leaves a note under
any paragraph or screen; the next draft answers every note, and says how. Nothing is built until the
design is settled.

Each round below keeps that record: **the document as it was reviewed, with the owner's notes under
the sections they are about**, the notes as exported, and the reader itself. 16 rounds and
514 notes so far.

## The rounds

| Round | Reviewed | Document with the notes | Notes | Annotatable reader |
|---|---|---|---|---|
| Specification v1 | 2026-11-04 | [libreto-spec-v2 (reviewed)](../../../status/libreto-spec-v1-2026-11-04-2150-reviewed.md) | 8 | [HTML](../../../status/libreto-spec-v2-2026-11-04-2150-reader.html) |
| Concept 1 | 2026-11-06 | [libreto-screens-c1 (reviewed)](01-concept-c1/libreto-screens-c1-v1-2026-11-11-0004-reviewed.md) | 13 | [HTML](01-concept-c1/libreto-screens-c1-v1-2026-11-11-0004-reviewed.html) |
| Concept 2 | 2026-11-07 | [libreto-screens-c2 (reviewed)](02-concept-c2/libreto-screens-c2-v1-2026-11-11-0004-reviewed.md) | 20 | [HTML](02-concept-c2/libreto-screens-c2-v1-2026-11-11-0004-reviewed.html) |
| Walkthrough, draft 3 | 2026-11-08 | [libreto-screens-d3 (reviewed)](03-walkthrough-d3/libreto-screens-d3-v1-2026-11-11-0005-reviewed.md) | 32 | [HTML](03-walkthrough-d3/libreto-screens-d3-v1-2026-11-11-0005-reviewed.html) |
| Walkthrough, draft 4 | 2026-11-08 | [libreto-screens-d4 (reviewed)](04-walkthrough-d4/libreto-screens-d4-v1-2026-11-11-0005-reviewed.md) | 9 | [HTML](04-walkthrough-d4/libreto-screens-d4-v1-2026-11-11-0005-reviewed.html) |
| Walkthrough, draft 5 | 2026-11-13 | [libreto-screens-d5 (reviewed)](05-walkthrough-d5/libreto-screens-d5-v1-2026-11-11-0006-reviewed.md) | 73 | [HTML](05-walkthrough-d5/libreto-screens-d5-v1-2026-11-11-0006-reader.html) |
| Walkthrough, draft 6 | 2026-11-15 | [libreto-screens-d6 (reviewed)](06-walkthrough-d6/libreto-screens-d6-v1-2026-11-13-1917-reviewed.md) | 80 | [HTML](06-walkthrough-d6/libreto-screens-d6-v1-2026-11-13-1917-reader.html) |
| Walkthrough, draft 7 | in review | [libreto-screens-d7](07-walkthrough-d7/libreto-screens-d7-v1-2026-11-15-1931-reader.md) | — | [HTML](07-walkthrough-d7/libreto-screens-d7-v1-2026-11-15-1931-reader.html) |
| Walkthrough, draft 8 | 2026-12-09 | [libreto-screens-d8 (reviewed)](08-walkthrough-d8/libreto-screens-d8-v1-2026-12-12-1126-reviewed.md) | [132](08-walkthrough-d8/libreto-screens-d8-v1-2026-12-09-0219-notes.md) | outside the repository (57 MB); the reader is on PR #12 |
| Core questions before draft 9 | 2026-12-09 | [libreto-core-rethink-d9 (reviewed)](09-core-rethink-r1/libreto-core-rethink-d9-v1-2026-12-09-1421-reviewed.md) | [44](09-core-rethink-r1/libreto-core-rethink-d9-v1-2026-12-09-1509-notes.md) | [HTML](09-core-rethink-r1/libreto-core-rethink-d9-v1-2026-12-09-1421-reviewed.html) |
| Core questions before draft 9, round 2 | 2026-12-09 | [libreto-core-rethink-d9-r2 (reviewed)](10-core-rethink-r2/libreto-core-rethink-d9-r2-v1-2026-12-09-1542-reviewed.md) | [32](10-core-rethink-r2/libreto-core-rethink-d9-r2-v1-2026-12-09-1638-notes.md) | [HTML](10-core-rethink-r2/libreto-core-rethink-d9-r2-v1-2026-12-09-1542-reviewed.html) |
| Core questions before draft 9, round 3 | 2026-12-09 | [libreto-core-rethink-d9-r3 (reviewed)](11-core-rethink-r3/libreto-core-rethink-d9-r3-v1-2026-12-09-1625-reviewed.md) | [23](11-core-rethink-r3/libreto-core-rethink-d9-r3-v1-2026-12-09-1723-notes.md) | [HTML](11-core-rethink-r3/libreto-core-rethink-d9-r3-v1-2026-12-09-1625-reviewed.html) |
| Core questions before draft 9, round 4 | 2026-12-09 | [libreto-core-rethink-d9-r4 (reviewed)](12-core-rethink-r4/libreto-core-rethink-d9-r4-v1-2026-12-09-1647-reviewed.md) | [8](12-core-rethink-r4/libreto-core-rethink-d9-r4-v1-2026-12-09-1745-notes.md) | [HTML](12-core-rethink-r4/libreto-core-rethink-d9-r4-v1-2026-12-09-1647-reviewed.html) |
| Index specification v1 | 2026-12-10 | [libreto-index-spec v1 (reviewed)](13-index-spec-v1/libreto-index-spec-v1-2026-12-10-0029-reviewed.md) | 22 | [HTML](13-index-spec-v1/libreto-index-spec-v1-2026-12-10-0029-reviewed.html) |
| Index specification v2 | 2026-12-10, approved in the project thread with no new notes | [libreto-index-spec v2](14-index-spec-v2/libreto-index-spec-v2-2026-12-10-0055-reader.md) | 0 | [HTML](14-index-spec-v2/libreto-index-spec-v2-2026-12-10-0055-reader.html) |
| Screens, draft 9 (revision 1) | 2026-12-10 | [libreto-screens-d9 (reviewed)](15-screens-d9-r1/libreto-screens-d9-v1-2026-12-12-1126-reviewed.md) | [18](15-screens-d9-r1/libreto-screens-d9-v1-2026-12-10-1918-notes.md) | [HTML](15-screens-d9-r1/libreto-screens-d9-v1-2026-12-12-1126-reviewed.html) |

Each round has its own folder here (`NN-name/`) with a short README. The specification v1 round stays
in `status/` beside the specification it reviewed. Rounds still on an open pull request (the outside
critique of draft 7 and the draft 8 sources on #12; the notes rethink and draft 9 revision 2 on #21)
get their folder when it merges.

## How a round is recorded

The readers are built with claude-arsenal's `create_reader.py`: one HTML page with the document, a picture
per screen and a note field under each section. GitHub shows HTML as source, so each run also writes a
Markdown copy with the pictures beside it, which GitHub renders.

1. Build the reader: `create_reader.py --input <the document> --output-dir <its folder>` writes
   `<stem>-reader.html` and `<stem>-reader.md` with the pictures in `<stem>-img/`.
2. When the notes come back, before the document changes, bake them:

   ```bash
   python3 claude-arsenal/scripts/create_reader.py --input <the document>.md --notes <the export>.md --bake --output-dir <its folder>
   ```

   This writes `<stem>-reviewed.html` and `<stem>-reviewed.md`, with the notes under their sections.
3. Move the export, both reviewed files and their pictures into a new `reviews/NN-name/` with a
   README like the others, add the row above, and commit it all in one commit.

The gate checks it: `reader_check.py branch --index docs/design/reviews/README.md` (the
`host-gate` in `arsenal/config.toml`) fails on a notes export with no reviewed copy beside it, or a
reviewed copy this page does not link, and the session-start board names any unbaked export.
