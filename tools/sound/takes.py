"""Lists every separate sound inside recordings: where it starts, how long it rings, its level, weight and note. For choosing cuts.
python takes.py <file or folder> [name part ...]"""
import sys, os, glob, numpy as np, soundfile as sf
sys.stdout.reconfigure(encoding='utf-8'); a = sys.argv[1:]
F = sorted(q for e in ('wav', 'mp3', 'ogg') for q in glob.glob(a[0] + '/*.' + e)) if os.path.isdir(a[0]) else [a[0]]
NAME = 'C C# D D# E F F# G G# A A# B'.split()
def note(x, sr):          # the strongest steady tone after the blow, 60-2000 Hz
    y = x[int(.05 * sr):int(.6 * sr)]
    if len(y) < sr * .12: return ''
    P = np.abs(np.fft.rfft(y * np.hanning(len(y)), 1 << 17)); f = np.fft.rfftfreq(1 << 17, 1 / sr); m = (f > 60) & (f < 2000); i = np.argmax(P * m); s = P[i] ** 2 / (P[m] ** 2).sum(); k = 69 + 12 * np.log2(f[i] / 440); r = int(round(k)); return f'{NAME[r % 12]}{r // 12 - 1}{100 * (k - r):+3.0f}c {f[i]:5.0f}Hz'
for p in F:
    n = os.path.basename(p)
    if len(a) > 1 and not any(k in n for k in a[1:]): continue
    x, sr = sf.read(p, always_2d=True); st = np.abs(x[:, 0] - x[:, -1]).max() > .02; x = x.mean(1); h = int(.005 * sr); e = np.sqrt(np.array([(x[i:i + 2 * h] ** 2).mean() for i in range(0, len(x) - 2 * h, h)]) + 1e-12); top = e.max(); on = []; i = 0
    while i < len(e):
        w = e[max(0, i - 24):i]
        if e[i] > top * .035 and (len(w) == 0 or e[i] > 3.2 * np.median(w)) and (not on or i - on[-1] > 24): on.append(i); i += 6
        i += 1
    print(f'\n{n}  {len(x) / sr:.1f}s {"stereo" if st else "mono"}')
    for j, i in enumerate(on):
        z = on[j + 1] if j + 1 < len(on) else len(e); s = e[i:z]; k = int(np.argmax(s)); d = next((q for q in range(k, len(s)) if s[q] < s[k] * .06), len(s)); y = x[i * h:(i + max(d, 12)) * h]; P = np.abs(np.fft.rfft(y)) ** 2; f = np.fft.rfftfreq(len(y), 1 / sr); b = lambda l, u: 100 * P[(f >= l) & (f < u)].sum() / P.sum()
        print(f'  {i * h / sr:5.2f}  rings {d * h / sr:4.2f}s  peak at +{k * h / sr * 1000:3.0f} ms  {20 * np.log10(s[k] / top):5.1f} dB  <120 {b(0, 120):3.0f}%  120-500 {b(120, 500):3.0f}%  -2.5k {b(500, 2500):3.0f}%  above {b(2500, 3e4):3.0f}%  {note(y, sr)}')
