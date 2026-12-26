"""How top games use sound: opens a free demo, catches the sound files it loads, measures them IN MEMORY and saves only numbers.
python listen.py <studio/game>      one line per sound: length, loudness (dB), how fast it hits (ms), bass share, brightness, and for music tempo and key"""
import sys, io, os, re, json, subprocess, shutil, base64, tempfile
import numpy as np, librosa
from playwright.sync_api import sync_playwright
sys.stdout.reconfigure(encoding='utf-8'); FF = shutil.which('ffmpeg'); G = sys.argv[1]
def pcm(d):          # m4a cannot be read from a pipe: a passing temporary file, deleted at once
    f = tempfile.NamedTemporaryFile(delete=False); f.write(d); f.close()
    try: return np.frombuffer(subprocess.run([FF, '-v', 'error', '-i', f.name, '-ac', '1', '-ar', '22050', '-f', 'f32le', 'pipe:1'], capture_output=True).stdout, np.float32)
    finally: os.unlink(f.name)
def isaudio(d): return d[:4] in (b'OggS', b'RIFF', b'fLaC') or d[:3] == b'ID3' or d[4:8] == b'ftyp' or d[:2] in (b'\xff\xfb', b'\xff\xf3', b'\xff\xf1')
def look(n, d):
    x = pcm(d)
    if len(x) < 500: return None
    T = len(x) / 22050; h = 220; e = np.sqrt(np.convolve(x ** 2, np.ones(h) / h, 'same')[::h] + 1e-12); pk = e.max(); loud = 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9); a = int(np.argmax(e > pk * .9)); s = int(np.argmax(e > pk * .1))
    P = np.abs(np.fft.rfft(x[:22050 * 30])) ** 2; F = np.fft.rfftfreq(len(x[:22050 * 30]), 1 / 22050); bass = P[F < 120].sum() / P.sum(); c = (P * F).sum() / P.sum(); o = [n[-44:], round(T, 2), round(float(loud), 1), (a - s) * 10, round(float(bass) * 100), int(c)]
    if T > 9:
        y = x[:22050 * 40]; bpm = float(np.atleast_1d(librosa.feature.tempo(y=y, sr=22050))[0]); C = librosa.feature.chroma_cqt(y=y, sr=22050).mean(1); K = 'C C# D Eb E F F# G Ab A Bb B'.split(); M = [6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88]; m = [6.33, 2.68, 3.52, 5.38, 2.6, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17]
        o += [round(bpm), max((np.corrcoef(C, np.roll(t, i))[0, 1], K[i] + w) for i in range(12) for t, w in ((M, ''), (m, 'm')))[1]]
    return o
def parts(d):          # one long file with every sound in it: cut at the silences, each piece measured by its loudest 0.4 s
    x = pcm(d); h = 441; n = len(x) // h; e = 10 * np.log10((x[:n * h].reshape(n, h) ** 2).mean(1) + 1e-9); on = e > -58; out = []; i = 0
    while i < n:
        if not on[i]: i += 1; continue
        j = i
        while j < n and on[j:j + 12].any(): j += 1
        y = x[i * h:j * h]
        if j - i > 3:
            w = min(20, j - i); c = np.convolve(10 ** (e[i:j] / 10), np.ones(w) / w, 'valid'); a = e[i:j]; P = np.abs(np.fft.rfft(y[:22050 * 20])) ** 2; F = np.fft.rfftfreq(len(y[:22050 * 20]), 1 / 22050); out.append((round((j - i) * .02, 2), round(float(10 * np.log10(c.max())), 1), int(np.argmax(a > a.max() - 6)) * 20, round(100 * float(P[F < 120].sum() / P.sum())), int((P * F).sum() / P.sum())))
        i = j
    return out
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome', headless=True, args=['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist', '--mute-audio']); t = b.new_context(viewport={'width': 1280, 'height': 720}).new_page(); L = []
    t.on('response', lambda r: L.append(r) if '.engine.io' in r.url and r.status in (200, 206) else None)
    t.goto('https://www.circus.fyi/casinos/demo/' + G, wait_until='domcontentloaded', timeout=45000); t.wait_for_timeout(3000)
    t.get_by_role('button', name='Play free demo').first.click(); t.wait_for_timeout(4000); t.get_by_role('button', name='Play demo').first.click(); t.wait_for_timeout(13000)
    f = [f for f in t.frames if 'live.engine.io' in f.url]
    if f:
        x = f[0].frame_element().bounding_box()
        for _ in range(3): t.mouse.click(x['x'] + x['width'] / 2, x['y'] + x['height'] / 2); t.wait_for_timeout(1800)
        for _ in range(3): t.keyboard.press('Space'); t.wait_for_timeout(2500)
    R = {}
    for r in L:
        u = r.url.split('?')[0]; e = u.rsplit('.', 1)[-1].lower()
        if u in R or e in ('png', 'webp', 'jpg', 'jpeg', 'avif', 'css', 'woff2', 'ttf', 'mp4'): continue
        try: d = r.body()
        except Exception: continue
        if isaudio(d) or e in ('mp3', 'ogg', 'wav', 'm4a', 'webm', 'aac', 'opus'): R[u] = d
        elif b'data:audio' in d:          # sounds packed inside a script
            for i, m in enumerate(re.finditer(rb'data:audio/[a-z0-9+-]+;base64,([A-Za-z0-9+/=]+)', d)): R[f'{u}/in{i}'] = base64.b64decode(m[1] + b'=' * (-len(m[1]) % 4))
    b.close()
rows = [q for q in (look(u.split('/')[-1], d) for u, d in R.items()) if q]; rows.sort(key=lambda q: -q[1])
print(G, len(rows), 'sounds,', round(sum(map(len, R.values())) / 1e6, 1), 'MB'); print('name | s | dB | hit ms | bass % | centre Hz | bpm key')
for q in rows: print(' | '.join(map(str, q)))

for u, d in R.items():
    if len(d) < 1200000: continue
    q = parts(d)
    if len(q) < 8: continue
    print('INSIDE', u.split('/')[-1][:40], len(q), 'pieces: s | loudest 0.4 s dB | hits at ms | bass % | centre Hz')
    for name, f in (('music 18 s+', lambda r: r[0] >= 18), ('long 4-18 s', lambda r: 4 <= r[0] < 18), ('mid 1.2-4 s', lambda r: 1.2 <= r[0] < 4), ('short', lambda r: r[0] < 1.2)):
        z = sorted((r for r in q if f(r)), key=lambda r: r[1]); 
        if z: m = np.array(z); print(' ', name, len(z), '| dB quietest/middle/loudest', z[0][1], round(float(np.median(m[:, 1])), 1), z[-1][1], '| hit ms', int(np.median(m[:, 2])), '| bass %', int(np.median(m[:, 3])), '| Hz', int(np.median(m[:, 4])), '| s', round(float(np.median(m[:, 0])), 2))
