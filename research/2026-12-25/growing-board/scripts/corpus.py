"""Union of every description, tagline, facts and 30-day series already cached in the repo. No network. Writes cache/corpus.json"""
import json,os,glob
R='F:/stake/';C=R+'docs/research/category-dec25/';O={}
def add(k,name=None,studio=None,desc=None,tag=None,rel=None,facts=None,s30=None,tot30=None,to=None,totall=None,sall=None,modes=None,image=None):
    e=O.setdefault(k,{})
    for f,v in dict(name=name,studio=studio,desc=desc,tag=tag,rel=rel,facts=facts,tot30=tot30,s30=s30,to=to,totall=totall,sall=sall,modes=modes).items():
        if v and (not e.get(f) or (f in('desc',) and len(v)>len(e[f]))):e[f]=v
def api(d,rng):
    if not isinstance(d,dict) or 'team' not in d or 'game' not in d:return
    k=d['team']['slug']+'/'+d['game']['slug'];p=d.get('profile') or {};f=d.get('facts') or {}
    a=dict(name=d['game']['name'],studio=d['team']['name'],desc=p.get('description'),tag=p.get('tagline'),rel=f.get('released'),facts=f)
    if rng=='30d':a.update(s30=d.get('series'),tot30=d.get('totals'),to=d.get('to'))
    if rng=='all':a.update(sall=d.get('series'),totall=d.get('totals'))
    add(k,**a)
for f in glob.glob(C+'cache/g_*.json'):
    try:api(json.load(open(f,encoding='utf8')),'30d' if f.endswith('_30d.json') else 'all')
    except Exception as e:print(f,e)
n=len(O)
for f in glob.glob(C+'cache-studios/games*'):
    try:api(json.load(open(f,encoding='utf8')),'all' if 'range%3Dall' in f else '30d')
    except Exception as e:pass
for f in glob.glob(R+'docs/research/dark-comedy/cache/census/d_*.json')+glob.glob(R+'docs/research/dark-comedy/cache/*/g_*.json'):
    try:d=json.load(open(f,encoding='utf8'));api(d,'30d' if d.get('from','')>='2026-11' else 'all')
    except Exception as e:pass
D=json.load(open(C+'cache-look/details.json',encoding='utf8'))
for k,v in D.items():
    if v:add(k,desc=v.get('desc'),tag=v.get('tag'),rel=(v.get('facts') or {}).get('released'),facts=v.get('facts'),s30=v.get('days'),tot30=v.get('tot'))
P=json.load(open(R+'studio/library/ideas/data/profiles.json',encoding='utf8'))
for k,v in P.items():
    p=v.get('profile') or {};add(k,desc=p.get('description'),tag=p.get('tagline'))
for x in json.load(open(C+'cache-look/directory.json',encoding='utf8'))['games']:
    add(x['team']['slug']+'/'+x['game']['slug'],name=x['game']['name'],studio=x['team']['name'],rel=x.get('released'))
json.dump(O,open(R+'docs/research/growing-board/cache/corpus.json','w',encoding='utf8'),ensure_ascii=False)
print(len(O),'games',sum(1 for v in O.values() if v.get('desc')),'desc',sum(1 for v in O.values() if v.get('tag')),'tag',sum(1 for v in O.values() if v.get('s30')),'s30')
