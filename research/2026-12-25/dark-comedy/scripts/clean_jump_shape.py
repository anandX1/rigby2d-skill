"""Do the sudden jumps end on the same day after the start? If yes, they are a timed offer. python -X utf8 clean_jump_shape.py"""
from clean_steady2 import *
from clean_fetch import cached,run
d0=dt.date(2026,11,24)
def jumps(q=5,m=300,last=30):
    out=[]
    for k,(nm,p,t) in D.items():
        x=P.get(k)
        if not x or not x.get('released'):continue
        r=dt.date.fromisoformat(x['released'])
        for i in range(5,last):
            if (d0+dt.timedelta(i)-r).days<5:continue
            b=st.median(t[max(0,i-7):i])
            if t[i]>=m and t[i]/max(b,1)>=q and t[i]>2*t[i-1]:out.append((i,nm,k,t,b));break
    return sorted(out)
if __name__=='__main__':
    tot=[sum(v[2][i] for v in D.values()) for i in range(30)]
    J=[z for z in jumps() if z[0]<=17];print('jumps of 5x or more to 300+ players, 29 Nov to 11 Dec',len(J))
    print('day after start: middle change against the day before, platform swing removed')
    for j in range(1,13):
        v=[(t[i+j]/tot[i+j])/(max(t[i+j-1],1)/tot[i+j-1]) for i,_,_,t,_ in J if i+j<30]
        print('  day',j+1,'%.2f'%st.median(v),'| fell by 30%+',sum(a<.7 for a in v),'of',len(v))
    for i,nm,k,t,b in J:
        a=st.mean(t[i+5:i+8]);print(str(d0+dt.timedelta(i))[5:],nm[:22],k.split('/')[0][:18],'rel',P[k]['released'][5:],'before',round(b),'| days 1-8',t[i:i+8],'| 9-11',t[i+8:i+11],'step %.2f'%(t[i+8]/a if a else 0),grp(k,P[k]))
    K=[z for z in J if z[3][z[0]]>=3000][:12];run([f'games/{z[2]}?range=30d' for z in K],45)
    for i,nm,k,t,b in K:
        d=cached(f'games/{k}?range=30d') or cached(f'games/{k}?range=90d') or {};s=None
        for n,v in d.items():
            if isinstance(v,list) and v and isinstance(v[0],dict) and any('layer' in a for a in v[0]):s=v;break
        if s is None:print(nm,'keys',list(d)[:12]);continue
        print(nm,[(str(a.get('date') or a.get('day') or a.get('t'))[5:10],a.get('players'),round((a.get('bets') or 0)/max(a.get('players') or 1,1)),round((a.get('turnoverUsd') or 0)/max(a.get('bets') or 1,1),2)) for a in s][max(0,i-3):i+10])
