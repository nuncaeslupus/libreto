# Handover

## Where things stand (2026-12-27)

- **Design.** Core decisions after the draft 8 notes: `docs/design/core-decisions-d9.md`.
  The Index specification v2 is approved (`docs/design/index-spec.md`); v3 is proposed on
  PR #53 together with screens draft 9 revision 3, stacked on PR #21 (draft 9 revisions 1
  and 2). PR #12 still holds the outside critique of draft 7 and the draft 8 sources.
  Every review round is indexed in `docs/design/reviews/README.md`.
- **Test before specifying more** (owner's choice, 2026-12-27): prove the Index on a whole
  book, then prototype one walk through the screens, then show it to a few novelists.
- **Spikes** (throwaway, not product code): `spikes/ai-connection/` (how Libreto talks to a
  model, PR #18) and `spikes/index-poc/` (first Index proof on *Jekyll and Hyde* with
  planted errors; method and results in its README).
- **Merging**: `CLAUDE.md` § Reviewing and merging.

## What remains

1. The owner reviews draft 9 (PR #21, #53) and the Index specification v3.
2. Index proof: runs 1-8 done (`spikes/index-poc/README.md`). Next: contradiction misses
   (facts never extracted, relations held by another entity such as "the wife of X"), a
   held-out run with a writer's real draft, and the owner's verdict on which parts become
   spec v3.
3. Fix what the first run found: compare related properties and dates, sturdier merging
   of names.
