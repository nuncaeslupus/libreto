# AI-connection spike: results

Date: 2026-12-09
Machine: Intel Core i5-12450H (12 threads), 14 GiB RAM (~2.5 GiB free while running, desktop apps open), NVIDIA RTX 4060 Mobile present but its driver was broken (NVML version mismatch), so Ollama ran on CPU. Linux 6.17, x86_64.
Claude Code: 2.1.340. Plan: Max (5x).
Ollama: 0.40.18, already installed system-wide and running (nothing installed). Pulled qwen3:1.7b only (disk had 8.9 GB free). qwen2.5:3b was already on the machine and was added to the run.

## Incident

Section D ran out of memory while loading qwen2.5:3b: the kernel OOM killer closed the Claude desktop app and `run.sh` died (exit 137). qwen3:1.7b had already finished. Free RAM stayed under 4 GB afterwards, so the local models were not run again. gemma3:4b and qwen3:4b were not tested (disk and RAM).

## Raw output

### A. `claude -p`, lean (Libreto's prompt, no tools)
```
{"profile":"lean","model":"haiku","run":1,"firstTextMs":1179,"totalMs":2493,"apiMs":1388,"input":2,"cacheWrite":1071,"cacheRead":0,"output":123,"costUsd":0.00027590000000000004}
{"profile":"lean","model":"haiku","run":2,"firstTextMs":1748,"totalMs":2818,"apiMs":1787,"input":2,"cacheWrite":1071,"cacheRead":0,"output":191,"costUsd":0.0003099}
{"profile":"lean","model":"haiku","run":3,"firstTextMs":1710,"totalMs":2832,"apiMs":1735,"input":2,"cacheWrite":1071,"cacheRead":0,"output":223,"costUsd":0.0003259}
{"profile":"lean","model":"sonnet","run":1,"firstTextMs":727,"totalMs":2057,"apiMs":1027,"input":2,"cacheWrite":1050,"cacheRead":0,"output":83,"costUsd":0.005033999999999999}
{"profile":"lean","model":"sonnet","run":2,"firstTextMs":755,"totalMs":2349,"apiMs":1290,"input":2,"cacheWrite":1050,"cacheRead":0,"output":117,"costUsd":0.005374}
```
Haiku answer (run 1, cut by the script): "Alberta es un personaje que aún no aparece en escena: solo sabemos por Kit que salió con un paraguas rojo y que prometió volver antes del cierre del Blue Lamp. …"
Sonnet answer: "Alberta es alguien a quien Vega busca, y la escena no aclara su relación con ella ni con el Blue Lamp. Sabemos solo que se fue con un paraguas rojo y que, según Kit, volverá antes del cierre."

### B. `claude -p`, Claude Code's default prompt
```
{"profile":"default","model":"haiku","run":1,"firstTextMs":2023,"totalMs":3171,"apiMs":2242,"input":2,"cacheWrite":18755,"cacheRead":24311,"output":242,"costUsd":0.0041153100000000005}
{"profile":"default","model":"haiku","run":2,"firstTextMs":2213,"totalMs":3499,"apiMs":2394,"input":2,"cacheWrite":13059,"cacheRead":30009,"output":280,"costUsd":0.00305209}
```

### C. ACP adapter (as Zed)
No login needed: `initialize ok; auth methods: none`. initialize took ~21 s (adapter start-up); session/new ~0.3 s more. The adapter used the session's default model (Opus), with a Haiku side call in turn 1.
```
turn 1: firstText=951ms total=4244ms stop=end_turn tokens in=2 cacheWrite=1046 cacheRead=0 out=97 cost=0.0105187
turn 2: firstText=1612ms total=4784ms stop=end_turn tokens in=2 cacheWrite=79014 cacheRead=0 out=72 cost=0.6440787 (cumulative)
```
Turn 2 wrote 79k tokens to cache (the context jumped from 1,145 to 79,019 between turns), so its cost jumped to $0.63. The adapter also printed "Unexpected case: post_turn_summary" twice (harmless).
Answers: "Alberta es alguien a quien Vega busca y a quien Kit conoce, aunque la escena no aclara su relación con ninguno de los dos. …" / "Vega está en el Blue Lamp, sentada junto a la ventana con un café y mirando la calle Verdi."

### D. Local models (Ollama, CPU)
```
{"model":"qwen3:1.7b","task":"typing","firstMs":6122,"totalMs":6528,"loadMs":4976,"inTok":192,"outTok":13,"tokPerS":31.6,"score":{"ok":0,"of":5,"extra":["nombre","tipo"]}}
{"model":"qwen3:1.7b","task":"question","firstMs":859,"totalMs":1909,"loadMs":4,"inTok":195,"outTok":30,"tokPerS":28.5}
qwen2.5:3b: OOM while loading, no result.
```
qwen3:1.7b answer: "Alberta es la mujer que se fue con el paraguas rojo. Se sabe que ella dijo que volvería antes del cierre."

## Summary

| Route | Model | First text ms | Total ms | In / cache write / cache read / out | Cost USD | Typing score |
|---|---|---|---|---|---|---|
| A claude -p lean | haiku (avg of 3) | 1546 | 2714 | 2 / 1071 / 0 / 179 | 0.00030 | – |
| A claude -p lean | sonnet (avg of 2) | 741 | 2203 | 2 / 1050 / 0 / 100 | 0.0052 | – |
| B claude -p default prompt | haiku (avg of 2) | 2118 | 3335 | 2 / 15907 / 27160 / 261 | 0.0036 | – |
| C ACP turn 1 | opus (default) | 951 | 4244 | 2 / 1046 / 0 / 97 | 0.0105 | – |
| C ACP turn 2 | opus (default) | 1612 | 4784 | 2 / 79014 / 0 / 72 | 0.6336 | – |
| D Ollama, CPU | qwen3:1.7b typing | 6122 (5 s load) | 6528 | 192 / – / – / 13 | 0 | 0/5 (wrong keys: nombre, tipo) |
| D Ollama, CPU | qwen3:1.7b question | 859 | 1909 | 195 / – / – / 30 | 0 | – |
| D Ollama, CPU | qwen2.5:3b | – | – | – | – | OOM |

Costs are what Claude Code reports; on a Max plan they count against usage limits, not money.
