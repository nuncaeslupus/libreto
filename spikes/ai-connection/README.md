# Spike: how Libreto talks to AI

Throw-away technical test (core-rethink d9, question C4). Not product code.
Goal: prove feasibility, latency, token cost and limits of two routes before the
screens are final:

1. **Claude through the writer's own Claude Code** — headless `claude -p`, and
   the ACP adapter that Zed and other editors use.
2. **A local model** through Ollama.

ChatGPT sign-in comes later (no account yet).

## Run

On the writer's machine (Linux), with Node 20+, `claude` signed in with a Claude
plan, and Ollama running:

```bash
bash spikes/ai-connection/run.sh            # MODELS="qwen3:4b" to choose models
```

| Script | Measures |
|---|---|
| `claude_print.mjs [lean\|default] [runs] [model]` | `claude -p` start-to-first-text, total, tokens, cost; `lean` = Libreto's short prompt, no tools, no user settings |
| `acp_client.mjs [turns]` | the same through ACP (`@agentclientprotocol/claude-agent-acp`), plus a second turn in the same session |
| `local_model.mjs <model>...` | load time, first token, tokens/s, and a 5-name typing check in Spanish |

Test text: an invented Spanish scene with the placeholder cast (`sample.mjs`).

## Findings so far (before running on a real machine)

- **Terms (checked 2026-12-09, code.claude.com legal-and-compliance).** An app may
  not offer Claude.ai sign-in itself, nor hold or route the writer's tokens. It
  *may* run the **unmodified** Claude Code that the writer signed into with their
  own plan. So Libreto must never touch credentials: it starts `claude`, and the
  sign-in is Claude Code's own (`claude auth login --claudeai`, a browser page).
  Still a gray area for a product: ask Anthropic in writing before release.
- **Billing.** With a Claude-plan sign-in, `claude -p`, Agent SDK and ACP use
  draw from the writer's **plan limits**, like chat (support.claude.com article
  15036540: a separate Agent SDK credit was announced in May 2026 and paused on
  2026-06-15). So Libreto's tokens eat the same limits the writer uses to chat
  with Claude: the "save tokens" rule stays a hard requirement. The dollar costs
  below are Claude Code's API-price estimates, useful to compare routes.
- **No terminal needed for sign-in.** The ACP adapter advertises its login as a
  command (`claude auth login --claudeai`) that the client can run itself; it
  opens the browser. Libreto can run it behind a "Connect Claude" button.
- **Control.** Both routes accept Libreto's own system prompt (replacing Claude
  Code's) and an empty tool list: `--system-prompt … --tools "" --setting-sources ""`
  for `claude -p`; `systemPrompt: {mode: "override"}` and
  `_meta.claudeCode.options` in ACP `session/new`. Permission requests are
  refused by the client. ACP handshake (`initialize`, `session/new`) verified;
  prompts need a signed-in machine.
- **`--bare` cannot be used**: it ignores the subscription login (API key only).

Numbers: `results.md` (one laptop, i5-12450H, 14 GiB RAM, GPU unusable).

## Conclusions

1. **`claude -p` with Libreto's own prompt is the route.** ~1.0k input tokens,
   first text 0.7–1.5 s, total 2–3 s; Haiku $0.0003 and Sonnet $0.005 a question.
   Claude Code's default prompt costs ~15x more (43k tokens) for the same answer.
2. **ACP adapter: not as is.** 21 s to start, picked Opus by default, and its
   second turn grew to 79k tokens ($0.63). Libreto cannot control what it adds.
   If Libreto ever needs ACP, it must set the model and keep each call one-shot.
3. **One-shot calls with Libreto's own package** (no provider-side memory) give
   predictable cost; confirms the r4 rule "Libreto sends its own short package".
4. **Local model: not a default.** On this laptop (CPU only) a 3B model ran the
   machine out of memory and closed other apps; a 1.7B model answered simple
   questions but failed structured JSON (0/5). A local model must be opt-in,
   small, loaded only while used, with a memory check first; Index typing
   cannot rely on it.
5. Still to test: sign-in from a machine with no Claude Code session, ChatGPT.
