#!/usr/bin/env python3
"""vmb gbot gaps (preflight-based, read-only): which memos preflight would allow per platform. Usage: gaps_pf.py LO HI [--json out]"""
import sys, os, json, io, contextlib
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import preflight
EXTRA_HOLDS = {1,16,91,99,119,141,155,166,189,231,257,258,6,7,9,13,14,20,24}
lo, hi = int(sys.argv[1]), int(sys.argv[2])
ok = {p: [] for p in preflight.PLATFORMS}; why = {}
for m in range(lo, hi+1):
    if m in EXTRA_HOLDS: continue
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        r = preflight.check(m)
    for p, v in r.items():
        if v.startswith('OK'): ok[p].append(m)
        else: why.setdefault(p, {}).setdefault(v.split(':')[1][:40] if ':' in v else v, 0); why[p][v.split(':')[1][:40] if ':' in v else v] += 1
for p in preflight.PLATFORMS:
    print(f"{p}: OK-to-post {len(ok[p])}: {ok[p][:50]}")
if '--json' in sys.argv: json.dump({'ok': ok, 'refusal_kinds': why}, open(sys.argv[sys.argv.index('--json')+1], 'w'), indent=1)
