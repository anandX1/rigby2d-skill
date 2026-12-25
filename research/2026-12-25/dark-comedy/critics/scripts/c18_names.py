"""Critic 1. ENGINE-TRENDS name claims (horror, death, hell; flirty) against FLIRTY.md. Same games, several yardsticks, same studio, one studio at a time."""
import csv,collections as C,statistics as st,pickle,math,random,re
S='C:/Users/hp/AppData/Local/Temp/claude/s/153534786327/scratchpad/data/'
Q=list(csv.DictReader(open(S+'trends-scored.csv',encoding='utf-8-sig')));AA,fr=pickle.load(open(S+'steady.pkl','rb'))
for r in Q:
    r['p']=int(float(r['players_all_time']));r['h']=r['hit_top_tenth']=='1';r['hc']=r['hit_corrected']=='1';r['g']=set(filter(None,re.split(r'[;/, ]+',r['name_groups_exact_words'])));r['m']=r['released'][:7];r['u']=r['untied_small']=='1';r['fs']=float(r['fair_score_corrected'] or r['fair_score_0_100'] or 50)
U=[r for r in Q if r['u']];print('untied small',len(U),'hits',sum(r['h'] for r in U),f"{100*sum(r['h'] for r in U)/len(U):.1f}%",'corrected',f"{100*sum(r['hc'] for r in U)/len(U):.1f}%");print('groups seen',C.Counter(x for r in U for x in r['g']).most_common(70))
PER=(('to June',lambda m:m<='2026-06'),('Jul-Sep',lambda m:'2026-07'<=m<='2026-09'),('since Oct',lambda m:m>='2026-10'))
rnd=random.Random(3)
def boot(q,f,n=300):
    c=C.defaultdict(list);[c[r['studio']].append(r) for r in q];v=list(c.values());o=[]
    for _ in range(n):
        y=[r for l in rnd.choices(v,k=len(v)) for r in l];o.append(f(y))
    o.sort();return o[int(.025*n)],o[int(.975*n)]
sh=lambda q,k='hc':100*sum(r[k] for r in q)/max(1,len(q))
base={m:[r for r in U if r['m']==m] for m in {r['m'] for r in U}}
def normal(q,t):return sum(sum(z['p']>=t for z in base[r['m']])/len(base[r['m']]) for r in q)
def report(lab,f,pool=U):
    q=[r for r in pool if f(r)];a,b=boot(q,sh);print(f"\n{lab}: {len(q)} games, {len({r['studio'] for r in q})} studios, hits (theirs) {sum(r['h'] for r in q)} = {sh(q,'h'):.1f}%, corrected {sum(r['hc'] for r in q)} = {sh(q):.1f}% ({a:.1f}-{b:.1f}) | normal {sh(pool):.1f}%")
    print('   by period, corrected:',{n:f"{sum(r['hc'] for r in q if g(r['m']))}/{sum(1 for r in q if g(r['m']))} = {sh([r for r in q if g(r['m'])]):.0f}% (all {sh([r for r in pool if g(r['m'])]):.0f}%)" for n,g in PER})
    print('   passed (seen / normal for its month):',{t:f"{sum(r['p']>=t for r in q)} / {normal(q,t):.1f}" for t in(1000,3000,5000,10000)})
    c=C.defaultdict(list);[c[r['studio']].append(r) for r in pool];d=[];d2=[]
    for s,l in c.items():
        x=[r for r in l if f(r)];y=[r for r in l if not f(r)]
        if x and y:
            w=len(x)*len(y)/(len(x)+len(y));d.append((st.mean(r['fs'] for r in x)-st.mean(r['fs'] for r in y),w,100*(st.mean(r['hc'] for r in x)-st.mean(r['hc'] for r in y))))
    W=sum(w for _,w,_ in d);e=sum(a*w for a,w,_ in d)/W;h=sum(b*w for _,w,b in d)/W;B=[]
    for _ in range(400):
        z=rnd.choices(d,k=len(d));k=sum(w for _,w,_ in z);B.append((sum(a*w for a,w,_ in z)/k,sum(b*w for _,w,b in z)/k))
    x=sorted(a for a,_ in B);y=sorted(b for _,b in B);print(f"   same studio: {len(d)} studios, score {e:+.1f} points ({x[10]:+.1f} to {x[389]:+.1f}), hit share {h:+.1f} points ({y[10]:+.1f} to {y[389]:+.1f})")
    z=[r for r in q if r['key'] in AA];k=[r for r in pool if r['key'] in AA]
    wt=lambda r:1. if r['p']>=1000 else {'2026-10':fr['2026-10'],'2026-11':fr['2026-11']}.get(r['m'],10.)
    for t in(10,50):print(f"   steady {t}+ a day: {sum(AA[r['key']][0]>=t for r in z)} games, weighted share {100*sum(wt(r) for r in z if AA[r['key']][0]>=t)/max(1,sum(map(wt,z))):.1f}% against {100*sum(wt(r) for r in k if AA[r['key']][0]>=t)/sum(map(wt,k)):.1f}% for all",end=' |')
    s=C.Counter(r['studio'] for r in q if r['hc']);print('\n   hits by studio:',s.most_common(7));return q
