#!/usr/bin/env bash
# Runs the whole spike on the writer's machine. Prints results; nothing is saved
# elsewhere. Needs Node 20+, `claude` signed in with a Claude plan, and Ollama.
set -u
cd "$(dirname "$0")"
echo "== machine"; uname -srm; nproc; free -g 2>/dev/null | sed -n 2p
echo "== claude"; claude --version; claude auth status 2>&1 | grep -v -i -E "email|@" | head -5
echo "== A. claude -p, lean (Libreto's prompt, no tools)"; node claude_print.mjs lean 3 haiku
node claude_print.mjs lean 2 sonnet
echo "== B. claude -p, Claude Code's default prompt (for comparison)"; node claude_print.mjs default 2 haiku
echo "== C. ACP adapter (as Zed)"; timeout 180 node acp_client.mjs 2
echo "== D. local models"; node local_model.mjs ${MODELS:-qwen3:4b gemma3:4b qwen3:1.7b}
