"""Run the jobs of jobs.json with any agentic command-line model (Claude Code, Gemini CLI, ...).

usage: python3 run_jobs.py JOBS.json MAP.json [--workers 4] [--dry-run]

MAP.json maps each job "model" (the tier names the configs use: "haiku", "sonnet", "opus")
to a command that reads the prompt on stdin and can read and write files, for example:

    {"haiku":  ["gemini", "-m", "gemini-2.5-flash", "--yolo"],
     "sonnet": ["claude", "-p", "--model", "sonnet", "--permission-mode", "acceptEdits"]}

Each job writes its own output file (the prompt names it); this runner only starts the
commands and logs their replies to JOBS.log. Plan again afterwards: jobs that wrote nothing
come back in the next plan. The plan skips extraction and judge files that exist (verifier files are checked),
so delete a broken (half-written or malformed) extraction or judge file before planning again.
A job that times out is stopped with every process it started.
"""
import argparse
import json
import os
import signal
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


def last_line(text):
    return (text.strip().splitlines() or [""])[-1][:200]


def run(cmd, job, timeout):
    """Run one job in its own process group; on timeout kill the whole group."""
    try:
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                             text=True, start_new_session=True)
    except OSError as e:
        return -1, type(e).__name__
    try:
        out, err = p.communicate(job["prompt"], timeout=timeout)
    except subprocess.TimeoutExpired:
        os.killpg(p.pid, signal.SIGKILL)
        p.communicate()
        return -1, "TimeoutExpired"
    reply = last_line(out)
    if p.returncode:
        reply = f"{reply} | stderr: {last_line(err)}"
    return p.returncode, reply


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("jobs")
    ap.add_argument("map")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--timeout", type=int, default=1800)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    jobs = json.loads(Path(a.jobs).read_text(encoding="utf-8"))
    cmds = json.loads(Path(a.map).read_text(encoding="utf-8"))
    missing = sorted({j["model"] for j in jobs} - cmds.keys())
    if missing:
        raise SystemExit(f"no command for model(s): {', '.join(missing)}")
    if a.dry_run:
        for i, j in enumerate(jobs):
            print(i, " ".join(cmds[j["model"]]), "<-", j["description"])
        return
    log = Path(a.jobs).with_suffix(".log")
    with ThreadPoolExecutor(a.workers) as ex, log.open("a", encoding="utf-8") as out:
        futs = [ex.submit(run, cmds[j["model"]], j, a.timeout) for j in jobs]
        for i, (j, f) in enumerate(zip(jobs, futs)):
            code, reply = f.result()
            out.write(json.dumps({"i": i, "desc": j["description"], "code": code, "reply": reply}, ensure_ascii=False) + "\n")
            print(i, code, reply)


if __name__ == "__main__":
    main()
