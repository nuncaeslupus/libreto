# Sudowrite — competitor notes

Status: **research note** (2026-11-28). Read-only look at Sudowrite to learn from its strengths and avoid its mistakes. Facts come from its docs, its public feedback board and reviews (sources at the end); third-party claims are marked as unverified.

## What it is

- An AI that writes for you: Write (Auto, Guided, Tone Shift), Rewrite, Describe, Brainstorm, Expand, First Draft, Canvas, Chat, Visualize (images), plugins, series support.
- **Story Bible**: braindump, genre, style, synopsis, characters, worldbuilding, outline, scenes, draft.
- **Saliency Engine**: a hidden first pass that picks which Story Bible items reach the model. Items can be hidden with an eye icon.
- Models: in-house fiction models (Muse, Ballad) plus "30+" third-party models (Claude, OpenAI, open source). Exact list unverified.
- Pricing by credits: 10 / 22 / 44 USD a month billed yearly, 19 / 29 / 59 USD billed monthly ([plans](https://docs.sudowrite.com/plans--account/wBnmhtSyMcWtk2BLzifGkz/what-plans-are-available/mwfVvj2rGcKYs1BQy4Pdcb)); 225k / 1M / 2M credits, top plan rolls credits over.

## Observed failure: output unrelated to the writer's text

A two-sentence test in a new document produced text with nothing to do with what was written. Likely causes:

- Auto Write continues from the cursor using the text before it (up to 20k words) plus Story Bible fields. Its own docs say it "works best with a minimum of 20 words" and that with little or no text it writes "basically whatever the AI wants to write".
- An empty Story Bible gives no other anchor. Guided mode first proposes its own beats.
- Not only a cold-start problem: open feedback reports it **ignores the outline and the character bible** in set-up projects (a character's gender changed, beats skipped, a toddler became eight years old).
- The context the model saw is chosen by an opaque filter, so the writer cannot tell why it went wrong.

## Mistakes Libreto must not make

1. **Never generate from too little context.** If the text and Codex are too thin for a request, say so and ask ("write a bit more" / "fill in who is in this scene") instead of inventing.
2. **Show what the AI saw.** The context sent with a request (passages, Codex entries) is visible and editable before and after; no hidden selection.
3. **Codex facts are constraints, not hints.** A proposal that contradicts a Codex entry is flagged before it reaches the writer.
4. **No "generate 2,000 words".** The AI proposes small, reviewable changes (summary + before/after, nothing applied until accepted).
5. **No credit anxiety.** No regenerate-until-it-works loops; reuse cached results and rules first, AI last (see the token-saving rule in the spec).
6. **No default "AI voice".** Proposals follow the writer's own style; overwrought descriptive prose is a known complaint.

## What to learn from it

- A structured story bible that the AI consults validates the Codex idea.
- A relevance filter that sends only what matters saves tokens; ours must be visible.
- Small, concrete tools ("Describe" with the five senses, tone shift on a selection) are a good shape for proposals.

## Where Libreto differs

- Writer-first: the writer writes, the AI only proposes.
- Token-saving by design: AI at setup, then rules, indexes and cache.
- Claude subscription through MCP ("Connect Claude"), no separate credits.
- Own files, local, open source; DOCX/PDF export; game modules (nodes, ink, PO) as an extra.

## Risks

- Market leader with heavy marketing; many writers expect "AI for writers" to mean "writes for me". That is not Libreto's audience, but it shapes expectations.
- If Libreto's AI looks weaker at generation, its value must show in review and continuity instead.
- Community hostility to AI prose can spill over; transparency ("you wrote this") helps.

## Sources

- [Write docs](https://docs.sudowrite.com/using-sudowrite/1ow1qkGqof9rtcyGnrWUBS/write/pvxUvbQqYybfEosqx1sXjY)
- [Saliency Engine docs](https://docs.sudowrite.com/using-sudowrite/1ow1qkGqof9rtcyGnrWUBS/saliency-engine/4KL8gFeLZNvk8CEeXpfwB2)
- [Feedback: Muse ignores outline, character bible and logic](https://feedback.sudowrite.com/p/muse-ignores-outline-character-bible-and-logic)
- [Feedback board](https://feedback.sudowrite.com/) (report "AI missing details in text"; its direct link no longer resolves)
- [Pricing](https://www.sudowrite.com/pricing)
- [Review: 70,000 words vs ChatGPT](https://ucstrategies.com/news/sudowrite-review-i-tested-the-22-month-ai-against-chatgpt-across-70000-words/) (third party)
- [Muse 1.5 overview](https://aimojo.io/sudowrite-muse-1-5/) (third party, affiliate)
