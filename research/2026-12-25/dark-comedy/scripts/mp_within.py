"""10-MATHS-PROVEN: winner against sibling at scale. INSIDE each studio, do games with a certain maths feature get more players, or longer play?
Ranks inside each studio (so studio size and fame drop out), release month removed from the outcome first. z from the exact permutation variance of the rank product, summed over studios.
Untied = no creator, Stake or audit tie. The table's own "clean" flag is NOT used: it removes games with unusual bets per player, which is one of the outcomes tested here.
Source: games-master.csv. Writes cache/maths/within.json"""
import csv,json,os,math,statistics as st
H=os.path.dirname(os.path.abspath(__file__));R=os.path.join(H,'..')
def f(v):
    try:v=float(v);return v if v==v else None
    except Exception:return None
rows=list(csv.DictReader(open(R+'/games-master.csv',encoding='utf-8-sig')))
F=['rtp','max_win','sd','base_nothing_pct','base_crumbs_pct','base_beats_pct','buy_beats_pct','n_modes','top_price'];O=['players_all','days_per_player_30d','bets_per_player']
for r in rows:
    for k in F+O+['players_30d']:r[k]=f(r.get(k))
def rank(v):
    s=sorted(range(len(v)),key=v.__getitem__);o=[0]*len(v);i=0
    while i<len(s):
        j=i
        while j+1<len(s) and v[s[j+1]]==v[s[i]]:j+=1
        for k in range(i,j+1):o[s[k]]=(i+j)/2
        i=j+1
    return o
out={}
for lab,flt in (('all games',lambda r:True),('untied games',lambda r:r['adv_creator_strict']=='0' and r['adv_stake_tie']=='0' and r['adv_audit']=='0')):
    for o in O:
        G=[r for r in rows if flt(r) and r[o] and (r['players_30d'] or 0)>=100 and r['released']<='2026-11-24']
        m={}
        for r in G:m.setdefault(r['released'][:7],[]).append(math.log(r[o]))
        med={k:st.median(v) for k,v in m.items() if len(v)>=8}
        for r in G:r['_y']=math.log(r[o])-med[r['released'][:7]] if r['released'][:7] in med else None
        for k in F:
            S={}
            for r in G:
                if r['_y'] is not None and r[k] is not None:S.setdefault(r['studio'],[]).append((r[k],r['_y']))
            num=var=den=0;n=g=0
            for s,L in S.items():
                if len(L)<3:continue
                a=rank([x for x,_ in L]);b=rank([y for _,y in L]);ma=sum(a)/len(a);mb=sum(b)/len(b)
                sx=sum((x-ma)**2 for x in a);sy=sum((y-mb)**2 for y in b)
                if not sx or not sy:continue
                num+=sum((x-ma)*(y-mb) for x,y in zip(a,b))/math.sqrt(sx*sy)*(len(L)-1);var+=(len(L)-1);den+=len(L)-1;n+=len(L);g+=1
            if g<5:continue
            z=num/math.sqrt(var);p=math.erfc(abs(z)/math.sqrt(2));out[f'{lab}|{o}|{k}']=dict(rho=round(num/den,3),z=round(z,2),p=p,games=n,studios=g)
T=len(out)+36  # 36 more were run first with a flag that also filters on bets per player, so it was dropped
print('tests',T)
for k,v in out.items():
    v['p_all_tests']=min(1,v['p']*T)
    print(f"{k:55} rho {v['rho']:+.3f} z {v['z']:+.2f} p {v['p']:.4f} after {T} tries {v['p_all_tests']:.3f} | {v['games']} games in {v['studios']} studios")
json.dump(out,open(R+'/cache/maths/within.json','w'),indent=1)
