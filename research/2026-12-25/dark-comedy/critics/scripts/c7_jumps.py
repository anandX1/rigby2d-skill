"""Critic 1. Sudden one-day jumps in daily players: who got one, when, and how fast it ended."""
import pickle,json,collections,statistics as st,datetime as dt
S='C:/Users/hp/AppData/Local/Temp/claude/s/153534786327/scratchpad/data/'
g,rel=pickle.load(open(S+'all.pkl','rb'));D=json.load(open(S+'details.json',encoding='utf8'));R,T,PUSH=pickle.load(open(S+'odds.pkl','rb'))
def ser(k):
    d=D.get(k)
    if not d:return {}
    return {x['date']:(x['players'] or 0,x['bets'] or 0,x['turnoverUsd'] or 0) for x in d['days'] if x['date']<='2026-12-23'}
print('games with daily data',sum(bool(ser(k)) for k in D))
s=ser('vandal/hard-hat-havoc');print('HARD HAT HAVOC day: players, bets per player, average bet')
print(' '.join(f"{d[5:]}:{p}/{b/max(1,p):.0f}/${u/max(1,b):.2f}" for d,(p,b,u) in sorted(s.items()) if p))
t=sum(v[0] for v in s.values());print('share of all daily visits on 1-2 Dec',round((s['2026-12-01'][0]+s['2026-12-02'][0])/t,3),'1-8 Dec',round(sum(v[0] for d,v in s.items() if '2026-12-01'<=d<='2026-12-08')/t,3),'last 7 days average',round(sum(v[0] for d,v in s.items() if d>='2026-12-17')/7,1))
J=[]
for k in D:
    if k not in g:continue
    s=ser(k);ds=sorted(s)
    for i,d in enumerate(ds):
        if d<=rel[k] or i<4 or s[d][0]<800:continue
        if (dt.date.fromisoformat(d)-dt.date.fromisoformat(rel[k])).days<4:continue
        b=st.median([s[x][0] for x in ds[max(0,i-5):i]])
        if s[d][0]>=5*max(b,1):J.append((d,k,b,s[d][0],s[d][0]/max(b,1),[s[x][0] for x in ds[i:i+12]],s[d][1]/s[d][0],s[d][2]/max(1,s[d][1])))
J.sort();first={}
for j in J:first.setdefault(j[1],j)
print('games with a 5x+ one-day jump to 800+ players, 4+ days after release:',len(first))
for d,k,b,p,x,nx,bp,ab in sorted(first.values()):
    tag='TIED' if g[k][1] in T else 'push group' if g[k][1] in PUSH else 'untied'
    print(d[5:],k,'rel',rel[k][2:],tag,f'before {b:.0f} -> {p} (x{x:.0f})','next days',nx[1:],f'bets/player {bp:.0f} avg ${ab:.2f}')
