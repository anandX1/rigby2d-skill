"""10-MATHS-PROVEN: our own games measured with the same ruler, so a recipe can be checked for overlap. python -X utf8 mp_own.py -> cache/maths/own.json"""
import json,os,sys
import numpy as np
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
from mp_tables import lut,measure,C
G=os.path.join(H,'../../../../games');O={}
S=dict(mr_chuckles=('mr-chuckles/math/publish','base'),butcher_vs_glutton=('gullet/math/publish','base'),missprint=('misprint/stake_upload/math',None),dung_roller=('dung-roller/stake_upload/math',None),dung_roller_2=('dung-roller-2/math/publish',None))
rng=np.random.default_rng(3)
for g,(d,_) in S.items():
    d=os.path.join(G,d);idx=json.load(open(d+'/index.json',encoding='utf8'))['modes'];O[g]={}
    for m in idx:
        x,p=lut(os.path.join(d,m['weights']),m['cost']);q=measure(x,p,m['cost']);q['cost']=m['cost']
        if m['cost']==1:
            cu=np.cumsum(p);w=x[np.minimum(np.searchsorted(cu,rng.random((5000,100)),side='right'),len(x)-1)];b=np.cumsum(w-1,1);q.update(end_up=float((b[:,-1]>1e-9).mean()),see50=float((w>=49.999).any(1).mean()),see10=float((w>=9.999).any(1).mean()))
        O[g][m['name']]=q
        print(f"{g:18} {m['name'][:12]:12} {m['cost']:>5} rtp {q['rtp']*100:.2f} 0:{q['no_win']*100:5.1f} <1:{q['below']*100:5.1f} >1:{q['above']*100:5.2f} med {q['median_win']:.2f} "+' '.join(f"{t}x:{(1/q[f'ge{t}'] if q[f'ge{t}'] else 0):,.0f}" for t in(2,5,10,50,100,1000))+f" sd {q['sd_bet']:.1f} max {q['max']:,.0f} mid {100*sum(q['split'][k] for k in('10-25','25-50','50-100')):.0f}% tail {100*sum(q['split'][k] for k in('100-250','250-1000','1000+')):.0f}%"+(f" end_up {100*q['end_up']:.0f}% see10 {100*q['see10']:.0f} see50 {100*q['see50']:.0f}" if 'end_up' in q else ''))
json.dump(O,open(C+'/own.json','w'),indent=0)
