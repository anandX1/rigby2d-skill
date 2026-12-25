"""python -X utf8 sound_duck.py <studio/game> <run> : how the game turns its own music up and down (gain changes on the path of every looping sound), beside the bets"""
import sys, collections
from sound_timeline import load, raw
from sound_sprites import spritemap
G, run = sys.argv[1:3]; M, H = load(G, run); SP = spritemap(raw(G)); t0 = M['marks'][0][0]; R = sorted((r['t'], r.get('mult')) for r in M['rounds'])
for z, E, bn, con in H:
    gv = collections.defaultdict(list)
    for e in E:
        if e['k'] == 'g': gv[e['n']].append((e['t'], e['v']))
    for e in E:
        if e['k'] != 'start' or not e['loop']: continue
        n = (next((k for k, (a, d) in SP.items() if a - .02 <= e['o'] < a + d), None) if SP and e['dur'] > 60 else None) or bn.get(e['b'], '?'); d = e['d'] if e['d'] and e['d'] < 1000 else e['dur']
        if min(d, SP.get(n, (0, d))[1]) < 15: continue
        k = con.get(e['n']); out = []; s = 0
        while k and s < 6:
            v = [q for q in gv.get(k, []) if q[0] > e['t'] - 100]
            if len({round(x or 0, 2) for _, x in v}) > 1: out.append((s, len(v), [(round((t - t0) / 1000, 1), round(x, 2)) for t, x in v if x is not None][:14]))
            k = con.get(k); s += 1
        print(round((e['t'] - t0) / 1000, 1), n[:34], 'loop', round(d, 1), 's |', out if out else 'never changed')
print('bets', [(round((t - t0) / 1000, 1), m) for t, m in R])
