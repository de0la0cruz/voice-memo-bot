#!/usr/bin/env python3
"""Additive hook installer for the protocol gate (2026-12-09). Backs up each file as <file>.bak-20261209
(never overwrites an existing backup), only appends/inserts, and is idempotent (MARK guards)."""
import os, shutil, sys
H = os.path.expanduser("~/Desktop")
MARK = "PROTOCOL_GATE hook (Edgar's Posting Protocol Ruling, 2026-12-09)"
changed = []

def backup(p):
    b = p + ".bak-20261209"
    if not os.path.exists(b):
        shutil.copy2(p, b)

def append(p, block):
    s = open(p, encoding="utf-8").read()
    if MARK in s:
        print("already hooked:", p); return
    backup(p)
    if "\nif __name__ == '__main__':" in s or '\nif __name__ == "__main__":' in s:
        key = "\nif __name__ == '__main__':" if "\nif __name__ == '__main__':" in s else '\nif __name__ == "__main__":'
        i = s.rindex(key)
        s = s[:i] + "\n" + block + s[i:]
    else:
        s = s.rstrip("\n") + "\n\n" + block
    open(p, "w", encoding="utf-8").write(s); changed.append(p)

def insert_after(p, anchor, line):
    s = open(p, encoding="utf-8").read()
    if MARK in s or "protocolbadge" in s and p.endswith((".html", ".js")):
        print("already hooked:", p); return
    if anchor not in s:
        print("ANCHOR NOT FOUND, skipped:", p); return
    backup(p)
    s = s.replace(anchor, anchor + line, 1)
    open(p, "w", encoding="utf-8").write(s); changed.append(p)

PRE = '''# --- %s ---
# Wraps check() so every OK is re-checked by scripts/protocol_gate.py (selection + platform matrix).
# Fail closed: if the gate cannot load, every platform is REFUSED. Original kept as _check_unguarded.
_check_unguarded = check
def check(memo, platforms=None):
    out = _check_unguarded(memo, platforms)
    try:
        import protocol_gate as _pg
        return _pg.apply_to_preflight(memo, out, caller="preflight.check")
    except Exception as _e:
        return {p: (v if not v.startswith("OK") else "REFUSE: PROTOCOL_GATE unavailable (fail closed): %%s" %% str(_e)[:200]) for p, v in out.items()}
# --- end PROTOCOL_GATE hook ---
''' % MARK

DISP = '''# --- %s ---
# Every voice-memo job is re-checked by ~/Desktop/voice-memo-bot/scripts/protocol_gate.py:
#  * prepare(): a BLOCK adds a "WAIT: PROTOCOL_GATE ..." blocker, so tick() skips the platform (no auto-STOP file)
#    and dry_run() shows it; * run_live(): a final re-check right before any real post (defense in depth).
# Fail closed: if the gate cannot load, voice-memo jobs are blocked. Originals kept as _*_unguarded.
_PG_ERR = None
try:
    sys.path.insert(0, os.path.expanduser("~/Desktop/voice-memo-bot/scripts"))
    import protocol_gate as _PG
except Exception as _e:
    _PG = None; _PG_ERR = str(_e)[:200]

def _pg_decide(item, pid, caller, dry):
    if not str(item).startswith("vm"):
        return None
    if _PG is None:
        return "PROTOCOL_GATE unavailable (fail closed): %%s" %% _PG_ERR
    try:
        d = _PG.gate(int(str(item)[2:]), platform=pid, caller=caller, dry_run=dry)
    except Exception as _e:
        return "PROTOCOL_GATE error (fail closed): %%s" %% str(_e)[:200]
    return None if d["decision"] == "PASS" else "PROTOCOL_GATE BLOCK: " + "; ".join(d["reasons"])[:400]

_prepare_unguarded = prepare
def prepare(item, pid, dry=True):
    job = _prepare_unguarded(item, pid, dry)
    why = _pg_decide(item, pid, "agng_dispatch.prepare", dry)
    if why:
        job["blockers"].append("WAIT: " + why)
    return job

_run_live_unguarded = run_live
def run_live(job):
    why = _pg_decide(job.get("item", ""), job.get("platform"), "agng_dispatch.run_live", False)
    if why:
        CHROME_BUSY["job"] = None
        status("Protocol gate blocked %%s -> %%s before posting" %% (job.get("item"), job.get("platform")), protocol_gate=why)
        return {"item": job.get("item"), "platform": job.get("platform"), "status": "PROTOCOL_BLOCKED", "note": why}
    return _run_live_unguarded(job)
# --- end PROTOCOL_GATE hook ---
''' % MARK

append(os.path.join(H, "voice-memo-bot/scripts/preflight.py"), PRE)
append(os.path.join(H, "AGNG-Posting/agng_dispatch.py"), DISP)
# dashboard: expose PROTOCOL_STATUS.json in /api state and show a one-line badge in the header
insert_after(os.path.join(H, "AGNG-Posting/app.py"),
             '    st["this_host"] = C.HOST; st["is_master"] = C.IS_MASTER\n',
             '    st["protocol"] = C.read_json(Path.home() / "Desktop/voice-memo-bot/data/PROTOCOL_STATUS.json", {})  # %s\n' % MARK)
insert_after(os.path.join(H, "AGNG-Posting/static/index.html"),
             '<span id="hostbadge" class="badge"></span>',
             ' <span id="protocolbadge" class="badge" title="%s"></span>' % MARK)
insert_after(os.path.join(H, "AGNG-Posting/static/app.js"),
             '$("#hostbadge").textContent=(S.hosts[S.this_host]||{}).label+(S.is_master?" · master":" · mirror");',
             '{const P=S.protocol||{},b=$("#protocolbadge");if(b){b.textContent=P.indicator||"PROTOCOL GATE: no status file";b.style.background=P.active?"#1b5e20":"#b71c1c";b.style.color="#fff"}}')
print("changed:", *changed, sep="\n  ")
