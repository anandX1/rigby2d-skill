"""Critic 1. The surviving rows of 9-failure-rates.csv again, with steady players (middle day of days 15-30) instead of 1,000 in a month. Untied, released 1 Oct-23 Nov."""
import pickle,re,math,collections as C,numpy as np,json
S='C:/Users/hp/AppData/Local/Temp/claude/s/153534786327/scratchpad/data/'
R,T,PUSH=pickle.load(open(S+'odds.pkl','rb'));A,fr=pickle.load(open(S+'steady.pkl','rb'));F=pickle.load(open(S+'feat.pkl','rb'));g,rel=pickle.load(open(S+'all.pkl','rb'));ix={k:i for i,k in enumerate(F['key'])}
val=lambda k,c:F[c][ix[k]] if k in ix and c in F else None
def num(x):
    try:x=float(x);return x if x==x else None
    except Exception:return None
Q=[]
for r in R:
    k=r['k']
    if k in A and k in ix and '2026-10-01'<=r['d']<='2026-11-23' and r['s'] not in T and r['s'] not in PUSH:
        n=g[k][0].lower();Q.append(dict(k=k,s=r['s'],m=r['d'][:7],w=1. if r['a']>=1000 else fr[r['d'][:7]],a=r['a'],y=A[k][0],th=str(val(k,'theme') or ''),mw=num(val(k,'max_win')),sd=num(val(k,'sd')),rtp=num(val(k,'rtp')),n0=math.log1p(r['n0']),b=math.log1p(r['best']),n=n))
print('games',len(Q),'studios',len({q['s'] for q in Q}),'themes',C.Counter(q['th'] for q in Q).most_common(12),'rtp example',Q[0]['rtp'])
rt=lambda q:q['rtp']*100 if q['rtp'] and q['rtp']<2 else q['rtp']
ROW={'top win under 5,000x':lambda q:q['mw'] is not None and q['mw']<5000,'top win 50,000x+':lambda q:q['mw'] is not None and q['mw']>=50000,'swing under 8':lambda q:q['sd'] is not None and q['sd']<8,'swing 30-45':lambda q:q['sd'] is not None and 30<=q['sd']<45,'return 96.7-96.8':lambda q:rt(q) and 96.65<=rt(q)<=96.85,'horror':lambda q:'horror' in q['th'].lower(),'sport':lambda q:'sport' in q['th'].lower(),'meme':lambda q:'meme' in q['th'].lower(),'flirty':lambda q:'flirt' in q['th'].lower(),'myth':lambda q:'myth' in q['th'].lower(),'not reels, by name':lambda q:bool(re.search(r'plinko|keno|\bdice\b|\bmines?\b|limbo|crash|blackjack|poker|roulette|baccarat|hi-?lo|bingo|scratch',q['n']))}
def fit(q,f,t,ctl):
    X=np.array([[1.,float(f(x)),float(x['m']=='2026-11')]+([x['n0'],x['b']] if ctl else []) for x in q]);y=np.array([float(x['y']>=t) for x in q]);w=np.array([x['w'] for x in q]);XtW=X.T*w;H=np.linalg.inv(XtW@X+1e-9*np.eye(X.shape[1]));b=H@(XtW@y);e=(y-X@b)*w;G=C.defaultdict(lambda:np.zeros(X.shape[1]))
    for x,z in zip(q,X*e[:,None]):G[x['s']]+=z
    V=H@sum(np.outer(v,v) for v in G.values())@H;return 100*b[1],100*1.96*V[1,1]**.5
for t in(10,50):
    print(f'\nSTEADY {t}+ PLAYERS A DAY (points against all other untied games)');W=sum(q['w'] for q in Q);print('  all:',f"{100*sum(q['w'] for q in Q if q['y']>=t)/W:.1f}%")
    for n,f in ROW.items():
        q=[x for x in Q if f(x)];ww=sum(x['w'] for x in q)
        if len(q)<5:print('  ',n,'too few',len(q));continue
        a,b=fit(Q,f,t,False);c,d=fit(Q,f,t,True);print(f"   {n:22s} games {len(q):4d} reached {sum(x['y']>=t for x in q):3d} weighted {100*sum(x['w'] for x in q if x['y']>=t)/ww:5.1f}% | same month {a:+.1f} ({a-b:+.1f} to {a+b:+.1f}) | + studio record {c:+.1f} ({c-d:+.1f} to {c+d:+.1f})")
E='F:/stake/docs/research/engine-trends/cache/';P=[x for x in json.load(open(E+'actgames.json',encoding='utf8')) if x['hit'] or x['fair']];w=lambda x:bool({'RW','WM'}&set(x['act']))
for lab,f in(('comedy',lambda x:x['tone'] in 'dsf'),('not comedy',lambda x:x['tone'] not in 'dsf'),('horror',lambda x:'H' in x['th'] or x['tone']=='x'),('not horror',lambda x:not('H' in x['th'] or x['tone']=='x'))):
    q=[x for x in P if f(x)];h=[x for x in q if x['hit']];r=[x for x in q if not x['hit']];print('numbered wilds inside',lab,': hits',sum(map(w,h)),'of',len(h),'| random',sum(map(w,r)),'of',len(r))
