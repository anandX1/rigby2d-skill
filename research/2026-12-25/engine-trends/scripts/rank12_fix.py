"""Step 30. rank12.py (type table and prediction tests) again, on the score without the release-week flaw. Writes rank12_fix.json."""
import json,robust
for l in open('../cache/scored_fix.jsonl',encoding='utf8'):
    x=json.loads(l)
    if x['k'] in robust.Q:robust.Q[x['k']].update(reach=x['reach'],norm=x['norm'],x=x['x'])
s=open('rank12.py',encoding='utf8').read();assert 'rank12.json' in s
exec(compile(s.replace('rank12.json','rank12_fix.json'),'rank12_fix','exec'))
