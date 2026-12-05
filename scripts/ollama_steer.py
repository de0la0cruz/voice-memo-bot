#!/usr/bin/env python3
"""ollama_steer.py — Ollama steers the voice-memo posting run; Claude Code carries out the steps (2026-12-05, write-forward).

Edgar 2026-12-05: transfer all context and the critical path to Ollama at the largest model on the Studio;
steer it, and use Claude's tools where it lacks tools ("be that which serves it rather than that which hinders it").

  ollama_steer.py                 one planning turn: live state -> Ollama -> validated steps -> ledger
  ollama_steer.py --loop 8        a planning turn every 8 minutes (visible Terminal)
  ollama_steer.py state           print the live state only (no model call)
  ollama_steer.py done PLATFORM MEMO STATUS [URL] [note...]
                                  Claude reports a carried-out step (STATUS: POSTED / FAILED / SKIPPED / WAITING)

Reads docs/OLLAMA-HANDOFF-2026-12-05.md, data/vm-posting-audit.jsonl and the pre-flight guard. Writes only by appending:
ledger/ollama-steer.jsonl and execution-log.md. Never posts, never opens a browser, never reads secrets.
Env: OLLAMA_HOST (default http://127.0.0.1:11434), OLLAMA_MODEL (default: largest installed, preferring llama3.3:70b-32k).
"""
import datetime, json, os, re, sys, time, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import preflight  # noqa: E402

HOST = (os.environ.get("OLLAMA_HOST") or "http://127.0.0.1:11434").rstrip("/")
HANDOFF = os.path.join(ROOT, "docs", "OLLAMA-HANDOFF-2026-12-05.md")
LEDGER = os.path.join(ROOT, "ledger", "ollama-steer.jsonl")
EXECLOG = os.path.join(ROOT, "execution-log.md")
AUDIT = os.path.join(ROOT, "data", "vm-posting-audit.jsonl")
PLATS = ["x", "facebook", "instagram_pure_atheologist", "instagram_edgar.dela.cruz", "youtube", "bluesky"]
SPACING_MIN = {"x": 8, "facebook": 8, "instagram_pure_atheologist": 8, "instagram_edgar.dela.cruz": 8, "youtube": 10, "bluesky": 2}
BLOCKED = {"instagram_edgar.dela.cruz": "not signed in on the Studio Chrome; Edgar must sign in himself (never type a password)"}
FIRST, LAST = 159, 260
C = {"g": "\033[32m", "y": "\033[33m", "r": "\033[31m", "c": "\033[36m", "b": "\033[1m", "0": "\033[0m"}


def now_et():
    return datetime.datetime.now()


def fmt(dt):
    return dt.strftime("%Y-%m-%d %-I:%M %p ET")


def parse_et(s):
    try:
        return datetime.datetime.strptime(s.replace(" ET", ""), "%Y-%m-%d %I:%M %p")
    except (ValueError, AttributeError):
        return None


def append(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "a", encoding="utf-8") as f:
        f.write(text)


def pick_model():
    if os.environ.get("OLLAMA_MODEL"):
        return os.environ["OLLAMA_MODEL"]
    try:
        tags = json.load(urllib.request.urlopen(HOST + "/api/tags", timeout=10)).get("models", [])
    except Exception:
        return "llama3.3:70b-32k"
    names = [m["name"] for m in tags]
    for pref in ("llama3.3:70b-32k", "llama3.3:70b"):
        if pref in names:
            return pref
    big = sorted((m for m in tags if "embed" not in m["name"]), key=lambda m: m.get("size", 0), reverse=True)
    return big[0]["name"] if big else "llama3.3:70b"


