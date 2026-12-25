"""Step 11. Best 100 against 100 random controls, tags read from the public descriptions before looking at results."""
import json,re,math,collections as C
from robust import Q
P={p['id']:p for p in json.load(open('../cache/pick200.json',encoding='utf8'))};R=[]
for f in 'ab':
    for l in open(f'../cache/tag200{f}.txt',encoding='utf8'):
        i,th,tone,act,who=l.split();p=P[int(i)];R.append(dict(Q[p['k']],case=p['case'],th=th,tone=tone,act=act.split(','),who=int(who)))
def fisher(a,b,c,d):
    n=a+b+c+d;f=lambda x:math.lgamma(x+1);h=lambda x:math.exp(f(a+b)+f(c+d)+f(a+c)+f(b+d)-f(n)-f(x)-f(a+b-x)-f(a+c-x)-f(d-a+x));p0=h(a);return min(1,sum(h(x) for x in range(max(0,a-d),min(a+b,a+c)+1) if h(x)<=p0*1.0000001))
TH=dict(M='meme/modern life',K='stoner',A='flirty',C='crime',H='horror',F='myth',W='fantasy',Z='animals',D='food',S='sci-fi',J='job',P='sport',X='holiday',E='western',I='asian',T='sea',N='number/table',O='other');TH['$']='money'
TN=dict(d='dark comedy',s='silly/light comic',n='neutral',x='serious dark',f='flirty tone',w='warm/cosy')
AC=dict(PA='wins anywhere + falling symbols',CL='touching groups + falling symbols',SQ='numbers grow on board squares',CO='collects values',HW='hold and respin',RW='full-reel wild with a number',WM='wilds carrying numbers',LD='one number rises win after win',AC='a character or tool acts on symbols',VS='duel reels',BU='not reels (drop, dice, shoot)',SW='merge or swipe',TR='mystery/transform',GG='board grows',GR='growing wild block',LI='plain lines/ways')
def tab(name,test,keys):
    print('\n'+name);o=[]
    for k,n in keys.items():
        a=sum(test(r,k) for r in R if r['case']);b=sum(test(r,k) for r in R if not r['case']);A=sum(r['case'] for r in R);B=len(R)-A
        if a+b:o.append((a,b,n,(a+.5)*(B-b+.5)/((A-a+.5)*(b+.5)),fisher(a,A-a,b,B-b),len({r['s'] for r in R if r['case'] and test(r,k)})))
    for a,b,n,od,p,s in sorted(o,key=lambda x:-x[3]):print(f'  {n:38} best {a:3} random {b:3} odds x{od:4.1f} p {p:.3f} studios {s}')
if __name__=='__main__':
    print(sum(r['case'] for r in R),len(R),'small among best',sum(r['srank']>50 for r in R if r['case']))
    tab('THEME',lambda r,k:k in r['th'],TH);tab('TONE',lambda r,k:r['tone']==k,TN);tab('ANY ACT',lambda r,k:k in r['act'],AC);tab('MAIN ACT (first)',lambda r,k:r['act'][0]==k,AC)
    tab('VISIBLE ACTOR',lambda r,k:r['who']==k,{1:'a character changes the board'})
    json.dump([{k:r[k] for k in('k','n','s','r','p','reach','x','case','th','tone','act','who','srank')} for r in R],open('../cache/case200.json','w',encoding='utf8'),ensure_ascii=False)
