import json,sys,os
H=os.path.dirname(os.path.abspath(__file__));sys.argv=['x','all','0'];sys.path.insert(0,H)
import fetch
W=os.path.join(H,'../cache/')
C=json.load(open(W+'cands.json'));M=json.load(open(W+'master.json',encoding='utf8'));O={}
for k in C:
    p=fetch.cached(k,'all')
    if not p:continue
    try:x=json.load(open(p,encoding='utf8'))
    except Exception as e:print('bad',p);continue
    if not x or x.get('_404'):continue
    pr=x.get('profile') or {}
    O[k]=dict(name=M[k]['name'],tag=pr.get('tagline'),desc=pr.get('description'),facts=x.get('facts'),series=[(s['date'],s['players']) for s in x.get('series') or []])
json.dump(O,open(W+'cand_details.json','w',encoding='utf8'),ensure_ascii=False)
print(len(O),sum(bool(v['desc'] or v['tag']) for v in O.values()))
