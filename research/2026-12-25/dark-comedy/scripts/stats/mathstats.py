"""Small transparent tools: fixed-effect removal, clustered errors, FDR, bootstrap."""
import numpy as np,pandas as pd
def demean(X,groups,it=40,tol=1e-7):
    """Take group averages out of every column (alternating when there are several groupings)."""
    X=np.asarray(X,float).copy()
    if X.ndim==1:X=X[:,None]
    G=[pd.factorize(np.asarray(g))[0] for g in groups];N=[np.bincount(g).astype(float) for g in G]
    for _ in range(it if len(G)>1 else 1):
        old=X.copy()
        for g,n in zip(G,N):
            for j in range(X.shape[1]):X[:,j]-=(np.bincount(g,X[:,j],len(n))/n)[g]
        if len(G)==1 or np.abs(X-old).max()<tol:break
    return X
def ols(y,X,cl,groups=()):
    """OLS of y on X after removing group averages; errors clustered on cl. Returns beta, se, dof clusters."""
    y=np.asarray(y,float);X=np.asarray(X,float);X=X[:,None] if X.ndim==1 else X
    if groups:Z=demean(np.c_[y,X],groups);y,X=Z[:,0],Z[:,1:]
    else:X=np.c_[X,np.ones(len(y))]
    A=np.linalg.pinv(X.T@X);b=A@X.T@y;e=y-X@b;c=pd.factorize(np.asarray(cl))[0];k=c.max()+1
    S=np.zeros((k,X.shape[1]))
    for j in range(X.shape[1]):S[:,j]=np.bincount(c,X[:,j]*e,k)
    V=A@(S.T@S)@A*(k/max(1,k-1))*((len(y)-1)/max(1,len(y)-X.shape[1]));return b,np.sqrt(np.diag(V)),k,e
def pval(t,k):
    from scipy.stats import t as T
    return float(2*T.sf(abs(t),max(2,k-1)))
def bh(p):
    p=np.asarray(p,float);o=np.full(len(p),np.nan);i=np.where(~np.isnan(p))[0];s=i[np.argsort(p[i])];m=len(s)
    q=np.minimum.accumulate((p[s]*m/np.arange(1,m+1))[::-1])[::-1];o[s]=np.minimum(q,1);return o
def boot_ci(v,f=np.median,n=2000,seed=1,cl=None):
    r=np.random.default_rng(seed);v=np.asarray(v,float)
    if cl is None:return np.percentile([f(v[r.integers(0,len(v),len(v))]) for _ in range(n)],[2.5,97.5])
    g=[v[np.asarray(cl)==c] for c in pd.unique(np.asarray(cl))];return np.percentile([f(np.concatenate([g[i] for i in r.integers(0,len(g),len(g))])) for _ in range(n)],[2.5,97.5])
