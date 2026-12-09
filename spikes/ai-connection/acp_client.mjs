// Spike: drive the user's own Claude Code through ACP (as Zed does), with the
// official adapter. Measures start, session, first text, tokens.
// Usage: node acp_client.mjs [turns]   (needs: npx, and `claude` signed in)
import { spawn } from 'node:child_process';
import { SYSTEM, QUESTION } from './sample.mjs';

const turns = Number(process.argv[2] ?? 2);
const t0 = performance.now();
const ms = () => Math.round(performance.now() - t0);
const agent = spawn('npx', ['-y', '@agentclientprotocol/claude-agent-acp'],
  { cwd: '/tmp', stdio: ['pipe', 'pipe', 'inherit'] });

let nextId = 1, buf = '', firstText = null, text = '';
const pending = new Map();
const send = (msg) => agent.stdin.write(JSON.stringify({ jsonrpc: '2.0', ...msg }) + '\n');
const call = (method, params) => new Promise((resolve, reject) => {
  const id = nextId++; pending.set(id, { resolve, reject }); send({ id, method, params });
});

agent.stdout.setEncoding('utf8');
agent.stdout.on('data', (d) => {
  buf += d;
  let i;
  while ((i = buf.indexOf('\n')) >= 0) {
    const line = buf.slice(0, i); buf = buf.slice(i + 1);
    if (!line.trim()) continue;
    const m = JSON.parse(line);
    if (m.id != null && pending.has(m.id) && !m.method) {
      const p = pending.get(m.id); pending.delete(m.id);
      m.error ? p.reject(new Error(JSON.stringify(m.error))) : p.resolve(m.result);
    } else if (m.method === 'session/update') {
      const u = m.params.update;
      if (u.sessionUpdate === 'agent_message_chunk' && u.content?.type === 'text') {
        firstText ??= ms(); text += u.content.text;
      } else if (u.sessionUpdate === 'usage_update') {
        console.log(`  [${ms()}ms] usage_update`, JSON.stringify(u));
      } else if (u.sessionUpdate === 'tool_call') {
        console.log(`  [${ms()}ms] TOOL CALL (should not happen):`, u.title);
      }
    } else if (m.method === 'session/request_permission') {
      // A writing assistant never gets a permission: refuse everything.
      send({ id: m.id, result: { outcome: { outcome: 'cancelled' } } });
    } else if (m.id != null && m.method) {
      send({ id: m.id, error: { code: -32601, message: 'not supported by Libreto' } });
    }
  }
});

const init = await call('initialize', { protocolVersion: 1,
  clientCapabilities: { fs: { readTextFile: false, writeTextFile: false }, terminal: false } });
console.log(`[${ms()}ms] initialize ok; auth methods:`,
  (init.authMethods ?? []).map((a) => a.id).join(', ') || 'none');

const s = await call('session/new', {
  cwd: '/tmp', mcpServers: [],
  systemPrompt: { mode: 'override', content: [{ type: 'text', text: SYSTEM }] },
  _meta: { claudeCode: { options: { tools: [], settingSources: [], strictMcpConfig: true } } },
});
console.log(`[${ms()}ms] session/new ok`);

for (let t = 1; t <= turns; t++) {
  const start = performance.now(); firstText = null; text = '';
  const q = t === 1 ? QUESTION : 'Y ¿dónde está Vega? Una frase.';
  const r = await call('session/prompt', { sessionId: s.sessionId, prompt: [{ type: 'text', text: q }] });
  console.log(`[${ms()}ms] turn ${t}: firstText=${firstText == null ? '-' : Math.round(firstText - (start - t0))}ms`
    + ` total=${Math.round(performance.now() - start)}ms stop=${r.stopReason}`,
    r._meta ? JSON.stringify(r._meta).slice(0, 400) : '', r.usage ? JSON.stringify(r.usage) : '');
  console.log('  answer:', text.replace(/\n/g, ' ').slice(0, 300));
}
agent.kill();