HD={'death_words','undead','witch_curse','hell_demon'};report('HORROR, DEATH, HELL, UNDEAD names',lambda r:bool(r['g']&HD))
for g in sorted(HD):report(g,lambda r,g=g:g in r['g'])
sp=report('FLIRTY names (their word list)',lambda r:'spicy' in r['g']);Fc={r['key']:r for r in csv.DictReader(open(S+'flirty-census.csv',encoding='utf-8-sig'))}
print('\nWHAT THE FLIRTY REPORT CALLS THESE GAMES')
for lab,q in(('all',sp),('since October',[r for r in sp if r['m']>='2026-10'])):
    c=C.defaultdict(list);[c[Fc[r['key']]['class'] if r['key'] in Fc else 'not in the flirty census'].append(r) for r in q]
    for k,l in sorted(c.items(),key=lambda z:-len(z[1])):print('  ',lab,'|',k,'| games',len(l),'hits',sum(r['h'] for r in l),'corrected',sum(r['hc'] for r in l),'| 1,000+',sum(r['p']>=1000 for r in l),'/',round(normal(l,1000),1),'| 5,000+',sum(r['p']>=5000 for r in l),'| studios',C.Counter(r['studio'] for r in l).most_common(3))
c=C.defaultdict(list);[c[Fc[r['key']]['class']].append(r) for r in U if r['key'] in Fc];print('\nTHE FLIRTY REPORT\'S GAMES ON THE TRENDS SCORE (untied small)')
for k,l in sorted(c.items(),key=lambda z:-len(z[1])):print('  ',k,'| games',len(l),'corrected hits',sum(r['hc'] for r in l),f'{sh(l):.1f}%',tuple(round(x,1) for x in boot(l,sh)),'mean score',round(st.mean(r['fs'] for r in l),1),'| 1,000+',sum(r['p']>=1000 for r in l),'/',round(normal(l,1000),1),'| caught by the word list',sum('spicy' in r['g'] for r in l),'| top studio',C.Counter(r['studio'] for r in l).most_common(1))
s=C.Counter(r['studio'] for r in sp).most_common(4);print('\nbiggest studios in the flirty word list',s)
for t,n in s[:3]:q=[r for r in sp if r['studio']!=t];print('   without',t,':',len(q),'games, corrected hits',f"{sum(r['hc'] for r in q)} = {sh(q):.1f}%",tuple(round(x,1) for x in boot(q,sh)));z=[r for r in U if r['studio']==t];print('      that studio: all its games',len(z),'hit share',f"{sh(z):.0f}%",'flirty ones',f"{sh([r for r in z if 'spicy' in r['g']]):.0f}%",'others',f"{sh([r for r in z if 'spicy' not in r['g']]):.0f}%")
