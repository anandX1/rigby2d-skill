"""python -X utf8 sound_manifest.py [studio__game ...] : adds our sound files to each game's manifest.json (read just before writing, only our own entries change)"""
import json, os, sys, glob, hashlib
from sound_roles import role
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..', 'studio', 'library', 'research', 'raw', 'games')); MEA = os.path.join(HERE, '..', 'cache', 'sound', 'measures')
def measures():
    out = {}
    for p in glob.glob(MEA + '/*.json'):
        d = json.load(open(p)); by = {}
        for s in d['sounds']: by.setdefault(s.get('file') or s['name'], []).append(s)
        out[d['label']] = by
    return out
def run(slugs):
    M = measures()
    for sl in slugs:
        a = f'{RAW}/{sl}/audio'
        if not os.path.isdir(a): continue
        url = {}; day = {}
        for j in glob.glob(a + '/_log/*.json'):
            if '.map.' in j: continue
            m = json.load(open(j))
            for r in m['net']:
                if r.get('kind') == 'audio': url[r['file']] = r['u']; day[r['file']] = m['date']
        files = [f for f in sorted(os.listdir(a)) if os.path.isfile(f'{a}/{f}')]; best = max(M.items(), key=lambda kv: sum(f in kv[1] for f in files), default=(None, {})) if files else (None, {}); by = best[1] if files and any(f in best[1] for f in files) else {}
        new = []
        for f in files:
            S = by.get(f, []); one = len(S) == 1; e = dict(path=f'studio/library/research/raw/games/{sl}/audio/{f}', what='sound file from the free demo' + (f', {len(S)} sounds in one file' if len(S) > 1 else ''), role=(role(S[0]['name']) if one else 'all sounds in one file') if S else role(f), source_url=url.get(f) or f'https://www.circus.fyi/casinos/demo/{sl.replace("__", "/")}', date=str(day.get(f, '2026-12-25'))[:10], size=os.path.getsize(f'{a}/{f}'), by='sound')
            if one: e.update(length_s=S[0].get('sec'), lufs=S[0].get('lufs'), loudest_04s=S[0].get('loudest'), true_peak=S[0].get('peak'))
            elif S: e['sounds'] = [dict(name=s['name'], role=role(s['name']), at_s=s.get('at'), length_s=s.get('sec'), lufs=s.get('lufs'), loudest_04s=s.get('loudest'), true_peak=s.get('peak')) for s in S]
            new.append(e)
        for f in sorted(os.listdir(a + '/_log')) if os.path.isdir(a + '/_log') else []:
            if f.endswith('.npz'): continue
            k = 'our recording of the page while playing' if f.endswith('.webm') else 'map of sound names and times, from the demo' if '.map.' in f else 'our log of requests, bets and sound calls'
            new.append(dict(path=f'studio/library/research/raw/games/{sl}/audio/_log/{f}', what=k, source_url=f'https://www.circus.fyi/casinos/demo/{sl.replace("__", "/")}', date='2026-12-25', size=os.path.getsize(f'{a}/_log/{f}'), by='sound'))
        p = f'{RAW}/{sl}/manifest.json'; old = json.load(open(p, encoding='utf8')) if os.path.exists(p) else []
        if not isinstance(old, list): print(sl, 'other shape, left alone'); continue
        mine = {e['path'] for e in new}; keep = [e for e in old if e.get('path') not in mine and not (e.get('by') == 'sound' and not os.path.exists(os.path.join(RAW, '..', '..', '..', '..', '..', e['path'])))]
        t = p + '.sound.tmp'; json.dump(keep + new, open(t, 'w', encoding='utf8'), indent=1, ensure_ascii=False); os.replace(t, p); print(sl, 'kept', len(keep), 'ours', len(new))
if __name__ == '__main__': run(sys.argv[1:] or sorted(os.path.basename(os.path.dirname(p)) for p in glob.glob(RAW + '/*/audio')))
