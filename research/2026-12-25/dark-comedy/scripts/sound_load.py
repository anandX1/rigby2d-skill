"""python -X utf8 sound_load.py [studio__game/run.json ...] : when the sound files were asked for, finished, decoded and first heard, next to the first bet"""
import sys, json, glob, os
RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'studio', 'library', 'research', 'raw', 'games')
def row(p):
    M = json.load(open(p)); t0 = M['marks'][0][0]; s = lambda t: None if t is None else round((t - t0) / 1000, 1)
    A = [r for r in M['net'] if r.get('kind') == 'audio']; dec = []; st = []; run = []
    for z in M.get('hook', []):
        for e in z['ev']:
            if e['k'] == 'dec': dec.append(e['t'])
            if e['k'] in ('start', 'play'): st.append(e['t'])
            if e['k'] in ('ctx', 'state') and (e.get('state') or e.get('s')) == 'running': run.append(e['t'])
    first = min([r['t'] for r in M['rounds']] or [0]) or None
    late = [r for r in A if first and r['t'] > first]
    big = sum(r['size'] for r in A) / 1e6
    return dict(game=p.replace('\\', '/').split('/')[-4], run=M['run'], files=len(A), mb=round(big, 2), page_mb=round((M.get('total') or 0) / 1e6, 1), asked_first=s(min([r['t'] for r in A] or [None] if A else [None])), asked_last=s(max([r['t'] for r in A])) if A else None, slowest_download_s=round(max([(r.get('end') or 0) for r in A])/1000,1) if A else None, slowest_decode_s=round(max([e['ms'] for z in M.get('hook',[]) for e in z['ev'] if e['k']=='dec'] or [0])/1000,1), decoded_first=s(min(dec)) if dec else None, decoded_last=s(max(dec)) if dec else None, unlocked=s(min(run)) if run else None, first_bet=s(first), first_sound=s(min(st)) if st else None, asked_after_first_bet=len(late))
if __name__ == '__main__':
    P = [os.path.join(RAW, a.split('/')[0], 'audio', '_log', a.split('/')[1]) for a in sys.argv[1:]] or sorted(glob.glob(RAW + '/*/audio/_log/*.json'))
    for p in P:
        if '.map.' in p: continue
        try: print(row(p))
        except Exception as e: print(p, repr(e))
