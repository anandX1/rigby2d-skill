"""Ranks Engine games by reach, returning players (age-adjusted) and holding their audience. Data: 30 days to 23 Dec 2026, official Insights API answers saved by study D."""
import json,statistics as st,datetime as dt,collections,os
H=os.path.dirname(os.path.abspath(__file__));A=os.path.join(H,'../../../../studio/library/maths/atlas/data/')
d=json.load(open(os.path.join(H,'../../category-dec25/cache-look/details.json'),encoding='utf8'));T=dt.date(2026,12,23)
def keys(n):
    o=json.load(open(A+n,encoding='utf8'))
    if isinstance(o,dict):return set(o)
    return {next((str(x[c]) for c in('key','k','game','id') if c in x),'') if isinstance(x,dict) else str(x) for x in o}
have=keys('tables.json')|keys('exact.json')
R=[]
for k,g in d.items():
    if not g or not g.get('facts') or not g.get('tot') or not g['facts'].get('released'):continue
    f,t=g['facts'],g['tot'];p=t['players'];days=[x for x in g['days'] if x['players']];age=(T-dt.date.fromisoformat(f['released'][:10])).days
    if p<1000 or age<21 or len(days)<20:continue
    pl=[x['players'] for x in days];R.append(dict(k=k,p=p,age=age,rtp=f.get('rtp') or 0,mx=f.get('maxWin'),dpp=sum(pl)/p,bpp=t['bets']/p,ab=t['turnoverUsd']/max(1,t['bets']),hold=st.mean(pl[-8:-1])/st.mean(pl[:7])))
R.sort(key=lambda r:r['age'])
for i,r in enumerate(R):
    w=R[max(0,i-40):i+41];r['adj']=r['dpp']/st.median(x['dpp'] for x in w);r['badj']=r['bpp']/st.median(x['bpp'] for x in w)
top=collections.Counter(r['k'].split('/')[0] for r in R if r['p']>=12000)
S=sorted([r for r in R if r['p']>=8000 and r['adj']>=1.2],key=lambda r:-(r['p']**.5)*r['adj']*min(1.3,max(.5,r['hold'])))
print(len(R),'games,',len(S),'pass')
print('game | players30 | age | days/player adj | bets/player adj | avg bet | last7/first7 | rtp | max | studio games over 12K | table')
for r in S[:40]:print(f"{r['k']:44}|{r['p']:7}|{r['age']:4}|{r['adj']:.2f}|{r['badj']:.1f}|${r['ab']:.2f}|{r['hold']:.2f}|{r['rtp']*100:.1f}|{r['mx']}|{top[r['k'].split('/')[0]]}|{'Y' if r['k'] in have else '-'}")
json.dump(S,open(os.path.join(H,'../proven-ranking.json'),'w'),indent=0)
