"""Shared measuring: K-weighted loudness (BS.1770), true peak, attack, brightness, bass, tempo. Read-only on other studios' files."""
import subprocess, shutil, numpy as np
FF = shutil.which('ffmpeg'); SR = 48000
def pcm(path, start=None, dur=None):
    a = [FF, '-v', 'error'] + (['-ss', str(start)] if start is not None else []) + (['-t', str(dur)] if dur is not None else []) + ['-i', path, '-vn', '-ac', '2', '-ar', str(SR), '-f', 'f32le', 'pipe:1']
    d = subprocess.run(a, capture_output=True).stdout; return np.frombuffer(d[:len(d) // 8 * 8], np.float32).reshape(-1, 2).astype(np.float64)
def fast(n):          # next length that is quick to transform
    k = 1 << max(0, int(np.ceil(np.log2(n)))); return min((q for q in (k, k * 3 // 4, k * 5 // 8, k * 9 // 16) if q >= n))
def kw(x):          # the two BS.1770 filters, applied through their exact frequency response (no scipy: importing it took 2 minutes on the busy laptop)
    n = fast(len(x) + SR // 2); z = np.exp(-2j * np.pi * np.fft.rfftfreq(n)); B1, A1, B2, A2 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, .73248077421585], [1, -2, 1], [1, -1.99004745483398, .99007225036621]; v = lambda c: c[0] + c[1] * z + c[2] * z * z
    r = v(B1) / v(A1) * v(B2) / v(A2); r[0] = 0; return np.stack([np.fft.irfft(np.fft.rfft(x[:, c], n) * r, n)[:len(x)] for c in range(x.shape[1])], 1)
def resample_poly(x, up, down, axis=0):          # exact band-limited change of rate for one block
    x = x[:, None] if x.ndim == 1 else x; n = len(x) // down * down
    if not n: return x[:, 0] if x.shape[1] == 1 else x
    X = np.fft.rfft(x[:n], axis=0); m = n * up // down; k = min(len(X), m // 2 + 1); y = np.fft.irfft(X[:k], m, axis=0) * up / down; return y[:, 0] if y.shape[1] == 1 else y
def power(x, step=.1, win=.4):          # K-weighted power in windows (sum of channels), short sounds padded to one window
    y = (kw(x) ** 2).sum(1); n = int(win * SR); h = int(step * SR)
    if len(y) < n: y = np.pad(y, (0, n - len(y)))
    c = np.concatenate([[0], np.cumsum(y)]); i = np.arange(0, len(y) - n + 1, h); return (c[i + n] - c[i]) / n
db = lambda p: -.691 + 10 * np.log10(np.maximum(p, 1e-12))
def integrated(p):
    q = p[db(p) > -70]
    if not len(q): return None
    r = q[db(q) > db(q.mean()) - 10]; return float(db(r.mean())) if len(r) else None
def measure(x, music=False):
    if len(x) < 480 or np.abs(x).max() < 1e-4: return None
    m = x.mean(1); T = len(x) / SR; p = power(x); h = 240; n = len(m) // h; e = np.sqrt((m[:n * h].reshape(n, h) ** 2).mean(1) + 1e-14); pk = e.max(); on = int(np.argmax(e > pk * .1)); hit = int(np.argmax(e > pk * .5)); live = np.nonzero(e > pk * .01)[0]
    seg = m[:SR * 40]; P = np.abs(np.fft.rfft(seg)) ** 2; F = np.fft.rfftfreq(len(seg), 1 / SR); S = P.sum(); tp = max(np.abs(resample_poly(x[i:i + 480000], 4, 1, axis=0)).max() for i in range(0, len(x), 480000)); L, R = x[:, 0], x[:, 1]; mid = ((L + R) ** 2).sum(); side = ((L - R) ** 2).sum()
    o = dict(sec=round(T, 2), live_sec=round((live[-1] - live[0] + 1) * h / SR, 2), lufs=None if integrated(p) is None else round(integrated(p), 1), loudest=round(float(db(p.max())), 1), peak=round(20 * np.log10(tp + 1e-9), 1), lead_ms=on * 5, attack_ms=(hit - on) * 5, hz=int((P * F).sum() / S), bass=round(100 * float(P[F < 120].sum() / S)), low_mid=round(100 * float(P[(F >= 120) & (F < 500)].sum() / S)), top=round(100 * float(P[F > 4000].sum() / S), 1), side=round(100 * float(side / (mid + side + 1e-12))))
    n9 = fast(len(x)); f9 = np.fft.rfftfreq(n9, 1 / SR); hp = f9 ** 2 / (f9 ** 2 + 300. ** 2); q9 = np.stack([np.fft.irfft(np.fft.rfft(x[:, c], n9) * hp, n9)[:len(x)] for c in (0, 1)], 1); o['phone'] = round(float(db(power(q9).max()) - db(p.max())), 1)          # dB lost on a small speaker that plays nothing below about 300 Hz
    if music or T > 9:
        y = resample_poly(m[:SR * 40], 1, 4); N = 1024; H = 120; w = np.hanning(N); fr = np.lib.stride_tricks.sliding_window_view(y, N)[::H]          # 12 kHz, 100 frames a second
        X = np.concatenate([np.abs(np.fft.rfft(fr[i:i + 1000] * w)) for i in range(0, len(fr), 1000)]); q = np.log1p(200 * X / X.max()); on2 = np.maximum(0, np.diff(q, axis=0)).sum(1); on2 -= np.convolve(on2, np.ones(100) / 100, 'same')
        ac = np.fft.irfft(np.abs(np.fft.rfft(on2, 2 * len(on2))) ** 2)[:len(on2)]; lag = np.arange(30, 101); sc = [(ac[l] + .5 * ac[min(2 * l, len(ac) - 1)] + .25 * ac[min(4 * l, len(ac) - 1)]) * np.exp(-.5 * (np.log2(6000 / l / 115) / .7) ** 2) for l in lag]; o['bpm'] = round(6000 / int(lag[int(np.argmax(sc))]))          # estimate: may be half or double
        F2 = np.fft.rfftfreq(16384, 1 / 12000); C = np.zeros(12); ok = (F2 > 60) & (F2 < 2000); pc = np.round(12 * np.log2(F2[ok] / 261.626)).astype(int) % 12
        for i in range(0, max(1, len(y) - 16384), 8192): np.add.at(C, pc, np.abs(np.fft.rfft(y[i:i + 16384], 16384))[ok])
        K = 'C C# D Eb E F F# G Ab A Bb B'.split(); M = [6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88]; N = [6.33, 2.68, 3.52, 5.38, 2.6, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17]
        o['key'] = max((np.corrcoef(C, np.roll(t, i))[0, 1], K[i] + w3) for i in range(12) for t, w3 in ((M, ''), (N, 'm')))[1]
        z = db(p); o['range'] = round(float(np.percentile(z, 95) - np.percentile(z, 10)), 1)
    return o
