"""Is a finished sound set shaped like a slot's? One table and a list of faults. Reads the game's audio folder; changes nothing.
python check_set.py <audio folder> [--card card.json] [--all]
card.json (optional) names the parts of THIS game. "land" means land and land_0, land_1 ...; "mus_main*" means every name that starts so:
  {"press": ["spin"], "everyday": ["land", "ui"], "win": ["pay_0", "pay_1", "slam_0", "slam_1"], "base": ["mus_main"], "bonus": ["mus_encore"], "hot": ["mus_main_hot"], "ignore": ["gal"]}
"win" goes from the smallest win to the biggest. Levels are those of the files: volumes set in the game's player come on top."""
import sys, os, glob, json, re, subprocess
from concurrent.futures import ThreadPoolExecutor
import numpy as np
sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit
A = sys.argv[1:]; card = json.load(open(A[A.index('--card') + 1], encoding='utf-8')) if '--card' in A else {}; D = A[0]
GUESS = {'press': ['spin', 'press'], 'everyday': ['land', 'last', 'ui', 'tick', 'count', 'hook', 'high'], 'win': ['pay', 'fan', 'slam', 'tier'], 'base': ['mus_main*', 'mus_base*'], 'bonus': ['mus_*'], 'hot': [], 'ignore': []}
C = {k: card.get(k, v) for k, v in GUESS.items()}
def read(p):
    r = subprocess.run([kit.FF, '-v', 'error', '-i', p, '-ac', '2', '-ar', str(kit.SR), '-f', 'f32le', 'pipe:1'], capture_output=True)
    return np.frombuffer(r.stdout, np.float32).reshape(-1, 2).astype(float)
