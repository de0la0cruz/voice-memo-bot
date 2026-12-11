#!/usr/bin/env python3
"""vmb gbot gaps: per-platform posted set + missing memos (read-only). Usage: gaps.py [maxmemo]"""
import json, sys, collections, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HOLDS = {1,16,91,99,119,141,155,166,189,231,257,258,6,7,9,13,14,20,24}
POSTED_EV = {'posted','posted_verified','live','verified_live','repost_verified','posted_live'}
def norm(p):
    p=(p or '').lower()
    alias={'fb':'facebook','facebook_page':'facebook','x_twitter':'x','twitter':'x','yt':'youtube','truth':'truth_social','truthsocial':'truth_social',
           'instagram':'instagram_pure_atheologist','ig':'instagram_pure_atheologist','instagram_edgar':'instagram_edgar.dela.cruz','bsky':'bluesky'}
    return alias.get(p,p)
def load():
    P=collections.defaultdict(set)
    for l in open(os.path.join(ROOT,'data','vm-posting-audit.jsonl'),encoding='utf-8'):
        try: d=json.loads(l)
        except Exception: continue
        if d.get('event') not in POSTED_EV: continue
        ms = d.get('memos') or ([d['memo']] if d.get('memo') is not None else [])
        for m in ms:
            try: P[norm(d.get('platform'))].add(int(m))
            except Exception: pass
    return P
if __name__=='__main__':
    hi=int(sys.argv[1]) if len(sys.argv)>1 else 260
    P=load()
    for p,s in sorted(P.items()):
        miss=[m for m in range(1,hi+1) if m not in s and m not in HOLDS]
        print(f"{p}: posted={len(s)} max={max(s)} missing(<= {hi}, excl holds)={len(miss)} {miss[:60]}")
