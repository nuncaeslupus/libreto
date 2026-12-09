// Spike: a local model through Ollama's HTTP API (http://localhost:11434).
// Measures load, first token, speed, and checks name typing in Spanish.
// Usage: node local_model.mjs <model> [<model>...]   e.g. qwen3:4b gemma3:4b
import { SYSTEM, QUESTION, TYPING } from './sample.mjs';

const EXPECTED = { Vega: 'person', Kit: 'person', Alberta: 'person',
  'Blue Lamp': 'place', Verdi: 'place' };
const URL = process.env.OLLAMA_URL ?? 'http://localhost:11434';

async function chat(model, prompt, json) {
  const t0 = performance.now();
  const res = await fetch(`${URL}/api/chat`, { method: 'POST', body: JSON.stringify({
    model, stream: true, think: false, ...(json ? { format: 'json' } : {}),
    options: { temperature: 0 },
    messages: [{ role: 'system', content: SYSTEM }, { role: 'user', content: prompt }] }) });
  if (!res.ok) throw new Error(`${res.status} ${await res.text()}`);
  let first = null, text = '', last = null, buf = '';
  const dec = new TextDecoder();
  for await (const chunk of res.body) {
    buf += dec.decode(chunk, { stream: true });
    let i;
    while ((i = buf.indexOf('\n')) >= 0) {
      const m = JSON.parse(buf.slice(0, i)); buf = buf.slice(i + 1);
      if (m.error) throw new Error(`ollama: ${m.error}`);
      if (m.message?.content) { first ??= performance.now() - t0; text += m.message.content; }
      if (m.done) last = m;
    }
  }
  if (!last) throw new Error('ollama: stream ended early');
  return { text, firstMs: Math.round(first), totalMs: Math.round(performance.now() - t0),
    loadMs: Math.round(last.load_duration / 1e6), inTok: last.prompt_eval_count,
    outTok: last.eval_count, tokPerS: +(last.eval_count / (last.eval_duration / 1e9)).toFixed(1) };
}

function score(text) {
  let got = {};
  try { got = JSON.parse(text); } catch { return { ok: 0, of: 5, note: 'invalid JSON' }; }
  const norm = Object.fromEntries(Object.entries(got).map(([k, v]) =>
    [k.replace(/^(el|la|calle)\s+/i, '').trim(), String(v).toLowerCase()]));
  const ok = Object.entries(EXPECTED).filter(([k, v]) => norm[k] === v).length;
  return { ok, of: 5, extra: Object.keys(norm).filter((k) => !(k in EXPECTED)) };
}

for (const model of process.argv.slice(2)) {
  const typing = await chat(model, TYPING, true);
  const answer = await chat(model, QUESTION, false);
  const { text: tText, ...tStats } = typing;
  const { text: aText, ...aStats } = answer;
  console.log(JSON.stringify({ model, task: 'typing', ...tStats, score: score(tText) }));
  console.log(JSON.stringify({ model, task: 'question', ...aStats }));
  console.log('  answer:', aText.replace(/\n/g, ' ').slice(0, 300));
}
