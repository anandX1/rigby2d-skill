"""python -X utf8 sound_rounds.py <studio/game> <run> : what each captured round sounds like, from the page's own mix and its sound calls"""
import sys, json, os, numpy as np
from sound_timeline import load, mixdb, raw
from sound_sprites import spritemap
def rounds(G, run):
    M, H = load(G, run); SP = spritemap(raw(G)); P = [m[0] for m in M['marks'] if m[1] in ('spin', 'key Space') or m[1].startswith('click')]; R = sorted((r['t'], r.get('mult'), r.get('mode')) for r in M['rounds']); out = []
    for z, E, bn, con in H:
        mx = mixdb(G, z); S = []
        if not mx: continue
        for e in E:
            if e['k'] != 'start': continue
            n = (next((k for k, (a, d) in SP.items() if a - .02 <= e['o'] < a + d), None) if SP and e['dur'] > 60 else None) or bn.get(e['b'], '?'); d = e['d'] if e['d'] and e['d'] < 1000 else e['dur']; S.append((e['t'], min(d, SP.get(n, (0, d))[1]) / (e['r'] or 1), n, e['loop']))
        ts, a, b, L = max(mx, key=lambda q: q[3])
        for i, (t, m, q) in enumerate(R):
            p = max([x for x in P if x < t] or [t - 1000]); nx = [x for x, *_ in R if x > t]; stop = min([x for x in P if nx and x < nx[0] and x > t][-1:] or [t + 9000]); stop = min(stop, t + 60000)
            i0, i1 = int((p - ts) / 50), int((stop - ts) / 50)
            if i0 < 0 or i1 > len(a) or i1 - i0 < 20: continue
            w = a[i0:i1]; one = [s for s in S if p - 50 <= s[0] < stop and not s[3] and s[1] < 12]; ov = max([sum(1 for u in one if u[0] <= s[0] < u[0] + u[1] * 1000) for s in one] or [0]); fst = min([s[0] for s in one] or [p])
            out.append(dict(mult=m, mode=q, secs=round((stop - p) / 1000, 1), calls=len(one), different=len({s[2] for s in one}), together=ov, bed=round(float(np.percentile(w, 15)), 1), middle=round(float(np.median(w)), 1), loudest=round(float(w.max()), 1), first_ms=round(fst - p), names=[s[2] for s in one]))
    return out
if __name__ == '__main__':
    for r in rounds(*sys.argv[1:3]):
        n = r.pop('names'); f = []
        for x in n:
            if f and f[-1][0] == x: f[-1][1] += 1
            else: f.append([x, 1])
        print(r, '|', ' '.join(a + (f'×{k}' if k > 1 else '') for a, k in f)[:600])
