"""10-MATHS-PROVEN: games that share the very same maths (same official RTP, spread and biggest win to 9 digits) but not the same name. If maths decided success, twins would do equally well.
Reads official Insights answers already saved by the other studies. python -X utf8 mp_twins.py"""
import json,os,glob,collections,re
H=os.path.dirname(os.path.abspath(__file__));O={}
d=json.load(open(os.path.join(H,'../../category-dec25/cache-look/details.json'),encoding='utf8'))
for k,g in d.items():
    if g and g.get('facts') and g.get('tot'):O[k]=dict(f=g['facts'],p30=g['tot']['players'],b30=g['tot']['bets'],days=g['days'])
for f in glob.glob(os.path.join(H,'../cache/census/d_*.json')):
    try:g=json.load(open(f,encoding='utf8'))
    except Exception:continue
    k=os.path.basename(f)[2:-5].replace('__','/')
    if not isinstance(g,dict):continue
    t=g.get('tot') or g.get('totals');fa=g.get('facts')
    if fa and t and k not in O:O[k]=dict(f=fa,p30=t['players'],b30=t['bets'],days=g.get('days') or g.get('series') or [],src='census')
G=collections.defaultdict(list)
for k,g in O.items():
    f=g['f']
    if f.get('standardDeviation') and f.get('rtp'):G[(round(f['rtp'],7),round(f['standardDeviation'],6),f.get('maxWin'))].append(k)
T=[(k,v) for k,v in G.items() if len(v)>1]
print(len(O),'games with facts,',len(T),'groups of twins,',sum(len(v) for _,v in T),'games')
R=[]
for k,v in sorted(T,key=lambda t:-max(O[x]['p30'] for x in t[1])):
    v.sort(key=lambda x:-O[x]['p30']);R.append(dict(rtp=k[0],sd=k[1],max=k[2],games=[dict(id=x,players=O[x]['p30'],bets=O[x]['b30'],released=O[x]['f'].get('released'),src=O[x].get('src','30d')) for x in v]))
    print(f"rtp {k[0]*100:.2f} sd {k[1]:.2f} max {k[2]}: "+' | '.join(f"{x} {O[x]['p30']:,}p {O[x]['b30']/max(1,O[x]['p30']):.0f}b/p {O[x]['f'].get('released')} {O[x].get('src','')}" for x in v))
json.dump(R,open(os.path.join(H,'../cache/maths/twins.json'),'w'),indent=0)
