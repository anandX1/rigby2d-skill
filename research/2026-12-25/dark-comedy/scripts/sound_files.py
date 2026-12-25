"""Measure every sound of a game -> cache/sound/measures/<label>.json
python -X utf8 sound_files.py <label> <folder> [ext]      one file per sound (ours)
python -X utf8 sound_files.py <label> <studio/game>       files and one-file packs of a captured demo (raw/games/.../audio)"""
import sys, os, json, glob
from concurrent.futures import ThreadPoolExecutor
from sound_lib import *
from sound_sprites import spritemap
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', 'cache', 'sound', 'measures'); os.makedirs(OUT, exist_ok=True); RAW = os.path.join(HERE, '..', '..', '..', '..', 'studio', 'library', 'research', 'raw', 'games')
PACK = {}
def unpack(f):          # a one-file pack is opened once into a passing raw file
    t = os.path.join(OUT, '_' + os.path.basename(f) + str(os.getpid()) + '.raw'); subprocess.run([FF, '-v', 'error', '-y', '-i', f, '-ac', '2', '-ar', str(SR), '-f', 's16le', t]); return np.memmap(t, np.int16, 'r')[:os.path.getsize(t) // 4 * 2].reshape(-1, 2)
def one(j):
    f, n, a, d = j
    try: o = measure(pcm(f) if a is None else np.asarray(PACK[f][int(a * SR):int((a + d) * SR)], np.float64) / 32768)
    except Exception as e: return dict(name=n, err=str(e)[:100])
    return dict(name=n, file=os.path.basename(f), at=a, kb=round(os.path.getsize(f) / 1000, 1) if a is None else None, **({k: (v.item() if hasattr(v, 'item') else v) for k, v in o.items()} if o else {'silent': 1}))
def run(L, D, ext=None):
    if not os.path.isdir(D): D = os.path.join(RAW, D.replace('/', '__'), 'audio')
    F = [f for f in sorted(glob.glob(D + '/*')) if os.path.isfile(f) and (f.endswith(ext) if ext else not f.endswith(('.json', '.md')))]; S = spritemap(D); J = []
    for f in F:
        if S and os.path.getsize(f) > 300000 and len(F) < 8: PACK[f] = unpack(f); J += [(f, k, a, d) for k, (a, d) in S.items() if (a + d) * SR <= len(PACK[f]) + SR]
        else: J.append((f, os.path.basename(f), None, None))
    with ThreadPoolExecutor(3) as p: R = list(p.map(one, J))
    json.dump(dict(label=L, files=len(F), mb=round(sum(map(os.path.getsize, F)) / 1e6, 2), sounds=R), open(f'{OUT}/{L}.json', 'w'), indent=0); PACK.clear()
    for q in glob.glob(f'{OUT}/_*{os.getpid()}.raw'):
        try: os.unlink(q)
        except OSError: pass
    print(L, len(F), 'files', len(R), 'sounds', round(sum(map(os.path.getsize, F)) / 1e6, 2), 'MB', flush=True)
if __name__ == '__main__':
    if sys.argv[1] == 'all':          # list on stdin: label folder-or-slug [ext]; what is measured already is skipped
        for q in sys.stdin.read().split('\n'):
            q = q.split()
            if q and not os.path.exists(f'{OUT}/{q[0]}.json'):
                try: run(*q)
                except Exception as e: print(q[0], 'failed', str(e)[:200], flush=True)
    else: run(*sys.argv[1:4])
