"""Critic 1. Claims about ties, plus structure peek."""
import csv,json,collections,pickle,statistics as st
S='C:/Users/hp/AppData/Local/Temp/claude/s/153534786327/scratchpad/data/'
adv=list(csv.DictReader(open(S+'advantages.csv',encoding='utf-8-sig')))
top=[x for x in adv if x['rank_30d'] and int(float(x['rank_30d']))<=150]
G=('CONFIRMED','LIKELY');cr=lambda x:x['creator_grade'] in G;sk=lambda x:x['stake_grade'] in G
p=lambda x:float(x['players_30d'])
print('top 150 rows',len(top),'tied',sum(cr(x) or sk(x) for x in top),'creator',sum(cr(x) for x in top),'stake',sum(sk(x) for x in top),'share of players',round(sum(p(x) for x in top if cr(x) or sk(x))/sum(map(p,top)),3))
print('only CONFIRMED',sum(x['creator_grade']=='CONFIRMED' or x['stake_grade']=='CONFIRMED' for x in top),'share',round(sum(p(x) for x in top if x['creator_grade']=='CONFIRMED' or x['stake_grade']=='CONFIRMED')/sum(map(p,top)),3))
s=collections.Counter(x['studio'] for x in top if cr(x) or sk(x));print('tied studios in top 150',len(s),s.most_common())
s2=collections.Counter(x['studio'] for x in top if not(cr(x) or sk(x)));print('untied studios in top 150',len(s2),s2.most_common())
print('search depth, untied',collections.Counter(x['search_depth'] for x in top if not(cr(x) or sk(x))));print('search depth, tied',collections.Counter(x['search_depth'] for x in top if cr(x) or sk(x)))
print('released in last 45 days in top150',sum(x['released']>='2026-11-09' for x in top))
PUSH={'Hyper Play','Daedalus','Monolith','Glass Cannon','Phantom Interactive','Pocket Play','Terminal Games','Terminal','Phantom'}
print('untied and not in shared push',sum(v for k,v in s2.items() if k not in PUSH),'studios',[k for k in s2 if k not in PUSH])
d=json.load(open(S+'details.json',encoding='utf8'));print('details',len(d));k='coreffect-interactive/angry-balls';print(json.dumps(d.get(k))[:900])
print('has HHH',bool(d.get('vandal/hard-hat-havoc')))
r=json.load(open(S+'rank30.json',encoding='utf8'));f=next(iter(r.values()));print('rank30 pages',len(r),f[0]);print('games with 30d',sum(len(v) for v in r.values()))
