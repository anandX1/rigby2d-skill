"""Step 13. Theme results again with the full audit list of tied studios removed. Studio bootstrap for the cleanest set."""
import numpy as np
from robust import R,NM,SETS
from flags import *
bad=lambda x:x['spec'] or x['odd']
S=[('everything',lambda x:True),('no creator studios',lambda x:x['s'] not in CREATOR),('no creator, no Stake house',lambda x:x['s'] not in TIED and not bad(x)),('also no unexplained push',lambda x:x['s'] not in ALL and not bad(x)),('and small (outside top 50)',lambda x:x['s'] not in ALL and not bad(x) and x['srank']>50)]
rng=np.random.default_rng(3)
def boot(l,f,n=600):
    st={};[st.setdefault(x['s'],[]).append(x) for x in l];a=np.array([[sum(x['w']*f(x) for x in v),sum(x['w'] for x in v)] for v in st.values()])
    i=rng.integers(0,len(a),(n,len(a)));z=a[i].sum(1);q=z[:,0]/z[:,1];return np.percentile(q,[2.5,97.5]),len(a)
if __name__=='__main__':
    print('rows',[(n,sum(f(x) for x in R)) for n,f in S])
    for k in ['']+list(NM):
        o=[]
        for n,f in S:
            l=[x for x in R if f(x) and k in x['tg']];W=sum(x['w'] for x in l) or 1
            o.append(f"{100*sum(x['w']*(x['reach']>=90) for x in l)/W:4.1f}/{sum(x['w']*x['reach'] for x in l)/W:2.0f}")
        c,ns=boot(l,lambda x:x['reach']>=90);d,_=boot(l,lambda x:x['reach'])
        print((NM.get(k) or 'ALL').ljust(17),' '.join(o),f' n{len(l)} studios {ns} hit [{100*c[0]:.1f}-{100*c[1]:.1f}] pct [{d[0]:.0f}-{d[1]:.0f}]')