def live_state():
    last = {}
    for line in open(AUDIT, encoding="utf-8"):
        try:
            r = json.loads(line)
        except ValueError:
            continue
        if r.get("event") == "posted" and r.get("platform") in PLATS and str(r.get("ts_et", "")).startswith(now_et().strftime("%Y-%m-%d")):
            last[r["platform"]] = {"memo": r.get("memo"), "ts_et": r.get("ts_et"), "url": r.get("url")}
    state = {"now_et": fmt(now_et()), "platforms": {}}
    for p in PLATS:
        nxt, refused = None, []
        for m in range(FIRST, LAST + 1):
            v = preflight.check(m, [p])[p]
            if v.startswith("OK"):
                nxt = m
                break
        lp = last.get(p) or {}
        allowed = None
        t = parse_et(lp.get("ts_et") or "")
        if t:
            allowed = t + datetime.timedelta(minutes=SPACING_MIN[p] + 1)
        state["platforms"][p] = {
            "last_posted_today": lp or None,
            "next_memo_preflight_ok": nxt,
            "next_allowed_et": allowed.strftime("%-I:%M %p") if allowed else "now",
            "blocked": BLOCKED.get(p),
        }
    bq = os.path.expanduser("~/tmp/vm-posts/vmb-run-20261205/bsky_quota.py")
    py = os.path.expanduser("~/tmp/vm-posts/vm119-blur-rebuild-20261204/venv/bin/python")
    if os.path.exists(bq) and os.path.exists(py):
        try:
            import subprocess
            out = subprocess.run([py, bq], capture_output=True, text=True, timeout=60).stdout.strip().splitlines()
            q = json.loads(out[-1]) if out else {}
            if not q.get("canUpload", True):
                state["platforms"]["bluesky"]["blocked"] = "daily video quota used up (%s); the Terminal lane re-checks every 30 min" % q.get("error")
        except Exception as e:
            state["platforms"]["bluesky"]["quota_check"] = "unavailable: %s" % e
    recent = []
    if os.path.exists(LEDGER):
        recent = [json.loads(l) for l in open(LEDGER, encoding="utf-8").read().splitlines()[-12:] if l.strip()]
    state["recent_steer_ledger"] = recent
    return state


SYSTEM = ("You are the planner for Edgar's voice-memo posting run. You decide the next steps; Claude Code carries them out "
          "with browser and file tools you do not have, and reports back. Follow the handoff document exactly: SOP rules, holds, "
          "spacing, YouTube Public, never type passwords, write-forward only. Plan only steps the live state allows: one step per "
          "platform, the platform's next_memo_preflight_ok, not before next_allowed_et, nothing for a blocked platform except "
          "action 'wait' with the reason. Order the steps by not_before. Reply with JSON only, in the shape the handoff gives.")


