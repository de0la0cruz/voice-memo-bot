#!/usr/bin/env python3
"""Write-forward pre-flight guard: refuses any memo/platform already posted or held."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLATFORMS = ['x','facebook','instagram_pure_atheologist','instagram_edgar.dela.cruz','threads','bluesky','truthsocial','youtube']
HOLDS = {91, 99, 119, 16}
GAPS = {141, 155}  # never packed; need Edgar's decision before any out-of-order post

def load():
    return json.load(open(os.path.join(ROOT, 'data', 'posted-memos.json'), encoding='utf-8'))

def check(memo, platforms=None):
    d = load(); idx = {m['memo']: m for m in d['memos']}
    platforms = platforms or PLATFORMS
    out = {}
    for p in platforms:
        if p not in PLATFORMS: out[p] = 'REFUSE: unknown platform'; continue
        if memo in HOLDS: out[p] = 'REFUSE: owner hold/skip'; continue
        if memo in GAPS: out[p] = 'REFUSE: unposted gap pending Edgar decision'; continue
        m = idx.get(memo)
        if m and p in m['posted']:
            out[p] = 'REFUSE: already posted ' + (m['posted'][p].get('url') or '(no url)')
        else:
            out[p] = 'OK: not in ledger'
    return out

if __name__ == '__main__':
    if len(sys.argv) < 2: print('usage: preflight.py <memo#> [platform...]'); sys.exit(2)
    r = check(int(sys.argv[1]), sys.argv[2:] or None)
    for k, v in r.items(): print(f'{k:28s} {v}')
    sys.exit(0 if all(v.startswith('OK') for v in r.values()) else 1)
