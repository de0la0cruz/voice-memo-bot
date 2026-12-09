#!/usr/bin/env python3
"""Write-forward pre-flight guard: refuses any memo/platform already posted or held."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLATFORMS = ['x','facebook','instagram_pure_atheologist','instagram_edgar.dela.cruz','threads','bluesky','truthsocial','youtube']
HOLDS = {91, 99, 119, 16}
GAPS = {141, 155}  # never packed; need Edgar's decision before any out-of-order post

def load():
    return json.load(open(os.path.join(ROOT, 'data', 'posted-memos.json'), encoding='utf-8'))

def audit_refusals():
    """Read data/vm-posting-audit.jsonl (append-only, newer than posted-memos.json) -> {(memo, platform): reason}.
    Counts: posted, verified_live, ledger_correction and skipped_duplicate_* rows. Later rows win."""
    out = {}
    def plats(v):
        if v in (None, '', 'all'): return PLATFORMS
        if isinstance(v, str): v = [s.strip().split(' ')[0] for s in v.split(',')]
        return [p for p in v if p in PLATFORMS]
    try: lines = open(os.path.join(ROOT, 'data', 'vm-posting-audit.jsonl'), encoding='utf-8')
    except FileNotFoundError: return out
    for line in lines:
        try: r = json.loads(line)
        except ValueError: continue
        e = r.get('event') or ''
        if e == 'posted' and r.get('memo') is not None and r.get('platform') in PLATFORMS:
            out[(int(r['memo']), r['platform'])] = 'already posted (audit %s) %s' % (r.get('ts_et', ''), r.get('url') or '(no url)')
        elif e == 'ledger_correction' and r.get('memo') is not None and r.get('platform') in PLATFORMS:
            out[(int(r['memo']), r['platform'])] = 'ledger correction %s: %s %s' % (r.get('id', ''), r.get('status', ''), r.get('url') or '(no url)')
        elif e == 'verified_live' and r.get('platform') in PLATFORMS and isinstance(r.get('memos'), list):
            for m in r['memos']: out.setdefault((int(m), r['platform']), 'verified live (audit %s)' % r.get('ts_et', ''))
        elif e.startswith('skipped_duplicate') and r.get('memo') is not None:
            for p in plats(r.get('platforms')): out[(int(r['memo']), p)] = 'skipped as %s (audit %s)' % (e, r.get('ts_et', ''))
        elif e == 'hold' and r.get('memo') is not None:
            # write-forward hold (e.g. visual breaks SOP section 4, video over a platform's limit); lifted by a later release_hold row
            for p in plats(r.get('platforms')):
                if (int(r['memo']), p) not in out: out[(int(r['memo']), p)] = 'HOLD %s (audit %s)' % (r.get('reason', ''), r.get('ts_et', ''))
        elif e == 'release_hold' and r.get('memo') is not None:
            for p in plats(r.get('platforms')):
                if out.get((int(r['memo']), p), '').startswith('HOLD'): out.pop((int(r['memo']), p))
    return out

def check(memo, platforms=None):
    d = load(); idx = {m['memo']: m for m in d['memos']}
    audit = audit_refusals()
    platforms = platforms or PLATFORMS
    out = {}
    for p in platforms:
        if p not in PLATFORMS: out[p] = 'REFUSE: unknown platform'; continue
        if memo in HOLDS: out[p] = 'REFUSE: owner hold/skip'; continue
        if memo in GAPS: out[p] = 'REFUSE: unposted gap pending Edgar decision'; continue
        m = idx.get(memo)
        if (memo, p) in audit:
            out[p] = 'REFUSE: ' + audit[(memo, p)]
        elif m and p in m['posted']:
            out[p] = 'REFUSE: already posted ' + (m['posted'][p].get('url') or '(no url)')
        else:
            out[p] = 'OK: not in ledger'
    return out

# --- PROTOCOL_GATE hook (Edgar's Posting Protocol Ruling, 2026-12-09) ---
# Wraps check() so every OK is re-checked by scripts/protocol_gate.py (selection + platform matrix).
# Fail closed: if the gate cannot load, every platform is REFUSED. Original kept as _check_unguarded.
_check_unguarded = check
def check(memo, platforms=None):
    out = _check_unguarded(memo, platforms)
    try:
        import protocol_gate as _pg
        return _pg.apply_to_preflight(memo, out, caller="preflight.check")
    except Exception as _e:
        return {p: (v if not v.startswith("OK") else "REFUSE: PROTOCOL_GATE unavailable (fail closed): %s" % str(_e)[:200]) for p, v in out.items()}
# --- end PROTOCOL_GATE hook ---

if __name__ == '__main__':
    if len(sys.argv) < 2: print('usage: preflight.py <memo#> [platform...]'); sys.exit(2)
    r = check(int(sys.argv[1]), sys.argv[2:] or None)
    for k, v in r.items(): print(f'{k:28s} {v}')
    sys.exit(0 if all(v.startswith('OK') for v in r.values()) else 1)
