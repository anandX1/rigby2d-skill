"""Critic 1. Name every untied game that passed 10,000 (or 5,000) with no earlier 10,000 game. Was it carried by one or two days?"""
import pickle,json,collections,statistics as st,csv
S='C:/Users/hp/AppData/Local/Temp/claude/s/153534786327/scratchpad/data/'
g,rel=pickle.load(open(S+'all.pkl','rb'));D=json.load(open(S+'details.json',encoding='utf8'));R,T,PUSH=pickle.load(open(S+'odds.pkl','rb'))
MON=[f'25-{m:02d}' for m in range(5,13)]+[f'26-{m:02d}' for m in range(1,13)]
def ser(k):
    d=D.get(k)
    return {x['date']:(x['players'] or 0) for x in d['days'] if x['date']<='2026-12-23'} if d else {}
un=lambda r:r['s'] not in T and r['s'] not in PUSH
q=sorted([r for r in R if un(r) and '2026-08-01'<=r['d']<='2026-11-23' and r['best']<10000 and r['a']>=10000],key=lambda r:r['d'])
print('untied, no earlier 10k game, passed 10k, released 1 Aug-23 Nov:',len(q))
for r in q:
    k=r['k'];s=ser(k);tr={MON[i]:v for i,v in enumerate(g[k][6]) if v};pk=''
    if s:
        t=sum(s.values());top=sorted(s.values(),reverse=True);pk=f"daily data: top 2 days {100*sum(top[:2])/max(1,t):.0f}% of visits; last 7 days avg {sum(v for d,v in s.items() if d>='2026-12-17')/7:.0f}"
    print(r['d'],k,g[k][0],'| earlier games',r['n0'],'best of them',r['best'],'| all-time',r['a'],tr,f"${g[k][5]/max(1,g[k][4]):.2f} {g[k][4]/max(1,g[k][3]):.0f} bets/player",pk)
# one-day pushes among all young games: share of recent untied 5k+ games that needed one
w=[r for r in R if un(r) and '2026-10-25'<=r['d']<='2026-12-10' and r['a']>=5000]
c=0;tot=0
print('--- untied games released 25 Oct-10 Dec with 5,000+ players (daily data covers their life or most of it)')
for r in sorted(w,key=lambda r:-r['a']):
    s=ser(r['k'])
    if not s:continue
    tot+=1;t=sum(s.values());top=max(s.values());two=sum(sorted(s.values(),reverse=True)[:2])/t
    c+=two>=.5
    print(r['k'],r['d'],r['a'],'earlier best',r['best'],f'top 2 days {100*two:.0f}% of visits, biggest day {top}, last 7 days avg',round(sum(v for d,v in s.items() if d>='2026-12-17')/7))
print('two days carry half or more of all visits:',c,'of',tot)
# LK7 on 26 Nov and the platform that day
al=[ser(k) for k in D if k in g and rel[k]<'2026-11-01'];d0='2026-11-25';d1='2026-11-26'
ra=[s[d1]/s[d0] for s in al if s.get(d0,0)>=100 and d1 in s];print('platform 25->26 Nov, games out before Nov, median change',round(st.median(ra),2),'n',len(ra))
for k in D:
    if k.startswith('lk7/') and k in g:
        s=ser(k)
        if s.get(d0,0)>=20:print('  ',k,'25 Nov',s.get(d0),'26 Nov',s.get(d1),'27 Nov',s.get('2026-11-27'))
