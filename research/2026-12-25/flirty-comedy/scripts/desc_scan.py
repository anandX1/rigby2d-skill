"""Collect every description cached by any study so far; print games whose description talks about dating, romance, seduction or vanity."""
import json,glob,os,re
H=os.path.dirname(os.path.abspath(__file__));R=os.path.join(H,'../../')
out=os.path.join(H,'../cache/desc.json')
X={}
fs=glob.glob(R+'dark-comedy/cache/census/d_*.json')+glob.glob(R+'category-dec25/cache/g_*_all.json')+glob.glob(R+'category-dec25/cache-studios/games*.json')+glob.glob(R+'flirty-comedy/cache/a_*.json')
import sys
for f in fs:
    try:x=json.load(open(f,encoding='utf8'))
    except Exception:continue
    if not isinstance(x,dict) or not x.get('game'):continue
    p=x.get('profile') or {};k=x['team']['slug']+'/'+x['game']['slug']
    X[k]=dict(name=x['game']['name'].strip(),tag=p.get('tagline'),desc=p.get('description'),facts=x.get('facts'),f=os.path.relpath(f,R),fr=x.get('from'))
json.dump(X,open(out,'w',encoding='utf8'),ensure_ascii=False)
print(len(X),sum(bool(v['desc']) for v in X.values()))
