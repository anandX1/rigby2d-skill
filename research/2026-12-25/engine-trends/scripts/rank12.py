"""Step 22. The 12 candidate types on both kinds of evidence, untied small studios only, and the time test of the ranking."""
import json,re,collections as C
import numpy as np
from names import norm
from traits_def import T
from robust import Q,R as HT
from flags import *
import acttable as AT
BRAND={'playboy'}
S=[x for x in Q.values() if x['srank']>50 and x['s'] not in ALL and x['s'] not in BRAND];nm={x['k']:norm(x['n']) for x in S}
h=lambda *k:lambda x:bool(set(k)&set(x['th']))
hor=lambda x:'H' in x['th'] or x['tone']=='x';com=lambda x:x['tone'] in 'dsf';w=AT.wild
J=lambda s:re.compile('|'.join(T[t] for t in s.split()))
# name: (description test, name words used as a stand-in, hand name tags)
TY={'Funny horror x character puts numbered wilds':(lambda x:hor(x) and com(x) and w(x),J('undead witch_curse puppet_clown halloween'),'H'),
'Serious horror/hell x full-reel or numbered wilds':(lambda x:hor(x) and not com(x) and w(x),J('death_words hell_demon'),'H'),
'Flirty comedy x numbered wilds':(lambda x:'A' in x['th'],J('spicy'),'A'),
'Physical comedy x character puts numbered wilds':(lambda x:com(x) and not hor(x) and x['who']==1 and w(x),J('violence_verb drop explode'),None),
'Physical comedy, no numbered wild':(lambda x:com(x) and not hor(x) and x['who']==1 and not w(x),J('violence_verb'),None),
'Myth or fantasy x numbered wilds':(lambda x:h('F','W')(x) and w(x),J('greek norse egypt dragon magic'),'FW'),
'Duel reels (two characters fight)':(lambda x:'VS' in x['act'],J('versus'),None),
'Western or crime x numbered wilds':(lambda x:h('E','C')(x) and w(x),J('western crime'),'EC'),
'Stoner comedy x growing numbers':(lambda x:'K' in x['th'],J('weed'),'K'),
'Candy or food x numbers grow on squares':(lambda x:'D' in x['th'],J('candy'),'D'),
'Growing board, block or squares (any theme)':(lambda x:bool({'SQ','GG','GR'}&set(x['act'])),J('fat merge'),None),
'Holiday comedy x any act':(lambda x:'X' in x['th'],J('xmas halloween'),'X'),
'Job or modern-life comedy x any act':(lambda x:h('J','M')(x) and x['tone'] in 'sd',J('modern_job food_dark'),'JM'),
'Dark comedy outside horror':(lambda x:x['tone']=='d' and not hor(x),None,None),
'Not reels (plinko, keno, dice, shooting)':(lambda x:'BU' in x['act'],J('plinko keno mines_dice crash cards'),None),
'Sci-fi or sport x any act':(lambda x:h('S','P')(x),J('space cyber lab_mutant football other_sport'),'SP')}
rng=np.random.default_rng(12)
def ci(l,n=400):
    st=C.defaultdict(lambda:[0.,0.])
    for x,ww in l:st[x['s']][0]+=ww*(x['reach']>=90);st[x['s']][1]+=ww
    a=np.array(list(st.values()));i=rng.integers(0,len(a),(n,len(a)));z=a[i].sum(1);return np.percentile(z[:,0]/z[:,1],[2.5,97.5])
