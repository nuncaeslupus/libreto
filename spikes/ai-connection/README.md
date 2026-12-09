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
- **Billing.** Since May 2026, programmatic use (`claude -p`, Agent SDK, ACP)
  draws from a monthly **Agent SDK credit** at API prices (Pro $20, Max 5x $100,
  Max 20x $200), not from the chat limits; no roll-over; past it, pay-as-you-go
  or stop. So for the writer every token Libreto sends is real money: the
  "save tokens" rule is a hard requirement, not a nicety.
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

Numbers: see `results.md` once `run.sh` has run on a real machine.
