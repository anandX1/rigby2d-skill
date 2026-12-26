"""Where can a song be cut into loops? python song.py <file> <bpm>: true tempo, start of the first beat, key, and loudness, bass, brightness bar by bar."""
import sys, numpy as np, librosa
p, bpm = sys.argv[1], float(sys.argv[2]); x, sr = librosa.load(p, sr=22050); o = librosa.onset.onset_strength(y=x, sr=sr, hop_length=128); fr = sr / 128
best = max(((np.abs(np.sum(o * np.exp(-2j * np.pi * np.arange(len(o)) / fr * b / 60))), b) for b in np.arange(bpm - 4, bpm + 4, .02)))[1]
z = np.sum(o * np.exp(-2j * np.pi * np.arange(len(o)) / fr * best / 60)); first = (-np.angle(z) / (2 * np.pi)) % 1 * 60 / best
C = librosa.feature.chroma_cqt(y=x, sr=sr).mean(1); K = 'C C# D Eb E F F# G Ab A Bb B'.split(); M = [6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88]; m = [6.33, 2.68, 3.52, 5.38, 2.6, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17]
key = sorted(((np.corrcoef(C, np.roll(t, i))[0, 1], K[i] + w) for i in range(12) for t, w in ((M, ''), (m, 'm'))), reverse=True)[:3]
bar = 240 / best; beat = 60 / best; S = [np.mean([o[int((first + (b * 4 + k) * beat) * fr)] for b in range(int((len(x) / sr - first) / bar))]) for k in range(4)]
print(p, f'{len(x)/sr:.2f}s  bpm {best:.2f}  first beat {first:.3f}s  key', [k[1] for k in key], ' strength of beats 1-4', np.round(S, 2))
for b in range(int((len(x) / sr - first) / bar)):
    y = x[int((first + b * bar) * sr):int((first + (b + 1) * bar) * sr)]; P = np.abs(np.fft.rfft(y)) ** 2; F = np.fft.rfftfreq(len(y), 1 / sr); d = 20 * np.log10(np.sqrt((y ** 2).mean()) + 1e-9); print(f'{b:3d} {first+b*bar:6.2f}s {d:6.1f} dB  bass {100*P[F<150].sum()/P.sum():3.0f}%  centre {(P*F).sum()/P.sum():5.0f}  ' + '#' * int(max(0, d + 40)))
