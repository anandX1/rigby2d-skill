"""Step 6. Hand tags of names (3,201 games, blind) -> success by type and period, small studios only."""
import json,re,math,collections as C
import numpy as np
H={}
for i in range(1,7):
    for a,t in re.findall(r'(\d+):(\S+)',open(f'../cache/tag{i}.txt',encoding='utf8').read()):H[int(a)]=t
S=json.load(open('../cache/sample.json',encoding='utf8'));print(len(H),'tags; missing',[s['id'] for s in S if s['id'] not in H][:20])
Q={}
for l in open('../cache/scored.jsonl',encoding='utf8'):
    x=json.loads(l);Q[x['k']]=x
NM=dict(M='meme/modern life',K='stoner',A='flirty',C='crime',H='horror',F='myth',W='fantasy',Z='animals',D='food/candy',S='sci-fi',J='job',P='sport',X='holiday',E='western',I='asian',T='sea',N='number/table',O='other',U='unclear');NM['$']='money'
per=lambda r:'25Q4' if r<'2026' else '26Q'+str((int(r[5:7])+2)//3)
R=[]
for s in S:
    x=Q[s['k']];t=H[s['id']];th=[c for c in t if c in NM];at=[c for c in t if c in 'cvaq'];R.append(dict(x,w=s['w'],th=th,at=at,per=per(x['r'])))
json.dump(R,open('../cache/tagged_sample.json','w',encoding='utf8'),ensure_ascii=False)
if __name__=='__main__':
    rng=np.random.default_rng(5)
    st=np.array([r['s'] for r in R]);u,ui=np.unique(st,return_inverse=True)
    hit=np.array([r['reach']>=90 for r in R],float);pc=np.array([r['reach'] for r in R]);w=np.array([r['w'] for r in R]);pr=np.array([r['per'] for r in R])
    B=rng.multinomial(len(u),np.ones(len(u))/len(u),size=600)[:,ui]*w   # studio-level bootstrap
    def row(nm,m):
        n=m.sum()
        if n<8:return None
        h=np.sum(hit*w*m)/np.sum(w*m);bh=(B*(hit*m)).sum(1)/np.maximum((B*m).sum(1),1e-9);mp=np.sum(pc*w*m)/np.sum(w*m);bp=(B*(pc*m)).sum(1)/np.maximum((B*m).sum(1),1e-9)
        z=(mp-50)/bp.std();return nm,int(n),round(np.sum(w*m)),len(set(st[m])),h*100,*np.percentile(bh,[2.5,97.5])*100,mp,*np.percentile(bp,[2.5,97.5]),z
    def show(rows):
        for r in sorted([r for r in rows if r],key=lambda r:-r[7]):print('%-34s n%5d N%6d st%5d hit %5.1f%% [%4.1f-%5.1f] pct %5.1f [%4.1f-%4.1f] z%5.1f'%r)
    first={k:np.array([k in r['th'] for r in R]) for k in NM};at={k:np.array([k in r['at'] for r in R]) for k in 'cvaq'}
    print('\nALL PERIODS (any theme letter)');show([row(NM[k],first[k]) for k in NM]+[row('tone: silly/pun name',at['c']),row('versus',at['v']),row('physical act in name',at['a']),row('sequel',at['q']),row('all',np.ones(len(R),bool))])
    print('\nTHEME x SILLY TONE');show([row(NM[k]+' + silly',first[k]&at['c']) for k in NM]+[row(NM[k]+' + straight',first[k]&~at['c']) for k in NM])
    for p in sorted(set(pr)):
        print('\n',p);show([row(NM[k],first[k]&(pr==p)) for k in NM]+[row('silly',at['c']&(pr==p)),row('versus',at['v']&(pr==p)),row('physical',at['a']&(pr==p)),row('sequel',at['q']&(pr==p))])
