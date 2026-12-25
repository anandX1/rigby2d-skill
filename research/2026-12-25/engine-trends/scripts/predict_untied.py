"""Step 18. The same honest test on untied studios only (audit list removed): learn which name types do well from small-studio games released before 1 Oct 2026, then see whether that predicts Oct-Dec 2026."""
import json,re,math
import numpy as np
from names import norm
from traits_def import T
from flags import ALL as FL
Q=[json.loads(l) for l in open('../cache/scored.jsonl',encoding='utf8')];S=[x for x in Q if x['srank']>50 and x['s'] not in FL]
nm=[norm(x['n']) for x in S];r=np.array([x['reach'] for x in S]);h=(r>=90).astype(float);late=np.array([x['r']>='2026-10-01' for x in S]);s=np.array([x['s'] for x in S])
ks=[t for t in T if T[t] and t not in('xmas','halloween','gates')];X=np.array([[bool(re.search(T[t],n)) for t in ks] for n in nm],float)
tr=~late;te=late
def rank(a):
    o=np.argsort(a,kind='stable');q=np.empty(len(a));q[o]=np.arange(len(a));
    u,i,c=np.unique(a,return_inverse=True,return_counts=True);z=np.bincount(i,q)/c;return z[i]
def sp(a,b):return float(np.corrcoef(rank(a),rank(b))[0,1])
def auc(p,y):q=rank(p)+1;n1=y.sum();n0=len(y)-n1;return float((q[y>0].sum()-n1*(n1+1)/2)/(n1*n0))
print('train',tr.sum(),'test',te.sum())
# A. type level: does the order of types before October match the order after?
lam=25;pre=[];post=[];hp=[];hq=[];N=[]
for j,t in enumerate(ks):
    a=(X[:,j]>0)&tr;b=(X[:,j]>0)&te
    if a.sum()>=15 and b.sum()>=15:
        pre.append((r[a].sum()+lam*r[tr].mean())/(a.sum()+lam));post.append(r[b].mean());hp.append((h[a].sum()+lam*h[tr].mean())/(a.sum()+lam));hq.append(h[b].mean());N.append((t,int(a.sum()),int(b.sum())))
pre,post,hp,hq=map(np.array,(pre,post,hp,hq));rng=np.random.default_rng(1)
def perm(a,b):c=sp(a,b);z=[sp(a,rng.permutation(b)) for _ in range(5000)];return round(c,2),round(float(np.mean(np.array(z)>=c)),4)
print(len(N),'types with 15+ games in both periods; rank correlation of average result before/after',perm(pre,post),'; of hit share',perm(hp,hq))
i=np.argsort(-hp);print('best 8 before by hit share -> after:');
for q in i[:8]:print('  %-14s before n%4d %4.0f%% -> after n%4d %4.0f%% pct %3.0f'%(N[q][0],N[q][1],100*hp[q],N[q][2],100*hq[q],post[q]))
print('worst 8:');
for q in i[-8:]:print('  %-14s before n%4d %4.0f%% -> after n%4d %4.0f%% pct %3.0f'%(N[q][0],N[q][1],100*hp[q],N[q][2],100*hq[q],post[q]))
# B. game level: ridge on all traits
def fit(y,L):
    A=X[tr]-X[tr].mean(0);return np.linalg.solve(A.T@A+L*np.eye(A.shape[1]),A.T@(y[tr]-y[tr].mean()))
for nme,y in(('average result',r),('hit',h)):
    w=fit(y,20);p=X[te]@w;any_=X[te].sum(1)>0
    # studio-level bootstrap for the AUC
    st=s[te];u,ui=np.unique(st,return_inverse=True);B=[]
    for _ in range(200):
        c=rng.multinomial(len(u),np.ones(len(u))/len(u))[ui];ix=np.repeat(np.arange(len(p)),c);B.append(auc(p[ix],h[te][ix]))
    print(f'trained on {nme}: AUC for a hit after October {auc(p,h[te]):.3f} [{np.percentile(B,2.5):.3f}-{np.percentile(B,97.5):.3f}], correlation with result {sp(p,r[te]):.3f}; tagged games {any_.mean()*100:.0f}%')
    o=np.argsort(-p);n=len(o)//10;print('   hit share: best-ranked tenth %.1f%%, middle %.1f%%, worst tenth %.1f%%'%(100*h[te][o[:n]].mean(),100*h[te][o[n:-n]].mean(),100*h[te][o[-n:]].mean()))
    print('   strongest weights',[(ks[a],round(float(w[a]),2)) for a in np.argsort(-w)[:8]],'weakest',[(ks[a],round(float(w[a]),2)) for a in np.argsort(w)[:6]])
