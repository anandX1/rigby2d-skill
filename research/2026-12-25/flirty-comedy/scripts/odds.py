"""Flirty classes with and without tied studios. Strength of a studio = the best all-time player count among its EARLIER games (tiny <1,000 or no earlier game, small <10,000). Controls = every other untied game of the same release month and same strength."""
import sys,os,random,collections,statistics as st,math,bisect
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
from classes import K,M
from ties import TIED,PUSH
T=lambda k:k.split('/')[0]
by=collections.defaultdict(list)
for k,m in M.items():
    if m.get('p') is not None and m.get('released'):by[T(k)].append((m['released'],m['p'],k))
prior={}
for s,l in by.items():
    l.sort();best=-1
    i=0
    while i<len(l):
        j=i
        while j<len(l) and l[j][0]==l[i][0]:prior[l[j][2]]=best;j+=1
        best=max([best]+[x[1] for x in l[i:j]]);i=j
def strength(k):p=prior[k];return 'tiny' if p<1000 else 'small' if p<10000 else 'big'
ALL=[k for k in prior if M[k].get('pct') is not None]
UN=[k for k in ALL if T(k) not in TIED and T(k) not in PUSH]
C=collections.defaultdict(list)
for k in UN:
    if K.get(k,'X')=='X':C[(M[k]['g'],strength(k))].append(k)
def wil(x,n):
    if not n:return (0,0)
    p=x/n;z=1.96;d=1+z*z/n;c=(p+z*z/2/n)/d;h=z*math.sqrt(p*(1-p)/n+z*z/4/n/n)/d;return max(0,c-h),c+h
F=[('300+',lambda k:M[k]['p']>=300),('1K+',lambda k:M[k]['p']>=1000),('3K+',lambda k:M[k]['p']>=3000),('10K+',lambda k:M[k]['p']>=10000),('top tenth of month',lambda k:M[k]['pct']>=90),('bottom half of month',lambda k:M[k]['pct']<50)]
def line(nm,ks,ctrl=True):
    n=len(ks)
    if not n:print(nm,'n=0');return
    s=f"{nm} | n={n} | studios={len({T(k) for k in ks})} | median players {st.median(M[k]['p'] for k in ks):.0f} | mean rank in month {st.mean(M[k]['pct'] for k in ks):.0f}"
    for f,g in F:
        o=sum(map(g,ks));e=''
        if ctrl:
            q=[C[(M[k]['g'],strength(k))] for k in ks];ex=sum(sum(map(g,c))/len(c) for c in q if c);var=sum((sum(map(g,c))/len(c))*(1-sum(map(g,c))/len(c)) for c in q if c);e=f" exp {ex:.1f} z={(o-ex)/math.sqrt(var) if var>0 else 0:+.1f}"
        lo,hi=wil(o,n);s+=f" | {f} {o} ({100*o/n:.0f}%, {100*lo:.0f}-{100*hi:.0f}){e}"
    print(s)
if __name__=='__main__':
    print('all games',len(ALL),'untied',len(UN),'tied',sum(T(k) in TIED for k in ALL),'push',sum(T(k) in PUSH for k in ALL))
    line('ALL untied',UN,0);line('ALL untied small+tiny',[k for k in UN if strength(k)!='big'],0);line('ALL untied tiny',[k for k in UN if strength(k)=='tiny'],0)
    line('ALL tied',[k for k in ALL if T(k) in TIED],0)
    for c,nm in(('A','A love/dating comedy'),('V','V vanity'),('AV','A+V = flirty comedy'),('D','D romance no joke'),('B','B sexy character'),('C','C crude title'),('AVDBC','everything flirty')):
        ks=[k for k in ALL if K.get(k,'X') in c]
        print('\n##',nm);line(' with tied',ks,0);line(' tied only',[k for k in ks if T(k) in TIED],0);u=[k for k in ks if T(k) not in TIED and T(k) not in PUSH];line(' untied',u);line(' untied, small or tiny studio',[k for k in u if strength(k)!='big']);line(' untied, tiny studio',[k for k in u if strength(k)=='tiny'])
    print('\n## top lists by 30-day players')
    R=sorted(ALL,key=lambda k:-(M[k].get('p_30d') or 0))
    for n in(200,500,1000,2000):
        x=[(i+1,k) for i,k in enumerate(R[:n]) if K.get(k,'X')!='X'];print(n,'flirty',len(x),'tied',sum(T(k) in TIED for _,k in x),'| tied share of all',sum(T(k) in TIED for k in R[:n]));
        if n<=500:
            for i,k in x:print('   #',i,K[k],k,M[k]['p_30d'],M[k]['released'],'TIED' if T(k) in TIED else strength(k))
