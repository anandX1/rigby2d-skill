"""Plays every finished sound through models of the things people really listen on, and flags what would fail there.
python devices.py <clean folder> [name ...]"""
import sys, glob, os, numpy as np, soundfile as sf
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from kit import flt, loud, SR
from scipy.signal import resample_poly
mono = lambda x: np.repeat(x.mean(1, keepdims=True), 2, 1)
DEV = {'phone': lambda x: mono(flt(x, 400, 11000, 4)), 'laptop': lambda x: flt(x, 200, 14000, 3), 'bt box': lambda x: mono(flt(x, 90, 15000, 3)), 'earbuds': lambda x: flt(x, 60) + .7 * flt(flt(x, 2500), 6000), 'headphones': lambda x: x}
LEAD = ('spin', 'smash', 'drop', 'pay_', 'slam', 'ticket', 'bell', 'giant', 'grow', 'burst', 'full', 'final', 'land_last')  # must hit on every device
bad = 0; rows = []
for p in sorted(glob.glob(sys.argv[1] + '/*.wav')):
    n = os.path.basename(p)[:-4]
    if len(sys.argv) > 2 and not any(n.startswith(a) for a in sys.argv[2:]): continue
    x, _ = sf.read(p, always_2d=True); f = loud(x); D = {k: loud(d(x)) - f for k, d in DEV.items()}; w = []
    tp = 20 * np.log10(np.abs(resample_poly(x, 4, 1, axis=0)).max() + 1e-9); m = loud(mono(x)) - f
    P = np.abs(np.fft.rfft(x.mean(1))) ** 2; F = np.fft.rfftfreq(len(x), 1 / SR); s = lambda a, b: P[(F >= a) & (F < b)].sum() / P.sum()
    if D['phone'] < (-9 if n.startswith(LEAD) or n.startswith('mus_') else -12): w.append('weak on phone')
    if m < -2.5: w.append('loses level in mono')
    if tp > -1: w.append('peak %.1f' % tp)
    if s(2500, 5500) > .5 and len(x) < SR and f > -22: w.append('sharp on earbuds')
    if np.abs(x[:40]).max() > .5: w.append('clicks at start')
    e = np.abs(x).max(1); on = int(np.argmax(e > e.max() * .1)) / SR * 1000
    if on > 45 and not n.startswith(('mus_', 'charge', 'gather', 'throw', 'laugh', 'page', 'paper', 'cheer', 'curtain', 'swell', 'hand', 'heave', 'stretch', 'grow', 'card', 'ui')): w.append('starts %d ms late' % on)
    bad += bool(w); rows.append((n, f, D['phone'], D['laptop'], D['bt box'], m, tp, '; '.join(w)))
print('sound            level  phone laptop  btbox   mono   peak')
for r in rows:
    if r[7] or len(sys.argv) > 2: print(r[0].ljust(16), *('%6.1f' % v for v in r[1:7]), ' ' + r[7])
L = [r for r in rows if r[0].startswith(LEAD)]; print(f'{len(rows)} sounds, {bad} flagged. Key hits on a phone speaker: median {np.median([r[2] for r in L]) if L else 0:.1f} dB')
