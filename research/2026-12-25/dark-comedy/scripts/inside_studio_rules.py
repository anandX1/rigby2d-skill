import csv,random,math,sys
r=list(csv.DictReader(open(sys.argv[1],encoding='utf-8-sig')))
def f(x,k):
    try: return float(x[k])
    except: return None
def rank(v):
    o=sorted(range(len(v)),key=lambda i:v[i]); R=[0]*len(v); i=0
    while i<len(o):
        j=i
        while j+1<len(o) and v[o[j+1]]==v[o[i]]: j+=1
        for q in range(i,j+1): R[o[q]]=(i+j)/2
        i=j+1
    return [a/len(v) for a in R]
def corr(a,b):
    ma=sum(a)/len(a); mb=sum(b)/len(b)
    sa=math.sqrt(sum((x-ma)**2 for x in a)); sb=math.sqrt(sum((y-mb)**2 for y in b))
    return sum((x-ma)*(y-mb) for x,y in zip(a,b))/(sa*sb) if sa and sb else 0
def inside(rows,xk,yk,perm=400):
    d=[(x['studio'],f(x,xk),f(x,yk),f(x,'age_days')) for x in rows]
    d=[t for t in d if None not in t]
    if len(d)<30: return None
    X=rank([t[1] for t in d]); Y=rank([t[2] for t in d]); A=rank([t[3] for t in d])
    g={}
    for i,t in enumerate(d): g.setdefault(t[0],[]).append(i)
    g={k:v for k,v in g.items() if len(v)>=3}; idx=[i for v in g.values() for i in v]
    def dm(Z): return {i:Z[i]-sum(Z[j] for j in v)/len(v) for v in g.values() for i in v}
    x,y,a=dm(X),dm(Y),dm(A)
    b=lambda u:sum(u[i]*a[i] for i in idx)/(sum(a[i]**2 for i in idx) or 1)
    bx,by=b(x),b(y); x={i:x[i]-bx*a[i] for i in idx}; y={i:y[i]-by*a[i] for i in idx}
    c=corr([x[i] for i in idx],[y[i] for i in idx]); rnd=random.Random(1); n=0
    for _ in range(perm):
        z={}
        for v in g.values():
            w=v[:]; rnd.shuffle(w)
            for p,q in zip(v,w): z[p]=x[q]
        if abs(corr([z[i] for i in idx],[y[i] for i in idx]))>=abs(c): n+=1
    return round(c,2),len(idx),len(g),round((n+1)/(perm+1),3)
base=[x for x in r if x['untied']=='1' and x['push_group']!='1' and (f(x,'players_30d') or 0)>=100 and (f(x,'age_days') or 0)>=30]
print('inside-studio links; tuple = link, games, studios, luck')
for xk in ('x_ge10','x_ge50','x_ge100','x_ge1000','x_med_win','x_ret_1_10','x_ret_10_100','x_ret_100_1000','xbuy_beats','buy_beats_pct','sd','max_win','n_modes'):
    al=[x for x in r if (f(x,'players_30d') or 0)>=100 and (f(x,'age_days') or 0)>=30]
    print(xk.ljust(15),'untied: days',inside(base,xk,'days_per_player_30d',200),'bets',inside(base,xk,'bets_per_player',200),'| all: days',inside(al,xk,'days_per_player_30d',200))
