#!/usr/bin/env python3
"""Voice Memo Bot CLI. Never posts by itself; hands checked plans to the AGNG Posting engine."""
import hashlib, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import preflight
ROOT = preflight.ROOT
ENGINE = os.path.expanduser(os.environ.get('AGNG_ENGINE', '~/Desktop/AGNG-Posting'))

def j(name): return json.load(open(os.path.join(ROOT, 'data', name), encoding='utf-8'))

def status():
    print(json.dumps(j('posted-memos.json')['summary'], indent=1, ensure_ascii=False))

def nxt(n=1):
    q = j('next-queue.json')['queue'][:n]
    for m in q: print(m['memo'], m['title'], m['date_et'], m['duration_s'])
    return q

def plan(cmd):
    c = cmd.lower().replace('agng app:', '').strip()
    if m := re.fullmatch(r'post next(?: (\d+))?', c): memos = [x['memo'] for x in j('next-queue.json')['queue'][: int(m.group(1) or 1)]]
    elif re.fullmatch(r'post the 200 memos(?: \(complete posting progress\))?(?: on all available platforms per sop)?', c): memos = [x['memo'] for x in j('next-queue.json')['queue'][:200]]
    elif m := re.fullmatch(r'post (\d+)', c): memos = [int(m.group(1))]
    else: print('unknown command:', cmd); return 2
    ok = []
    for memo in memos:
        r = preflight.check(memo); okp = [p for p, v in r.items() if v.startswith('OK')]
        print(f'vm{memo:03d}:', ', '.join(okp) or 'nothing to post (all refused)')
        if okp: ok.append(memo)
    print(f'\nPlan: {len(ok)} memos. Engine: {ENGINE}')
    print(f'Dry run on the engine first: cd {ENGINE} && /usr/bin/python3 app.py --dryrun <platform> ' + ' '.join(f'vm{m:03d}' for m in ok[:10]) + (' …' if len(ok) > 10 else ''))
    print('LIVE posting happens only through the engine\'s own state/control/LIVE gate.')
    return 0

def voice():
    print(json.dumps(j('voice-config.json'), indent=2, ensure_ascii=False)); return 0

def verify():
    bad = 0
    for line in open(os.path.join(ROOT, 'SHA256SUMS')):
        h, f = line.rstrip('\n').split('  ', 1)
        got = hashlib.sha256(open(os.path.join(ROOT, f), 'rb').read()).hexdigest()
        if got != h: print('MISMATCH', f); bad += 1
    print('SHA256SUMS', 'OK' if not bad else f'{bad} mismatches'); return 1 if bad else 0

if __name__ == '__main__':
    a = sys.argv[1:] or ['status']
    if a[0] == 'status': status()
    elif a[0] == 'next': nxt(int(a[1]) if len(a) > 1 else 1)
    elif a[0] == 'preflight': sys.argv = ['preflight.py'] + a[1:]; r = preflight.check(int(a[1]), a[2:] or None); [print(f'{k:28s} {v}') for k, v in r.items()]; sys.exit(0 if all(v.startswith('OK') for v in r.values()) else 1)
    elif a[0] == 'plan': sys.exit(plan(' '.join(a[1:])))
    elif a[0] == 'voice': sys.exit(voice())
    elif a[0] == 'verify': sys.exit(verify())
    else: print(__doc__)
