"""Can you hear the loop start again? python joins.py <loop.wav or .ogg ...> [--len 32] [--bar 2]. --len: seconds of the loop, --bar: seconds of one bar (240 / tempo). The kit puts the song's own join .25 s into the file, and the file itself wraps at --len. Both are compared with every bar line of the same song."""
import sys, numpy as np, soundfile as sf
a = sys.argv[1:]; L = float(a[a.index('--len') + 1]) if '--len' in a else 32.; B = float(a[a.index('--bar') + 1]) if '--bar' in a else 2.; M = round(L / B); F = [p for i, p in enumerate(a) if p[:2] != '--' and (i == 0 or a[i - 1][:2] != '--')]
def feel(x, at, sr):
    w = int(.05 * sr); p, q = x[at - w:at], x[at:at + w]; r = lambda y: 20 * np.log10(np.sqrt((y ** 2).mean()) + 1e-6); s = lambda y: np.log10(np.abs(np.fft.rfft(y * np.hanning(w)))[:w // 4] + 1e-3); return abs(r(p) - r(q)), np.abs(s(p) - s(q)).mean(), np.abs(np.diff(x[at - 40:at + 40])).max() / (np.abs(x[at - w:at + w]).max() + 1e-6)
for f in F:
    x, sr = sf.read(f); m = x.mean(1); n = int(L * sr); r = int(.25 * sr); y = np.concatenate([m[:n], m[:n]])
    o = np.array([feel(y, r + int(b * B * sr) + d, sr) for b in range(1, M) for d in (-60, -20, 0, 20, 60)]).max(0)
    for t, at in (('song', r + n), ('file', n)):
        j = np.array(feel(y, at, sr)); w = np.array([feel(y, at + int(b * B * sr), sr) for b in range(1 - M, 0)]).max(0); w = np.maximum(w, o) if t == 'song' else w
        print(f"{f.split('/')[-1]:18s} {len(m)/sr:.3f}s {t} join: step {j[0]:4.1f} dB, colour {j[1]:.2f}, click {j[2]:.2f}   same beat in other bars up to {w[0]:4.1f} dB, {w[1]:.2f}, {w[2]:.2f}   {'fine' if (j <= w * 1.15 + [.5, .05, .02]).all() else 'LISTEN'}")
