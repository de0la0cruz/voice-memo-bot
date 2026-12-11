#!/usr/bin/env python3
"""Stage (never post) the catalog-order posting queue per platform, excluding holds.
Usage: stage_queue.py OUT.json [maxmemo]. Read-only over ledgers; writes only OUT (must not exist)."""
import json, sys, os, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gaps import load
HOLDS = {1,6,7,9,13,14,16,20,24,27,91,99,119,141,155,166,189,231,241,243,257,258}  # Edgar 2026-12-11 9:55 AM ET
PRIVACY = {247,248,255}  # app privacy screen
PLATFORMS = ['x','facebook','instagram_pure_atheologist','instagram_edgar.dela.cruz','threads','bluesky','truth_social','youtube','spotify']
BLOCKED = {'bluesky':'STOP file (Dec 5) kept','instagram_edgar.dela.cruz':'Mini Chrome signed in as @pure_atheologist','*':'Stop gbot 7:48 AM ET not lifted'}
out, hi = sys.argv[1], int(sys.argv[2]) if len(sys.argv)>2 else 260
P = load(); q = {}
for p in PLATFORMS:
    s = P.get(p, set())
    q[p] = {'posted': len(s), 'blocked': BLOCKED.get(p), 'queue': [m for m in range(1,hi+1) if m not in s and m not in HOLDS and m not in PRIVACY]}
doc = {'staged_at': datetime.datetime.now().astimezone().isoformat(timespec='seconds'), 'status': 'STAGED_NOT_POSTING',
       'global_block': BLOCKED['*'], 'holds': sorted(HOLDS), 'privacy_holds': sorted(PRIVACY), 'max_memo': hi, 'platforms': q}
with open(out, 'x', encoding='utf-8') as f: json.dump(doc, f, indent=1)
for p,v in q.items(): print(f"{p}: posted={v['posted']} queued={len(v['queue'])} first={v['queue'][:12]} blocked={v['blocked']}")
