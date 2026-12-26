"""Shared sound kit: cuts, tunes, layers, levels and encodes RECORDINGS (nothing here makes a tone or a noise). First built for Missprint.
import kit; kit.folders(raw, out, clean); then kit.hit / part / mix / master / save. Example: games/mr-chuckles/audio/build_sound.py"""
import os, subprocess, shutil
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly
SR = 44100; RAW = OUT = CLEAN = ''; FF = shutil.which('ffmpeg')
N = lambda s: int(round(s * SR))
def folders(raw, out, clean):
    global RAW, OUT, CLEAN
    RAW, OUT, CLEAN = (p.rstrip('/') + '/' for p in (raw, out, clean)); os.makedirs(OUT, exist_ok=True)

_files = {}
def rec(name):
    if name not in _files:
        p = next(q for e in ('.wav', '.ogg', '.mp3') if os.path.exists(q := RAW + name + e)); x, sr = sf.read(p, always_2d=True); x = np.repeat(x, 2, 1) if x.shape[1] == 1 else x[:, :2]; _files[name] = resample_poly(x, SR, sr, axis=0) if sr != SR else x
    return _files[name]
def flt(x, lo=None, hi=None, o=2):
    if lo: x = sosfilt(butter(o, lo, 'hp', fs=SR, output='sos'), x, axis=0)
    if hi: x = sosfilt(butter(o, min(hi, SR * .45), 'lp', fs=SR, output='sos'), x, axis=0)
    return x
def speed(x, r):  # like a tape: faster is also higher
    if abs(r - 1) < 1e-4: return x
    n = int((len(x) - 2) / r); x = flt(x, None, SR * .45 / r, 4) if r > 1.02 else x; t = np.arange(n) * r; return np.stack([np.interp(t, np.arange(len(x)), x[:, c]) for c in (0, 1)], 1)
def ends(x, a=.002, b=.04):
    x = x.copy(); n = min(N(a), len(x) // 3); m = min(N(b), len(x) // 2)
    if n: x[:n] *= np.linspace(0, 1, n)[:, None]
    if m: x[-m:] *= np.cos(np.linspace(0, np.pi / 2, m))[:, None] ** 2
    return x
def hit(name, at, d, rate=1., lo=None, hi=None, fade=None):  # one knock out of a scene: starts exactly on its attack, peak 1
    x = rec(name)[N(max(0, at - .03)):N(at + .12 + d * rate)]; x = flt(x, lo, hi) if lo or hi else x; e = np.abs(x).max(1); k = int(np.argmax(e[:N(.35)] > e[:N(.35)].max() * .12)); x = speed(x[max(0, k - N(.001)):], rate)[:N(d)]
    return ends(x, .001, fade or min(.12, d * .4)) / (np.abs(x).max() + 1e-9)
def part(name, at, d, rate=1., a=.06, b=.12, lo=None, hi=None):  # a stretch of movement: no attack, soft ends
    x = rec(name)[N(at):N(at + d * rate) + 4]; x = flt(x, lo, hi) if lo or hi else x; x = ends(speed(x, rate)[:N(d)], a, b); return x / (np.abs(x).max() + 1e-9)
def mix(dur, *layers):  # (sound, start, gain, pan)
    o = np.zeros((N(dur), 2))
    for x, t, g, *p in layers:
        if p: x = x * np.array([1 - max(0, p[0]), 1 + min(0, p[0])])
        a = N(t); n = min(len(x), len(o) - a); o[a:a + n] += x[:n] * g
    return o

def loud(x):  # loudest 0.4 s (or whole sound), K-weighted
    k = flt(x, 60); h = flt(x, 1500); k = k + .58 * h; w = min(N(.4), len(k)); c = np.cumsum(np.r_[0, (k ** 2).sum(1)]); e = (c[w:] - c[:-w]).max() / w if len(k) > w else (k ** 2).sum() / w
    return -.69 + 10 * np.log10(e + 1e-12)
def carry(x, most):  # small speakers cannot move air under ~300 Hz: overdrive the hit's own bass so its overtones carry it
    st = lambda m: np.stack([m, m], 1); phone = lambda y: loud(st(flt(y.mean(1), 400, 11000, 4))) - loud(y)
    if phone(x) >= most: return x
    lo = flt(x.mean(1), None, 200); pk = np.abs(lo).max() + 1e-9; b = st(flt(np.tanh(9 * lo / pk) + .6 * np.abs(np.tanh(5 * lo / pk)), 330, 1500)); b = b / (np.abs(b).max() + 1e-9) * pk; a, c = 0., 1.6
    for _ in range(9): m = (a + c) / 2; a, c = (a, m) if phone(x + b * m) >= most else (m, c)
    return x + b * c
def master(x, target, loop=False, most=None):
    x = flt(x, 28); x = x if most is None else carry(x, most); lo = flt(x.mean(1), None, 120)[:, None]; x = x - flt(x, None, 120) + lo  # bass in mono
    for _ in range(3): x = x * 10 ** ((target - loud(x)) / 20); p = .85; x = np.where(np.abs(x) > .6, np.sign(x) * (.6 + (p - .6) * np.tanh((np.abs(x) - .6) / (p - .6))), x)
    if not loop: e = np.abs(x).max(1); j = len(e) - int(np.argmax(e[::-1] > 10 ** (-62 / 20))); x = ends(x[:j], .0015, .03)
    return x
def save(name, x):
    os.makedirs(CLEAN, exist_ok=True); sf.write(CLEAN + name + '.wav', x, SR)  # full quality copy for check_devices.py
    mus = name.startswith('mus_'); w = OUT + name + '.wav'; sf.write(w, x, SR); ch = [] if mus or np.abs(x[:, 0] - x[:, 1]).max() > .02 else ['-ac', '1']
    for ext, c in (('ogg', ['-c:a', 'libvorbis', '-q:a', '4']), ('mp3', ['-c:a', 'libmp3lame', '-b:a', '128k' if mus else '96k'])): subprocess.run([FF, '-y', '-v', 'error', '-i', w, *ch, *c, OUT + name + '.' + ext], check=True)
    os.remove(w)
def seam(song, at, length, melt=.06, roll=.25):  # a stretch of music that repeats: the end melts into what was played just before the start; both ends wrapped so it repeats in every browser
    x = rec(song); a = N(at); L = N(length); y = x[a:a + L].copy(); c = N(melt); w = np.linspace(0, 1, c)[:, None]
    if a >= c: y[-c:] = y[-c:] * np.sqrt(1 - w) + x[a - c:a] * np.sqrt(w)
    else: y[:c] = y[:c] * np.sqrt(w) + x[a + L:a + L + c] * np.sqrt(1 - w)
    r = N(roll); return np.vstack([y[-r:], y, y[:r]])
def rise(x, a, b):  # wound tighter: the tape speeds up from a to b
    n = len(x); r = np.linspace(a, b, n * 2); t = np.cumsum(r); t = t[t < n - 2]; return np.stack([np.interp(t, np.arange(n), x[:, c]) for c in (0, 1)], 1)
