// Spike: drive the user's own Claude Code headless (`claude -p`) and measure
// latency and tokens. Usage: node claude_print.mjs [lean|default] [runs] [model]
import { spawn } from 'node:child_process';
import { SYSTEM, QUESTION } from './sample.mjs';

const profile = process.argv[2] ?? 'lean';
const runs = Number(process.argv[3] ?? 3);
const model = process.argv[4] ?? 'haiku';

const base = ['-p', '--output-format', 'stream-json', '--verbose',
  '--include-partial-messages', '--no-session-persistence', '--model', model];
// lean = Libreto's own short instructions, no tools, no user settings/MCP/skills.
const lean = ['--system-prompt', SYSTEM, '--tools', '', '--setting-sources', '',
  '--strict-mcp-config', '--disable-slash-commands'];

function once() {
  return new Promise((resolve, reject) => {
    const t0 = performance.now();
    const args = [...base, ...(profile === 'lean' ? lean : []), '--', QUESTION];
    const p = spawn('claude', args, { cwd: '/tmp', stdio: ['ignore', 'pipe', 'pipe'] });
    let buf = '', first = null, result = null, text = '';
    p.stdout.setEncoding('utf8');
    p.stdout.on('data', (d) => {
      buf += d;
      let i;
      while ((i = buf.indexOf('\n')) >= 0) {
        const line = buf.slice(0, i); buf = buf.slice(i + 1);
        if (!line.trim()) continue;
        const ev = JSON.parse(line);
        if (ev.type === 'stream_event' && ev.event?.delta?.type === 'text_delta') {
          first ??= performance.now() - t0;
          text += ev.event.delta.text;
        }
        if (ev.type === 'result') result = ev;
      }
    });
    p.on('close', () => result?.is_error ? reject(new Error(result.result))
      : result ? resolve({
      firstTextMs: Math.round(first), totalMs: Math.round(performance.now() - t0),
      apiMs: result.duration_api_ms, usage: result.usage, costUsd: result.total_cost_usd, text,
    }) : reject(new Error('no result event')));
  });
}

for (let r = 0; r < runs; r++) {
  const m = await once();
  const u = m.usage;
  console.log(JSON.stringify({ profile, model, run: r + 1, firstTextMs: m.firstTextMs,
    totalMs: m.totalMs, apiMs: m.apiMs, input: u.input_tokens,
    cacheWrite: u.cache_creation_input_tokens, cacheRead: u.cache_read_input_tokens,
    output: u.output_tokens, costUsd: m.costUsd }));
  if (r === 0) console.log('  answer:', m.text.replace(/\n/g, ' ').slice(0, 300));
}