def whole(x):  # loudness over the whole piece, quiet gaps left out: for songs
    k = kit.flt(x, 60); k = k + .58 * kit.flt(x, 1500); w = kit.N(.4); n = max(1, len(k) // w); e = np.array([(b ** 2).sum(1).mean() for b in np.array_split(k[:n * w], n)]); L = -.69 + 10 * np.log10(e + 1e-12); g = L > max(-70, L.max() - 25); return -.69 + 10 * np.log10(e[g].mean() + 1e-12)
def look(p):
    x = read(p); n = os.path.splitext(os.path.basename(p))[0]
    if len(x) < 200: return n, None
    song = n.startswith('mus_'); m = x.mean(1); e = np.abs(x).max(1); ph = np.repeat(kit.flt(m[:, None], 400, 11000, 4), 2, 1)
    return n, dict(s=len(x) / kit.SR, db=whole(x) if song else kit.loud(x), peak=20 * np.log10(e.max() + 1e-9), over=int((e >= 1).sum()), phone=kit.loud(ph) - kit.loud(x), hit=int(np.argmax(e > e.max() * .1)) / kit.SR * 1000, kb=os.path.getsize(p) / 1024)
F = sorted({os.path.splitext(p)[0]: p for ext in ('mp3', 'wav', 'ogg') for p in glob.glob(D + '/*.' + ext)}.values())  # one format per sound, ogg first
F = [p for p in F if 'pack' not in os.path.basename(p)]
if not F: sys.exit('no sounds in ' + D)
with ThreadPoolExecutor(6) as ex: S = {n: v for n, v in ex.map(look, F) if v}
fits = lambda n, i: n.startswith(i[:-1]) if i.endswith('*') else n == i or n.startswith(i + '_')
ign = lambda n: any(fits(n, i) for i in C['ignore']); fam = lambda n: re.sub(r'_\d+$', '', n)
def group(k): return [n for n in S if not ign(n) and any(fits(n, i) for i in C[k])]
hot = [n for n in S if n.endswith('_hot') or n in group('hot')]; press = [n for n in group('press') if not n.startswith('mus_')]
every = [n for n in group('everyday') if not n.startswith('mus_')]; win = sorted((n for n in group('win') if not n.startswith('mus_')), key=lambda n: ([fits(n, i) for i in C['win']].index(True), n))
base = [n for n in group('base') if n not in hot]; bonus = [n for n in S if n.startswith('mus_') and n not in base and n not in hot and any(fits(n, i) for i in C['bonus'])]
bad = []; say = lambda t: bad.append(t); med = lambda L: float(np.median([S[n]['db'] for n in L]))
line = lambda t, L: print(f"  {t:10s} " + (', '.join(f"{n} {S[n]['db']:.1f}/{S[n]['s']:.1f}s" for n in L) or '-'))
print(f"{D}\n{len(S)} sounds, {sum(v['s'] for v in S.values()) / 60:.1f} minutes, {sum(v['kb'] for v in S.values()) / 1024:.1f} MB in one format.  level (LUFS-like) / length")
for t, L in (('press', press), ('everyday', every), ('wins', win), ('base songs', base), ('hot parts', hot), ('bonus', bonus)): line(t, L)
if every and win:
    r = max(S[n]['db'] for n in win) - med(every); print(f'  From an everyday sound to the biggest win: {r:.0f} dB (live games 13-25)')
    if r < 13: say(f'everything is nearly as loud as the biggest win ({r:.0f} dB apart, live games 13-25)')
if press and win and med(press) > max(S[n]['db'] for n in win) - 1.5: say('the press is as loud as the biggest win, and it is the sound heard most')
if press and len(press) < 3: say(f'the press has {len(press)} take(s): make 3')
for f in sorted({fam(n) for n in every}):
    k = [n for n in every if fam(n) == f]
    if f.startswith(('land', 'tick', 'hook', 'count')) and not f.endswith('last') and len(k) < 2 and S[k[0]]['s'] < .5: say(f'{f}: only one take of a sound heard all the time')
steps = {}
for n in win: steps.setdefault(fam(n), []).append(n)
for L in ([win] if 'win' in card else steps.values()):
    for a, b in zip(L, L[1:]):
        if S[b]['s'] < S[a]['s'] * .95: say(f"{b} ({S[b]['s']:.1f} s) is shorter than the smaller win {a} ({S[a]['s']:.1f} s)")
        if S[b]['db'] < S[a]['db'] - 1.5: say(f"{b} is quieter than the smaller win {a} ({S[b]['db']:.1f} against {S[a]['db']:.1f})")
if base:
    t = sum(S[n]['s'] for n in base); print(f'  Base music before anything repeats: {t:.0f} s of calm music in {len(base)} song(s), about {t / 4:.0f} spins at 4 s a spin')
    if t < 60: say(f'only {t:.0f} s of calm music: live games mostly have 46-136 s. Add parts or songs')
    if not hot and len(base) < 2: say('the base music has no second state: nothing changes on a win')
if base and bonus:
    d = med(bonus) - med(base); print(f'  Bonus songs are {d:+.0f} dB against the base song (Underworld 2: +5)'); sp = [S[n]['db'] for n in bonus]
    if max(sp) - min(sp) > 4: say(f'bonus songs differ by {max(sp) - min(sp):.0f} dB: even them out')
for n, v in S.items():
    if ign(n): continue
    if v['over'] > 3: say(f"{n}: {v['over']} samples at full scale (cracks; Stake marks audio above 0 dBFS down)")
    elif v['peak'] > -.5: say(f"{n}: peak {v['peak']:.1f} dB, keep under -1")
    if (n in press or n in win) and v['phone'] < -9: say(f"{n}: loses {-v['phone']:.0f} dB on a phone speaker")
    if (n in press or n in every) and v['hit'] > 45: say(f"{n}: starts {v['hit']:.0f} ms late")
mb = sum(v['kb'] for v in S.values()) / 1024
if mb > 8.3: say(f'{mb:.1f} MB: the sound of heavier files came late in the games we measured. Aim for 6')
print(f'\n{len(bad)} to look at' + (':' if bad else '.'))
for t in bad[: None if '--all' in A else 25]: print('  -', t)
if len(bad) > 25 and '--all' not in A: print(f'  ... {len(bad) - 25} more with --all')
