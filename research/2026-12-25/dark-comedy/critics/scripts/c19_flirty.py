"""Critic 1. What sits inside the two flirty counts, and a jump-proof test of numbered wilds on hits + random games only."""
import csv,json,collections as C,statistics as st,random,math,pickle,re
S='C:/Users/hp/AppData/Local/Temp/claude/s/153534786327/scratchpad/data/';E='F:/stake/docs/research/engine-trends/cache/'
A=json.load(open(E+'actgames.json',encoding='utf8'));Fc={r['key']:r for r in csv.DictReader(open(S+'flirty-census.csv',encoding='utf-8-sig'))};Q={r['key']:r for r in csv.DictReader(open(S+'trends-scored.csv',encoding='utf-8-sig'))}
AA,fr=pickle.load(open(S+'steady.pkl','rb'));w=lambda x:bool({'RW','WM'}&set(x['act']))
P=[x for x in A if x['hit'] or x['fair']];f=[x for x in P if 'A' in x['th']];print('flirty theme in the described games: hits',sum(x['hit'] for x in f),'random',sum(not x['hit'] for x in f))
for x in sorted(f,key=lambda x:(not x['hit'],-x['p'])):print('  ','HIT ' if x['hit'] else 'rest',x['n'],'|',x['s'],x['r'],'players',x['p'],'tone',x['tone'],'wild',int(w(x)),'| flirty report:',Fc.get(x['k'],{}).get('class','not in it'),'| word list',int('spicy' in Q[x['k']]['name_groups_exact_words']))
def fisher(a,n,c,m):
    N=n+m;K=a+c;t=math.comb(N,n);return sum(math.comb(K,i)*math.comb(N-K,n-i) for i in range(a,min(n,K)+1))/t
U=[r for r in Q.values() if r['untied_small']=='1'];rnd=random.Random(2)
for r in U:r['p']=int(float(r['players_all_time']));r['hc']=r['hit_corrected']=='1';r['m']=r['released'][:7]
B=C.defaultdict(list);[B[r['m']].append(r) for r in U]
def line(lab,q):
    c=C.defaultdict(list);[c[r['studio']].append(r) for r in q];v=list(c.values());o=sorted(100*sum(r['hc'] for l in y for r in l)/sum(map(len,y)) for y in (rnd.choices(v,k=len(v)) for _ in range(600)))
    print(lab,'| games',len(q),'studios',len(c),'corrected hits',sum(r['hc'] for r in q),f"{100*sum(r['hc'] for r in q)/len(q):.0f}% ({o[15]:.0f}-{o[584]:.0f})",{t:f"{sum(r['p']>=t for r in q)} / {sum(sum(z['p']>=t for z in B[r['m']])/len(B[r['m']]) for r in q):.1f}" for t in(1000,3000,5000,10000)})
cl=lambda *n:[r for r in U if r['key'] in Fc and Fc[r['key']]['class'] in n];sp=[r for r in U if 'spicy' in r['name_groups_exact_words']]
line('CLOTHED COMEDY (dating + vanity, flirty report)',cl('love and dating comedy','vanity and looks'));line('SEXY CHARACTER + CRUDE TITLE, no Playboy',[r for r in cl('sexy character','crude title') if r['studio']!='Playboy']);line('   crude, no Playboy',[r for r in cl('crude title') if r['studio']!='Playboy']);line('   sexy, no Full GOON',[r for r in cl('sexy character') if r['studio']!='Full GOON Games']);line('TRENDS WORD LIST',sp);line('   since October',[r for r in sp if r['m']>='2026-10']);print('in both the word list and the clothed comedy classes:',len({r['key'] for r in sp}&{r['key'] for r in cl('love and dating comedy','vanity and looks')}))
print('words that caught them',C.Counter(m.group(0).lower() for r in sp for m in [re.search(r'goon|horn(e?)y|naughty|milf|baddie|bunda|booty|babe|sexy|kinky|nymph|stripper|sugar (mommy|daddy)|step ?mommy|goth|waifu|succub|hot tub|wet |busty|thicc|twerk|burlesque|bordello|hookup|creampie|cock\b',r['name'],re.I)] if m).most_common(16))
Z=[x for x in P if x['k'] in AA]
for t in(10,30,50):
    a=[x for x in Z if AA[x['k']][0]>=t];b=[x for x in Z if AA[x['k']][0]<t];i,j=sum(map(w,a)),sum(map(w,b));print(f'steady {t}+ (hits + random only): numbered wild {i}/{len(a)} against {j}/{len(b)}, chance p {fisher(i,len(a),j,len(b)):.4f}')
h=[x for x in Z if x['hit']]
for t in(10,30):
    a=[x for x in h if AA[x['k']][0]>=t];b=[x for x in h if AA[x['k']][0]<t];i,j=sum(map(w,a)),sum(map(w,b));print(f'   inside the hits only, steady {t}+: {i}/{len(a)} against {j}/{len(b)}, p {fisher(i,len(a),j,len(b)):.3f}')
