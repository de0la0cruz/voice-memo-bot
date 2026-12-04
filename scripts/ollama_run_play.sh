#!/usr/bin/env bash
# ollama_run_play.sh — have local Ollama DRIVE a voice-memo-bot play end to end (write-forward, 2026-12-04).
#
# Why: ./run.exe only asks Ollama for a plan and prints it; nothing it says is ever executed,
# so Ollama had never actually run an app. This runner:
#   1. feeds the play's SOP + playcard entry to Ollama (/api/generate, temperature 0),
#   2. asks it for the ONE exact shell command for the play,
#   3. checks that command against a strict allowlist (read-only planner flags only),
#   4. executes it from the repo root and records evidence (command, Ollama excerpt, exit code, ET times).
#
# Supported play: 111 vmb.yt.upload-plan (scripts/yt_upload_plan.py — never uploads, never opens Chrome,
# never writes the ledger). Any command that is not on the allowlist is refused (exit 4), never run.
#
# Usage: scripts/ollama_run_play.sh [vmb.yt.upload-plan] [N]
# Env:   OLLAMA_HOST (default http://127.0.0.1:11434), OLLAMA_MODEL (default qwen3-coder:30b),
#        VMB_RUN_LOG_DIR (default ~/tmp/vmb-ollama-runs; evidence JSON goes there, outside the repo)
# Never reads .env, tokens or credentials. Writes nothing inside the repo.
set -u
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PLAY="${1:-vmb.yt.upload-plan}"
N="${2:-1}"
export REPO PLAY N
exec python3 - <<'PYEOF'
import datetime, json, os, re, subprocess, sys, time, urllib.request
from zoneinfo import ZoneInfo
ET = ZoneInfo("America/Detroit")
REPO, PLAY, N = os.environ["REPO"], os.environ["PLAY"], os.environ["N"]
HOST = (os.environ.get("OLLAMA_HOST") or "http://127.0.0.1:11434").rstrip("/")
if "://" not in HOST: HOST = "http://" + HOST
MODEL = os.environ.get("OLLAMA_MODEL") or "qwen3-coder:30b"
LOGDIR = os.path.expanduser(os.environ.get("VMB_RUN_LOG_DIR") or "~/tmp/vmb-ollama-runs")
PLAYS = {"vmb.yt.upload-plan": {"id": 111, "sop": "docs/SOP-YOUTUBE-MANUAL-UPLOAD.md",
         "allow": r"^python3 scripts/yt_upload_plan\.py(?: --n [0-9]{1,3}| --json| --include-holds)*$"}}
def now(): return datetime.datetime.now(ET)
def stamp(d): return d.strftime("%Y-%m-%d %I:%M:%S %p ET")
if PLAY not in PLAYS:
    print(f"ollama_run_play.sh: unsupported play {PLAY!r}; supported: {', '.join(PLAYS)}", file=sys.stderr); sys.exit(2)
if not re.fullmatch(r"[0-9]{1,3}", N) or int(N) < 1:
    print("ollama_run_play.sh: N must be 1..999", file=sys.stderr); sys.exit(2)
spec = PLAYS[PLAY]
sop = open(os.path.join(REPO, spec["sop"]), encoding="utf-8").read()
card = None
_pc = os.path.join(REPO, "playcard.json")
if os.path.exists(_pc):
    _d = json.load(open(_pc, encoding="utf-8"))
    for _k in ("bot_commands", "owner_commands", "plays"):
        for _p in _d.get(_k) or []:
            if isinstance(_p, dict) and _p.get("id") == spec["id"]:
                card = _p
helptxt = subprocess.run([sys.executable, "scripts/yt_upload_plan.py", "--help"], cwd=REPO,
                         capture_output=True, text=True).stdout
prompt = (
    f"You are the executor for play {spec['id']} `{PLAY}` in the voice-memo-bot repo (cwd = repo root).\n"
    f"Playcard entry: {json.dumps(card, ensure_ascii=False)}\n\n=== SOP ({spec['sop']}) ===\n{sop}\n\n"
    f"=== planner --help ===\n{helptxt}\n"
    f"Task: output the exact shell command that produces the YouTube manual-upload plan for the next {N} memo(s), "
    "as a dry run (the planner never uploads). Use the planner's JSON output. "
    "Reply with ONLY the command on a single line, no prose, no code fences."
)
d0 = now(); t0 = time.time()
rec = {"play": PLAY, "play_id": spec["id"], "n": int(N), "model": MODEL, "host": HOST, "repo": REPO,
       "started_et": stamp(d0)}
try:
    req = urllib.request.Request(HOST + "/api/generate", json.dumps({
        "model": MODEL, "prompt": prompt, "stream": False,
        "options": {"temperature": 0, "num_ctx": 16384}}).encode(), {"Content-Type": "application/json"})
    out = json.load(urllib.request.urlopen(req, timeout=int(os.environ.get("OLLAMA_TIMEOUT", "900"))))
    resp = (out.get("response") or "").strip()
    rec.update({"ollama_ok": True, "ollama_model_reported": out.get("model"),
                "ollama_eval_count": out.get("eval_count"), "ollama_total_duration_s": round((out.get("total_duration") or 0) / 1e9, 2)})
except Exception as e:
    resp = ""; rec.update({"ollama_ok": False, "ollama_error": str(e)})
rec["ollama_secs"] = round(time.time() - t0, 1)
rec["ollama_response_excerpt"] = resp[:600]
cmd = ""
for line in resp.replace("```bash", "").replace("```sh", "").replace("```", "").splitlines():
    line = line.strip().strip("`").strip()
    if line.startswith("$ "): line = line[2:]
    if line.startswith("python3 "):
        cmd = line; break
rec["command_from_ollama"] = cmd
if not cmd or not re.fullmatch(spec["allow"], cmd):
    rec.update({"executed": False, "refused": True, "reason": "Ollama command missing or not on the allowlist",
                "finished_et": stamp(now()), "exit_code": 4})
else:
    r = subprocess.run(cmd.split(), cwd=REPO, capture_output=True, text=True)
    rec.update({"executed": True, "refused": False, "exit_code": r.returncode,
                "stdout_excerpt": r.stdout[:1500], "stderr_excerpt": r.stderr[:600], "finished_et": stamp(now())})
    if "--json" in cmd and r.returncode == 0:
        try:
            j = json.loads(r.stdout)
            rec["plan_summary"] = {"uploads_authorized": j.get("uploads_authorized"), "count": j.get("count"),
                                   "next_memos": [e["memo"] for e in j.get("episodes", [])],
                                   "skipped_before_fill": j.get("skipped_before_fill", [])[:10]}
        except Exception as e:
            rec["plan_summary_error"] = str(e)
os.makedirs(LOGDIR, exist_ok=True)
path = os.path.join(LOGDIR, d0.strftime("%Y%m%dT%H%M%S") + f"-{PLAY}.json")
with open(path, "x", encoding="utf-8") as fh:
    json.dump(rec, fh, ensure_ascii=False, indent=1)
rec["evidence_file"] = path
print(json.dumps(rec, ensure_ascii=False, indent=1))
sys.exit(rec["exit_code"])
PYEOF
