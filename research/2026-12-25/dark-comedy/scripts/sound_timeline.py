"""python -X utf8 sound_timeline.py <studio/game> <run> : every sound call of a captured run with its file, moment and the loudness of the page's own mix"""
import sys, os, json, numpy as np
from sound_lib import *
from sound_sprites import spritemap
def raw(G): return os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'studio', 'library', 'research', 'raw', 'games', G.replace('/', '__'), 'audio')
def load(G, run):
    D = raw(G) + '/_log/'; M = json.load(open(D + run + '.json')); f = {r['h']: r['file'] for r in M['net'] if r.get('kind') == 'audio'}; byl = {}
    for r in M['net']:
        if r.get('kind') == 'audio': byl.setdefault(r['size'], r['file'])
    out = []
    for z in M.get('hook', []):
        E = z['ev']; bn = {e['b']: f.get(e['h']) or byl.get(e['len']) or '?' for e in E if e['k'] == 'dec'}; con = {}; g = {}
        for e in E: 
            if e['k'] == 'con': con[e['a']] = e['b']
        out.append((z, E, bn, con))
    return M, out
def longpower(q):          # a recording can last half an hour: read and weigh it 40 s at a time (1 s of overlap lets the filter settle)
    import subprocess
    p = subprocess.Popen([FF, '-v', 'error', '-i', q, '-vn', '-ac', '2', '-ar', str(SR), '-f', 'f32le', 'pipe:1'], stdout=subprocess.PIPE, bufsize=1 << 20); h = int(.05 * SR); e = []; prev = np.zeros((SR, 2)); n = 0
    while True:
        d = p.stdout.read(40 * SR * 8)
        if len(d) < h * 8: break
        x = np.frombuffer(d[:len(d) // (h * 8) * h * 8], np.float32).reshape(-1, 2).astype(np.float64); n += len(x)
        y = kw(np.concatenate([prev, x]))[SR:]; e.append((y ** 2).sum(1).reshape(-1, h).mean(1)); prev = np.concatenate([prev, x])[-SR:]
    p.wait(); c = np.concatenate([[0], np.cumsum(np.concatenate(e))]); f = lambda w: db((c[w:] - c[:-w]) / (w * 1.0)).astype(np.float32)
    return f(8), f(2), n / SR
def mixdb(G, z):
    r = []
    for ts, fn in z['recs']:
        q = raw(G) + '/_log/' + fn; c = q + '.npz'
        if not os.path.exists(c): a, b, L = longpower(q); np.savez(c, a=a, b=b, L=L)
        z2 = np.load(c); r.append((ts, z2['a'], z2['b'], float(z2['L'])))
    return r
if __name__ == '__main__':
    G, run = sys.argv[1:3]; M, H = load(G, run); SP = spritemap(raw(G)); nm = lambda f, o: next((k for k, (a, d) in SP.items() if a - .02 <= o < a + d), None); R = sorted((r['t'], r.get('mult'), r.get('mode')) for r in M['rounds'])
    print('marks', [(m[1], round((m[0] - M['marks'][0][0]) / 1000, 1)) for m in M['marks']][:60])
    for z, E, bn, con in H:
        mx = mixdb(G, z); t0 = M['marks'][0][0]
        def lv(t):
            for ts, a, _, L in mx:
                i = int((t - ts) / 50)
                if 0 <= i < len(a): return round(float(a[i:i + 8].max()), 1)
        rows = [(t, 'ROUND', f'x{m} {q or ""}') for t, m, q in R] + [(m[0], 'mark', m[1]) for m in M['marks']]
        gv = {}
        for e in E:
            if e['k'] == 'g': gv[e['n']] = e['v']
            if e['k'] == 'start':
                n = e['n']; p = []; seen = 0
                k = con.get(n)
                while k and seen < 8: p.append(gv.get(k)); k = con.get(k); seen += 1
                vol = 1
                for q in p: vol *= 1 if q is None else q
                rows.append((e['t'], 'play', f"{(nm(0, e['o']) if SP and e['dur'] > 60 else None) or bn.get(e['b'], '?')}  {e['d'] if e['d'] and e['d'] < 1000 else e['dur']:.2f}s{' loop' if e['loop'] else ''} rate {e['r']:.2f} vol {vol:.2f} {'in %.2fs' % e['w'] if e['w'] > 0 else ''}| mix {lv(e['t'])}"))
            if e['k'] == 'play': rows.append((e['t'], 'html', f"{e['src'][-60:]} v{e['v']} loop{e['loop']}"))
            if e['k'] == 'osc': rows.append((e['t'], 'osc', f"{e['ty']} {e['f']}"))
            if e['k'] == 'stop' and '-v' in sys.argv: rows.append((e['t'], 'stop', e['n']))
            if e['k'] in ('ctx', 'state'): rows.append((e['t'], e['k'], str(e.get('state') or e.get('s'))))
        for t, k, s in sorted(rows, key=lambda r: r[0]): print(f'{(t - t0) / 1000:7.2f} {k:6} {s}')
