"""Critic 1. ENGINE-TRENDS claim: numbered wilds are in 112 of 206 small-studio hits against 36 of 131 random games.
Checks: text length, my own code-made tag (no person, no results), studio record and settings, one vote per studio, same studio, absolute player lines."""
import json,re,collections as C,statistics as st,csv,math,pickle,numpy as np
E='F:/stake/docs/research/engine-trends/cache/';S='C:/Users/hp/AppData/Local/Temp/claude/s/153534786327/scratchpad/data/'
A=json.load(open(E+'actgames.json',encoding='utf8'));D={};F={}
for l in open(E+'details.jsonl',encoding='utf8'):
    a=json.loads(l);p=a.get('prof') or {};t=((p.get('tagline') or '')+'. '+(p.get('description') or '')).strip('. ')
    F[a['k']]=a.get('facts') or {}
    if t:D[a['k']]=t
Q={r['key']:r for r in csv.DictReader(open(S+'trends-scored.csv',encoding='utf-8-sig'))}
NUM=r'(multipl|×\s?\d|\bx\s?\d|\d\s?[x×]\b)'
def mine(t):
    """a sentence that puts a number on a wild: 'multiplier wild', 'wilds carry x2 to x100'..."""
    for s in re.split(r'(?<=[.!?•\n])\s+',t):
        for m in re.finditer(r'\bwilds?\b',s,re.I):
            if re.search(NUM,s[max(0,m.start()-45):m.end()+70],re.I):return True
    return False
mo=lambda r:'early' if r<'2026-10' else r[:7]
P=[x for x in A if x['hit'] or x['fair']]
for x in A:
    t=D[x['k']];r=Q.get(x['k'],{});x['m']=mo(x['r']);x['w']=bool({'RW','WM'}&set(x['act']));x['c']=mine(t);x['L']=math.log(len(t));x['n0']=math.log1p(float(r.get('earlier_games_of_studio') or 0));sr=r.get('studio_rank_before_release');x['sr']=math.log(float(sr)) if sr else math.log(1500);f=F[x['k']];x['rtp']=(f.get('rtp') or .96)*100;x['mw']=math.log((f.get('maxWin') or 10000));x['sd']=math.log(max(1,(f.get('standardDeviation') or 15)));x['hc']=r.get('hit_corrected')=='1';x['wild']=bool(re.search(r'\bwild',t,re.I));x['mult']=bool(re.search(r'multipl',t,re.I));x['fs']=bool(re.search(r'free ?spin|bonus',t,re.I));x['sc']=bool(re.search(r'scatter',t,re.I))
    x['H']='H' in x['th'] or x['tone']=='x'
def tab(k,q=P,y='hit'):
    h=[x for x in q if x[y]];n=[x for x in q if not x[y]];a=sum(x[k] for x in h);b=sum(x[k] for x in n);return f"{a}/{len(h)} ({100*a/len(h):.0f}%) against {b}/{len(n)} ({100*b/len(n):.0f}%)"
def logit(q,cols,y='hit'):
    ms=sorted({x['m'] for x in q});X=np.array([[1.]+[float(x[c]) for c in cols]+[float(x['m']==m) for m in ms[1:]] for x in q]);Y=np.array([float(x[y]) for x in q]);sd=X.std(0);sd[sd==0]=1;b=np.zeros(X.shape[1])
    for _ in range(25):
        p=1/(1+np.exp(-X@b));H=(X*(p*(1-p))[:,None]).T@X+1e-6*np.eye(X.shape[1]);b=b+np.linalg.solve(H,X.T@(Y-p))
    p=1/(1+np.exp(-X@b));Hi=np.linalg.inv((X*(p*(1-p))[:,None]).T@X+1e-6*np.eye(X.shape[1]));g=C.defaultdict(lambda:np.zeros(X.shape[1]))
    for x,e in zip(q,X*(Y-p)[:,None]):g[x['s']]+=e
    M=sum(np.outer(v,v) for v in g.values());V=Hi@M@Hi;return b,np.sqrt(np.diag(V))
def show(lab,q,cols,y='hit'):
    b,s=logit(q,cols,y);print('  ',lab,'|',' '.join(f"{c}: x{math.exp(b[i+1]):.2f} ({math.exp(b[i+1]-1.96*s[i+1]):.2f}-{math.exp(b[i+1]+1.96*s[i+1]):.2f})" for i,c in enumerate(cols) if c in('w','c','H','L','wild','mult','fs','sc')))
print('REPRODUCED, their hand tag:',tab('w'),'| MY CODE TAG:',tab('c'));ag=sum(x['w']==x['c'] for x in P);print('agreement of the two tags',f'{100*ag/len(P):.0f}%','| both yes',sum(x['w'] and x['c'] for x in P),'theirs only',sum(x['w'] and not x['c'] for x in P),'mine only',sum(x['c'] and not x['w'] for x in P))
for h in(True,False):
    q=[x for x in P if x['hit']==h];print('  ','hits' if h else 'rest','text length',round(st.median(math.exp(x['L']) for x in q)),'| hand tag missed what my code saw',sum(x['c'] and not x['w'] for x in q),'of',sum(x['c'] for x in q),'| tag yes where code sees nothing',sum(x['w'] and not x['c'] for x in q),'of',sum(not x['c'] for x in q))
