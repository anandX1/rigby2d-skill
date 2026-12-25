"""Step 9. The same type results with and without unfair advantages. All studios, name tags by hand (names_test + tagtop), weights undo the sampling."""
import json,re,collections as C
import numpy as np
from sample import FL
Q={}
for l in open('../cache/scored.jsonl',encoding='utf8'):
    x=json.loads(l);Q[x['k']]=x
D={}
for l in open('../cache/details.jsonl',encoding='utf8'):
    x=json.loads(l);D[x['k']]=(x.get('facts') or {}).get('rtp')
NM=dict(M='meme/modern life',K='stoner',A='flirty',C='crime',H='horror',F='myth',W='fantasy',Z='animals',D='food/candy',S='sci-fi',J='job',P='sport',X='holiday',E='western',I='asian',T='sea',N='number/table',O='other');NM['$']='money'
H={}
for f in ('tag1','tag2','tag3','tag4','tag5','tag6','tagtop'):
    for a,t in re.findall(r'(\d+):(\S+)',open(f'../cache/{f}.txt',encoding='utf8').read()):H[int(a)]=t
R=[]
for s in json.load(open('../cache/sample.json',encoding='utf8'))+json.load(open('../cache/sample_top.json',encoding='utf8')):
    x=dict(Q[s['k']],w=s['w'],tg=H.get(s['id'],'U'));r=D.get(s['k']);bp=x['b']/max(x['p'],1);ab=x['t']/max(x['b'],1)
    x['adv']=x['s'] in FL;x['rtp']=r;x['spec']=bool(r and r<2 and (r>.968 or r<.955));x['odd']=x['p']>=200 and (bp>1340 or (bp>700 and ab<.10));x['big']=x['now']<=25;R.append(x)
SETS=[('everything',lambda x:True),('no creator studios',lambda x:not x['adv']),('+ no special RTP, no odd betting',lambda x:not(x['adv'] or x['spec'] or x['odd'])),('+ no top-25 studios',lambda x:not(x['adv'] or x['spec'] or x['odd'] or x['big'])),('small at release only',lambda x:x['srank']>50 and not(x['adv'] or x['spec'] or x['odd']))]
if __name__=='__main__':
    print('flagged (raw rows): creator',sum(x['adv'] for x in R),'special RTP',sum(x['spec'] for x in R),'odd betting',sum(x['odd'] for x in R),'top25 now',sum(x['big'] for x in R))
    # share of the platform's players held by each group, all games
    T=sum(x['p'] for x in Q.values());print('creator studios hold %.1f%% of player totals'%(100*sum(x['p'] for x in Q.values() if x['s'] in FL)/T),'top-25-now studios %.1f%%'%(100*sum(x['p'] for x in Q.values() if x['now']<=25)/T))
    print('type'.ljust(18),' | '.join(n[:24].ljust(24) for n,_ in SETS))
    for k in NM:
        o=[]
        for n,f in SETS:
            l=[x for x in R if f(x) and k in x['tg']];W=sum(x['w'] for x in l);o.append(f"n{len(l):4} hit{100*sum(x['w']*(x['reach']>=90) for x in l)/W:5.1f}% pct{sum(x['w']*x['reach'] for x in l)/W:4.0f}".ljust(24))
        print(NM[k].ljust(18),' | '.join(o))