def rk(a):a=np.array(a,float);o=np.argsort(a);r=np.empty(len(a));r[o]=np.arange(len(a));return r
def sp(a,b):return float(np.corrcoef(rk(a),rk(b))[0,1])
if __name__=='__main__':
    P=AT.P;nb=[x for x in P if x['s'] not in BRAND];print('flirty with Playboy',sum('A' in x['th'] and x['hit'] for x in P),'v',sum('A' in x['th'] and not x['hit'] for x in P),'without',sum('A' in x['th'] and x['hit'] for x in nb),'v',sum('A' in x['th'] and not x['hit'] for x in nb))
    q=[x for x in S if re.search(T['spicy'],nm[x['k']])];print('spicy names without Playboy',len(q),'hits',sum(x['reach']>=90 for x in q),'studios with a hit',len({x['s'] for x in q if x['reach']>=90}),'top studios',C.Counter(x['s'] for x in q if x['reach']>=90).most_common(6))
    q=[x for x in S if re.search(T['merge'],nm[x['k']])];print('merge names',[(x['n'],x['sn'],x['r'][5:],round(x['reach']),x['p']) for x in q])
    HS=[x for x in HT if x['s'] not in ALL and x['s'] not in BRAND and x['srank']>50 and not(x['spec'] or x['odd'])]
    out=[];rest=[]
    print('\ntype | texts: hits v random rest, odds [95%], p, studios, stay | exact name words: n hit% [95%] studios | before Oct n hit% -> since Oct n hit% | hand tags: n hit% [95%] before -> since | releases a month Oct Nov Dec')
    for t,(f,rx,tg) in TY.items():
        r=AT.row(t,lambda x:x['s'] not in BRAND and f(x));o=dict(type=t,**{k:r[k] for k in('hit','rest','studios','odds','lo','hi','chance','clo','chi','p','stay','ns')});s=f"{t[:48]:48}| {r['hit']:3} v {r['rest']:2} x{r['odds']:4.1f} [{r['lo']:.1f}-{r['hi']:.1f}] p {r['p']:.3f} st {r['studios']:2} stay {r['stay'] and round(r['stay'])} n{r['ns']}"
        if rx:
            l=[x for x in S if rx.search(nm[x['k']])];c=ci([(x,1) for x in l]);a=[x for x in l if x['r']<'2026-10'];b=[x for x in l if x['r']>='2026-10'];H=lambda l:100*sum(x['reach']>=90 for x in l)/max(len(l),1)
            m=C.Counter(x['r'][:7] for x in l);o.update(nn=len(l),nhit=H(l),nlo=100*c[0],nhi=100*c[1],nst=len({x['s'] for x in l if x['reach']>=90}),pre=H(a),npre=len(a),post=H(b),npost=len(b),prep=np.mean([x['reach'] for x in a]),postp=np.mean([x['reach'] for x in b]))
            s+=f" | {len(l):4} {H(l):4.1f} [{100*c[0]:.1f}-{100*c[1]:.1f}] st {o['nst']:3} | {len(a):3} {H(a):4.1f} ({o['prep']:.0f}) -> {len(b):4} {H(b):4.1f} ({o['postp']:.0f})"
        else:s+=' | - '
        if tg:
            l=[(x,x['w']) for x in HS if set(tg)&set(x['tg'])];c=ci(l);W=lambda l:100*sum(ww*(x['reach']>=90) for x,ww in l)/max(sum(ww for x,ww in l),1);a=[z for z in l if z[0]['r']<'2026-10'];b=[z for z in l if z[0]['r']>='2026-10'];o.update(hn=len(l),hh=W(l),hlo=100*c[0],hhi=100*c[1],hpre=W(a),hpost=W(b));s+=f" | {len(l):4} {W(l):4.1f} [{100*c[0]:.1f}-{100*c[1]:.1f}] {W(a):4.1f} -> {W(b):4.1f}"
        if rx:s+=f" | {m['2026-10']} {m['2026-11']} {m['2026-12']}"
        print(s);out.append(o)
    json.dump(out,open('../cache/rank12.json','w'),default=float,ensure_ascii=False)
    # time test at type level with the exact name words (no hand tags, so nobody could have leaned on later results while tagging)
    z=[o for o in out if o.get('npre',0)>=15];lam=30;b0=100*np.mean([x['reach']>=90 for x in S if x['r']<'2026-10'])
    pre=[(o['pre']*o['npre']+lam*b0)/(o['npre']+lam) for o in z];post=[o['post'] for o in z];c=sp(pre,post);pm=np.mean([sp(pre,rng.permutation(post))>=c for _ in range(5000)]);print('\nTIME TEST',len(z),'types with name words: rank agreement before/after October %.2f p %.3f'%(c,pm))
    i=np.argsort(-np.array(pre));top=[z[j] for j in i[:4]];bot=[z[j] for j in i[-4:]];H=lambda q:100*sum(o['post']*o['npost']/100 for o in q)/sum(o['npost'] for o in q)
    print(' ranked best before:',[(o['type'][:30],round(o['pre'],1),round(o['post'],1)) for o in top],'later hit share %.1f%%'%H(top));print(' ranked worst before:',[(o['type'][:30],round(o['pre'],1),round(o['post'],1)) for o in bot],'later hit share %.1f%%'%H(bot),'| all later releases %.1f%%'%(100*np.mean([x['reach']>=90 for x in S if x['r']>='2026-10'])))
    # act test: ranking of the text types built on Oct-Nov releases, checked on December
    a=[];b=[];n=[]
    for t,(f,rx,tg) in TY.items():
        v=[[sum(1 for x in P if bool(f(x))==y and x['hit']==z and (x['m']=='2026-12')==d) for y in(True,False) for z in(True,False)] for d in(False,True)]
        if min(v[0][0]+v[0][1],v[1][0]+v[1][1])>=4:
            o=[np.log((q[0]+.5)*(q[3]+.5)/((q[1]+.5)*(q[2]+.5))) for q in v];a.append(o[0]);b.append(o[1]);n.append((t[:30],round(np.exp(o[0]),1),round(np.exp(o[1]),1)))
    c=sp(a,b);print('ACT TEST',len(a),'types from texts, to 30 Nov against December: agreement %.2f p %.3f'%(c,np.mean([sp(a,rng.permutation(b))>=c for _ in range(5000)])),n)