print('NEUTRAL WORDS (should not differ): free spins or bonus',tab('fs'),'| scatter',tab('sc'),'| any wild',tab('wild'),'| any multiplier',tab('mult'))
L=sorted(x['L'] for x in P);c1,c2=L[len(L)//3],L[2*len(L)//3]
for lab,f in(('short texts',lambda x:x['L']<c1),('middle texts',lambda x:c1<=x['L']<c2),('long texts',lambda x:x['L']>=c2)):print('  ',lab,'hand',tab('w',[x for x in P if f(x)]),'| code',tab('c',[x for x in P if f(x)]))
print('ODDS, months held equal, 95% range over studios')
ctl=['L','n0','sr'];st2=['rtp','mw','sd']
for k in('w','c'):
    show('alone',P,[k]);show('+ text length, earlier games, studio rank',P,[k]+ctl);show('+ return, top prize, swing',P,[k]+ctl+st2);show('+ horror',P,[k,'H']+ctl+st2)
show('any wild + any multiplier + numbered',P,['c','wild','mult']+ctl);W=[x for x in P if x['wild']];print('  only games that have wilds at all: hand',tab('w',W),'| code',tab('c',W))
print('CORRECTED HIT MARK: hand',tab('w',P,'hc'),'| code',tab('c',P,'hc'))
print('SAME STUDIO, all 580 described games: studios with a hit and a non-hit')
g=C.defaultdict(list);[g[x['s']].append(x) for x in A]
for k in('w','c','H'):
    d=[];n=0
    for s,l in g.items():
        h=[x[k] for x in l if x['hit']];r=[x[k] for x in l if not x['hit']]
        if h and r:d.append(st.mean(h)-st.mean(r));n+=len(l)
    se=st.stdev(d)/len(d)**.5;print('  ',k,'studios',len(d),'games',n,f'hits have it more often by {100*st.mean(d):+.0f} points ({100*(st.mean(d)-1.96*se):+.0f} to {100*(st.mean(d)+1.96*se):+.0f})')
rn=np.random.default_rng(5);v=C.defaultdict(list)
for _ in range(300):
    q=[l[rn.integers(len(l))] for l in ([x for x in z if x['hit'] or x['fair']] for z in g.values()) if l]
    for k in('w','c'):
        a=sum(x[k] for x in q if x['hit']);b=sum(x['hit'] for x in q)-a;c=sum(x[k] for x in q if not x['hit']);d=sum(not x['hit'] for x in q)-c;v[k].append((a+.5)*(d+.5)/((b+.5)*(c+.5)))
print('ONE GAME PER STUDIO: odds hand x',round(st.median(v['w']),2),'code x',round(st.median(v['c']),2))
print('FIXED PLAYER LINES (Nov or earlier, hits + random):');O=[x for x in P if x['r']<'2026-12-01']
for t in(1000,3000,5000):
    for x in O:x['y']=x['p']>=t
    print('  ',t,'+ players: hand',tab('w',O,'y'),'| code',tab('c',O,'y'))
AA,fr=pickle.load(open(S+'steady.pkl','rb'));Z=[x for x in A if x['k'] in AA]
for t in(10,30):
    for x in Z:x['y']=AA[x['k']][0]>=t
    if sum(x['y'] for x in Z)>=5:print('   steady',t,'+ a day, all described games with 30 days: hand',tab('w',Z,'y'),'| code',tab('c',Z,'y'),'| horror',tab('H',Z,'y'))
j=[x for x in Z if x['hit'] and AA[x['k']][1]>=.5];print('   described hits with 30 days',sum(x['hit'] for x in Z),'half their visits on two days',len(j))
R=C.Counter();[R.update([(r['hit_top_tenth']=='1',r['key'] in D)]) for r in Q.values() if r['untied_small']=='1'];print('DESCRIPTION EXISTS (untied small, as far as fetched): hits',R[(True,True)],'of',R[(True,True)]+R[(True,False)],'others',R[(False,True)],'of',R[(False,True)]+R[(False,False)])
ft=[k for k in F if Q.get(k,{}).get('untied_small')=='1'];hh=[k for k in ft if Q[k]['hit_top_tenth']=='1'];nn=[k for k in ft if Q[k]['hit_top_tenth']!='1'];print('   among fetched: hits',sum(k in D for k in hh),'of',len(hh),'| others',sum(k in D for k in nn),'of',len(nn))
print('HORROR in the same table:',tab('H'));show('horror alone',P,['H']);show('horror + controls',P,['H']+ctl+st2)
