import json, sys, os
R = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cache', 'sound', 'measures', sys.argv[1] + '.json'))); g = sys.argv[2] if len(sys.argv) > 2 else ''
print(R['label'], R['files'], 'files', len(R['sounds']), 'sounds', R['mb'], 'MB'); print('name|sec|lufs|loudest|peak|lead|attack|Hz|bass%|top%|side|bpm key range')
import re
for r in sorted(R['sounds'], key=lambda r: -(r.get('sec') or 0)) if '-s' in sys.argv else R['sounds']:
    if g and g != '-s' and not re.search(g, r['name']): continue
    print(r['name'][:40], *[r.get(k, '') for k in ('sec', 'lufs', 'loudest', 'peak', 'lead_ms', 'attack_ms', 'hz', 'bass', 'top', 'side', 'bpm', 'key', 'range')], r.get('err', '') or ('SILENT' if r.get('silent') else ''))
