#!/usr/bin/env python3
"""Stage (never post) the catalog-order queue per social platform. v2 supersedes stage_queue.py, whose
v1 output undercounted (it ignored provenance rows with URLs) and missed the Lionel-still holds.
Usage: stage_queue_v2.py OUT.json [maxmemo]. Read-only over ledgers; writes only OUT (must not exist)."""
import json, sys, os, datetime, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gaps import norm
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
POSTED = {'posted','posted_verified','live','verified_live','repost_verified','posted_live'}
URL_EV = {'provenance','provenance_correction','ledger_correction','caption_added_as_comment','visibility_change'}
HOLDS = {1,6,7,9,13,14,16,20,24,27,91,99,119,141,155,166,189,231,241,243,257,258}   # Edgar 2026-12-11 9:55 AM ET
LIONEL_STILL = {176,180,187,202,217,219,220,222,223,225,240,242,244}                  # held: Lionel-tagged still
PRIVACY = {247,248,255}
PLATFORMS = ['x','facebook','instagram_pure_atheologist','instagram_edgar.dela.cruz','threads','bluesky','truth_social','youtube']
BLOCKED = {'bluesky':'STOP file (Dec 5) kept','instagram_edgar.dela.cruz':'Mini Chrome signed in as @pure_atheologist'}
P = collections.defaultdict(set)
for l in open(os.path.join(ROOT,'data','vm-posting-audit.jsonl'),encoding='utf-8'):
    try: d = json.loads(l)
    except Exception: continue
    ev = d.get('event')
    if ev in POSTED or (ev in URL_EV and d.get('url')):
        ms = d.get('memos') if isinstance(d.get('memos'), list) else ([d['memo']] if d.get('memo') is not None else [])
        for m in ms:
            try: P[norm(d.get('platform'))].add(int(m))
            except Exception: pass
out, hi = sys.argv[1], int(sys.argv[2]) if len(sys.argv)>2 else 260
excl = HOLDS|LIONEL_STILL|PRIVACY; q = {}
for p in PLATFORMS:
    s = P.get(p, set())
    q[p] = {'on_platform': len(s), 'blocked': BLOCKED.get(p), 'queue': [m for m in range(1,hi+1) if m not in s and m not in excl]}
doc = {'staged_at': datetime.datetime.now().astimezone().isoformat(timespec='seconds'), 'status':'STAGED_NOT_POSTING',
 'supersedes':'data/staged-queue-gbot-20261211.json (v1, undercounted)', 'global_block':'Stop gbot 7:48 AM ET not lifted',
 'spotify':'not in this ledger; see data/podcast-upload-status.json', 'holds':sorted(HOLDS), 'lionel_still_holds':sorted(LIONEL_STILL),
 'privacy_holds':sorted(PRIVACY), 'max_memo':hi, 'platforms':q}
with open(out,'x',encoding='utf-8') as f: json.dump(doc,f,indent=1)
for p,v in q.items(): print(f"{p}: on={v['on_platform']} queued={len(v['queue'])} first={v['queue'][:14]} blocked={v['blocked']}")
