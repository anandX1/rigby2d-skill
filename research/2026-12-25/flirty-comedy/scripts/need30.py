import json,os,sys
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
from classes import K,M
R=os.path.join(H,'../../');det=json.load(open(R+'category-dec25/cache-look/details.json',encoding='utf8'))
n=[k for k in K if K[k]!='X' and (M[k].get('p_30d') or 0)>=300 and (k not in det or not det[k])]
n.sort(key=lambda k:-(M[k].get('p_30d') or 0))
json.dump(n,open(os.path.join(H,'../cache/need30.json'),'w'));print(len(n),[ (k,M[k]['p_30d'],M[k]['released'][5:]) for k in n[:12]])
