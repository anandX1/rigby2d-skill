"""python -X utf8 sound_csv.py : every measured sound in one table, ../sound.csv (roles are judged from the names)"""
import csv, glob, json, os
from sound_roles import role
H = os.path.dirname(os.path.abspath(__file__)); K = 'game set name role seconds lufs loudest_04s true_peak attack_ms brightness_hz bass_pct top_pct stereo_side_pct phone_loss_db bpm_estimate key_estimate in_file kb'.split()
SET = {'hard-hat-havoc': 'A clean', 'angry-balls': 'A clean', 'missprint': 'ours', 'butcher-vs-glutton': 'ours', 'mr-chuckles': 'ours', 'toon-biker': 'sibling (tied studio)', 'clock': 'sibling (tied studio)', 'bank-basher-2': 'D left out', 'midas-squares': 'D left out'}
n = 0
with open(H + '/../sound.csv', 'w', newline='', encoding='utf8') as f:
    w = csv.writer(f); w.writerow(K)
    for p in sorted(glob.glob(H + '/../cache/sound/measures/*.json')):
        d = json.load(open(p))
        for s in d['sounds']:
            w.writerow([d['label'], SET.get(d['label'], 'C tied or pushed'), s['name'], role(s['name']), s.get('sec'), s.get('lufs'), s.get('loudest'), s.get('peak'), s.get('attack_ms'), s.get('hz'), s.get('bass'), s.get('top'), s.get('side'), s.get('phone'), s.get('bpm'), s.get('key'), s.get('file') if s.get('at') is not None else '', s.get('kb') or '']); n += 1
print(n, 'rows')
