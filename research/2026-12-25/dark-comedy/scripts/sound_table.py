"""python -X utf8 sound_table.py : one line per game from the measured files: music, press, reel stop, win tiers, voice, variants, gaps. Roles are judged from names."""
import json, glob, os, sys, collections, numpy as np
from sound_roles import role, event
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cache', 'sound', 'measures')
def med(v): return round(float(np.median(v)), 1) if v else None
def game(lb):
    d = json.load(open(f'{H}/{lb}.json')); S = [dict(s, role=role(s['name'])) for s in d['sounds'] if s.get('loudest') is not None]; R = collections.defaultdict(list)
    for s in S: R[s['role']].append(s)
    f = lambda r, k='loudest': [s[k] for s in R[r] if s.get(k) is not None]
    ev = collections.Counter(event(s['name']) for s in S)
    mus = [s for s in S if s['role'].startswith('music') and s['sec'] > 15]; b = [s for s in mus if s['role'] == 'music base']; bo = [s for s in mus if s['role'] == 'music bonus']
    ton = [s['loudest'] for s in S if s['role'] == 'win tier']
    return dict(game=lb, files=d['files'], sounds=len(d['sounds']), mb=d['mb'], minutes=round(sum(s['sec'] for s in S) / 60, 1), base_loop_s=max([s['sec'] for s in b] or [0]), base_versions=len(b), base_lufs=[round(s['lufs'], 1) for s in b], bonus_loop_s=[round(s['sec']) for s in bo], bonus_lufs=[round(s['lufs'], 1) for s in bo], ambience=len(R['ambience']), press=f('press'), stop=med(f('reel stop')), stop_takes=len(R['reel stop']), stop_s=med(f('reel stop', 'sec')), scatter=f('scatter lands'), tiers=[(s['name'][-22:], s['sec'], s['loudest']) for s in R['win tier']], voice=len(R['character voice']), voice_level=med(f('character voice')), loudest_file=max(s['loudest'] for s in S), below_40=sum(s['loudest'] < -40 for s in S), over_zero=sum((s.get('peak') or -9) > 0 for s in S), multi_take_events=sum(v > 1 for v in ev.values()), events=len(ev))
if __name__ == '__main__':
    for lb in sys.argv[1:] or [os.path.basename(p)[:-5] for p in sorted(glob.glob(H + '/*.json'))]:
        g = game(lb); print('##', lb); [print('   ', k, v) for k, v in g.items() if k != 'game']