def ask(model, state):
    doc = open(HANDOFF, encoding="utf-8").read()
    user = "HANDOFF DOCUMENT:\n" + doc + "\n\nLIVE STATE (JSON):\n" + json.dumps(state, indent=1) + "\n\nReturn the next steps now."
    body = {"model": model, "stream": False, "format": "json", "keep_alive": "2h",
            "options": {"num_ctx": 32768, "temperature": 0.2},
            "messages": [{"role": "system", "content": SYSTEM}, {"role": "user", "content": user}]}
    req = urllib.request.Request(HOST + "/api/chat", data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    t0 = time.time()
    r = json.load(urllib.request.urlopen(req, timeout=int(os.environ.get("OLLAMA_TIMEOUT", "900"))))
    return r.get("message", {}).get("content", ""), round(time.time() - t0, 1)


def validate(plan, state):
    keep, dropped = [], []
    for s in plan.get("steps") or []:
        p, m, a = s.get("platform"), s.get("memo"), s.get("action")
        if p not in PLATS:
            dropped.append({"step": s, "why": "unknown platform"}); continue
        ps = state["platforms"][p]
        if a == "post":
            if ps["blocked"]:
                dropped.append({"step": s, "why": "platform blocked: " + ps["blocked"]}); continue
            try:
                v = preflight.check(int(m), [p])[p]
            except (TypeError, ValueError):
                dropped.append({"step": s, "why": "no memo number"}); continue
            if not v.startswith("OK"):
                dropped.append({"step": s, "why": "pre-flight: " + v}); continue
            if int(m) != ps["next_memo_preflight_ok"]:
                s["warning"] = "out of catalog order (next is %s)" % ps["next_memo_preflight_ok"]
            if ps["next_allowed_et"] != "now":
                s["not_before"] = ps["next_allowed_et"]  # spacing is enforced here, not left to the model
        keep.append(s)
    return keep, dropped


def turn():
    model = pick_model()
    state = live_state()
    print(C["b"] + "\n=== Ollama steer turn %s · model %s ===" % (state["now_et"], model) + C["0"])
    for p, v in state["platforms"].items():
        lp = v["last_posted_today"] or {}
        print("  %-28s last %-4s next %-4s allowed %-9s %s" % (p, lp.get("memo", "-"), v["next_memo_preflight_ok"], v["next_allowed_et"],
                                                               (C["y"] + "BLOCKED: " + v["blocked"] + C["0"]) if v["blocked"] else ""))
    print(C["c"] + "  asking %s (this can take a minute on a 70B model) ..." % model + C["0"])
    try:
        raw, secs = ask(model, state)
        plan = json.loads(raw)
    except Exception as e:
        row = {"ts_et": fmt(now_et()), "event": "ollama_error", "model": model, "error": str(e)[:300]}
        append(LEDGER, json.dumps(row) + "\n")
        print(C["r"] + "  Ollama error: %s" % e + C["0"])
        return
    keep, dropped = validate(plan, state)
    row = {"ts_et": fmt(now_et()), "event": "ollama_plan", "model": model, "latency_s": secs, "steps": keep, "dropped": dropped,
           "risks": plan.get("risks"), "note": plan.get("note"), "executor": "Claude Code (Opus 5.5) via Claude in Chrome / YouTube Studio / Bash"}
    append(LEDGER, json.dumps(row) + "\n")
    lines = ["", "## Ollama steer %s — %s (%ss)" % (row["ts_et"], model, secs)]
    print(C["g"] + "  plan (%ss):" % secs + C["0"])
    for s in keep:
        l = "  - %s memo %s: %s not before %s — %s%s" % (s.get("platform"), s.get("memo"), s.get("action"), s.get("not_before", "now"),
                                                    s.get("why", ""), (" [" + s["warning"] + "]") if s.get("warning") else "")
        print(l); lines.append(l)
    for d in dropped:
        l = "  - dropped %s memo %s: %s" % (d["step"].get("platform"), d["step"].get("memo"), d["why"])
        print(C["y"] + l + C["0"]); lines.append(l)
    for r in plan.get("risks") or []:
        print("  risk: %s" % r); lines.append("  - risk: %s" % r)
    if plan.get("note"):
        print("  note: %s" % plan["note"]); lines.append("  - note: %s" % plan["note"])
    append(EXECLOG, "\n".join(lines) + "\n")


def done(args):
    p, m, status = args[0], int(args[1]), args[2]
    url = args[3] if len(args) > 3 and args[3].startswith("http") else ""
    note = " ".join(args[4:] if url else args[3:])
    row = {"ts_et": fmt(now_et()), "event": "executed", "platform": p, "memo": m, "status": status, "url": url, "note": note,
           "executor": "Claude Code (Opus 5.5)"}
    append(LEDGER, json.dumps(row) + "\n")
    print(json.dumps(row))


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["state"]:
        print(json.dumps(live_state(), indent=1))
    elif a[:1] == ["done"]:
        done(a[1:])
    elif a[:1] == ["--loop"]:
        mins = float(a[1]) if len(a) > 1 else 8
        while True:
            turn()
            print(C["c"] + "  next turn in %g min (Ctrl-C to stop; posting continues by Claude between turns)" % mins + C["0"])
            time.sleep(mins * 60)
    else:
        turn()
