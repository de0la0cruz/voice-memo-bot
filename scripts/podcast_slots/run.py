#!/usr/bin/env python3
"""Podcast slot runner inside the voice-memo-bot app (GbotV1, write-forward).

    run.py gate <memo> <slot>          read-only gate decision (protocol_gate.gate)
    run.py post <slot> <memo> [...]    for each memo: gate must PASS, then take the Studio Chrome lock
                                       (~/tmp/vm-posts/studio-chrome.lock, fcntl.flock, one upload per hold),
                                       then run the slot's post script; staging stays on the Studio in
                                       ~/tmp/vm-posts/gbotv1-podcast-20261210 (no media in git)
Slots: spotify | youtube_short.  Apple and the YouTube podcast feed are not built (waiting on Edgar).
Every decision is appended to data/podcast-slot-runs.jsonl. A BLOCK stops the run, and the gate is never bypassed.
"""
import fcntl, json, os, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE)); import protocol_gate
LOCK = os.path.expanduser("~/tmp/vm-posts/studio-chrome.lock"); RUNLOG = os.path.join(ROOT, "data", "podcast-slot-runs.jsonl")
GATE_PLATFORM = {"spotify": "spotify_podcast_video", "youtube_short": "youtube_short"}
SCRIPT = {"spotify": "spotify_post.sh", "youtube_short": "short_post.sh"}
def log(rec):
    rec["ts_et"] = time.strftime("%Y-%m-%d %I:%M:%S %p ET")
    with open(RUNLOG, "a") as f: f.write(json.dumps(rec, ensure_ascii=False) + "\n")
def gate(memo, slot, live=False):
    g = protocol_gate.gate(memo, platform=GATE_PLATFORM[slot], caller="podcast_slots", dry_run=not live)
    log({"event": "gate", "memo": memo, "slot": slot, "decision": g.get("decision"), "reasons": g.get("reasons")}); return g
def main(a):
    if a[:1] == ["gate"]:
        g = gate(int(a[1]), a[2]); print(g["decision"]); [print(" -", r) for r in g.get("reasons", [])]; return 0 if g["decision"] == "PASS" else 1
    if a[:1] == ["post"]:
        slot = a[1]
        for memo in map(int, a[2:]):
            g = gate(memo, slot)
            if g.get("decision") != "PASS":
                print("BLOCK memo", memo, *g.get("reasons", []), sep="\n - "); return 1
            with open(LOCK, "a") as lk:
                fcntl.flock(lk, fcntl.LOCK_EX)
                # Another publisher can complete while this process waits for Chrome.
                g = gate(memo, slot, live=True)
                if g.get("decision") != "PASS":
                    print("DEFER memo", memo, *g.get("reasons", []), sep="\n - "); continue
                rc = subprocess.call(["bash", os.path.join(HERE, SCRIPT[slot]), str(memo)])
            log({"event": "post_attempt", "memo": memo, "slot": slot, "rc": rc})
            if rc: return rc
        return 0
    print(__doc__); return 2
if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
