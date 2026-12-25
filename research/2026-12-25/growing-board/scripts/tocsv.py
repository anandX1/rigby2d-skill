"""games.csv: one row per tagged growing-board game on Stake Engine, then the well-known ones elsewhere. python tocsv.py"""
import json,csv,re,sys,datetime as D
sys.argv=['x','300'];import keep,tags
from tied import CREATOR,TIED,PUSH
A='F:/stake/studio/library/maths/atlas/data/';J=lambda p:json.load(open(p,encoding='utf8'));O='F:/stake/docs/research/growing-board/'
P=keep.P;M=J(A+'modes.json');F=J(A+'games.json');N={g['k']:g for g in keep.G};CR=keep.CR
def desc_max(t):
    v=[float(x.replace(',','')) for x in re.findall(r'(\d[\d,]{2,9})\s?[x×]',t or '')]+[float(x.replace(',','')) for x in re.findall(r'[x×]\s?(\d[\d,]{3,9})',t or '')]
    v=[x for x in v if x>=2000];return f'{max(v):,.0f}x (largest number in its text)' if v else ''
H='where,studio,game,release,players_30_days,days_per_player,vs_same_age,vs_same_age_and_size,bets_per_player_vs_same_age,type,growth_rule,resets,cap,bonus_rule,growth_in,modes_and_prices,rtp,max_win,std_dev,rule_source,studio_tie_from_audit'.split(',')
R=[]
for k,t in tags.R.items():
    v=P.get(k)
    if not v:continue
    g=N.get(k);m=(M.get(k) or {}).get('modes') or [];f=(F.get(k) or {}).get('facts') or {}
    cost=sorted({x['cost'] for x in m});rt=sorted({x['rtp'] for x in m});mx=max([x['max'] for x in m],default=None) or f.get('maxWin')
    R.append(['Stake Engine',v['studio'],v['name'],v['rel'],v['p']]+([f"{g['dpp']:.2f}",f"{g['adj']:.2f}",f"{g['adj2']:.2f}",f"{g['badj']:.2f}"] if g else ['','','','under 300 players or under 8 days'])
      +[t['sub'],t['rule'],t['reset'],t['cap'],t['bonus'],t['scope'],' / '.join(f'{c:g}x' for c in cost),(f"{rt[0]:g}%" if rt and rt[0]==rt[-1] else f"{rt[0]:g}-{rt[-1]:g}%" if rt else f"{f['rtp']*100:.2f}%" if f.get('rtp') else ''),
       f'{mx:,.0f}x' if mx else desc_max(v.get('desc')),f"{f['standardDeviation']:.1f}" if f.get('standardDeviation') else '',t['src'],'creator co-owned' if v['studio'] in CREATOR else 'tied' if v['studio'] in TIED else 'Stake prize push or shared push' if v['studio'] in PUSH else 'none listed'])
for r in R:
    if r[2]=='Sugar Free' and r[1]=='popi':r[16]='96.5%';r[17]='50,000x'
    if r[2]=='Jawsome':r[17]='250x in the API, not checked'
R.sort(key=lambda r:-r[4])
E='''Pragmatic Play|Sugar Rush|2022-06-16|double|Winning spot is marked, next win there x2, then doubles; numbers add|each base spin|x128|stay for all 10-30 free spins|100x|96.5% top version|5,000x (1 in 2,340,000)|https://slotcatalog.com/en/slots/Sugar-Rush
Pragmatic Play|Sugar Rush 1000|2024-03-08|double|Same rule, longer ladder|each base spin|x1024|stay all bonus; dearer bonus starts x16 centre, x8, x4, x2 rings|not read|97.5% top version|25,000x (1 in 12,800,000)|https://slotcatalog.com/en/slots/Sugar-Rush-1000
Hacksaw Gaming|Le Bandit|2023-08-15|store|Winning squares turn golden; a rainbow opens them to coins 0.2-500x, clovers x2-x10, pots|after a rainbow opens them|10,000x|three tiers of 8 / 12 / 12 spins keep more each time|not read|not read|10,000x|https://slotcatalog.com/en/slots/Le-Bandit
ELK Studios|Pirots|2023-03-07|board|Birds collect gems; bombs push the board from 5x5 out to 8x8|each base spin|8x8|size, collected gems and gem level carry over|25x / 500x seen|94%|20,000x on that page|https://slotcatalog.com/en/slots/Pirots
ELK Studios|Pirots 4|not read|board|Board 6x6 out to 8x8|each base spin|8x8|not read|not read|94%|10,000x|https://www.olbg.com/slots/games/pirots-4
Nolimit City|Fire in the Hole xBomb|not read|board|3 of 6 rows open; each collapse opens more, 486 to 46,656 ways|each base spin|6 rows|coins in the opened board, 3 lives that reset|not read|96.06%|60,000x|https://www.casinos.com/slots/fire-in-the-hole-xbomb
AvatarUX|PopWins series|not read|board|A winning symbol pops and leaves two; the reel grows|each base spin|about 6 high, by game|height or number stays, by game|not read|not read|not read|https://casinobeats.com/2021/09/02/avatarux-popwins-defines-us-and-is-part-of-our-brand-identity/
Hacksaw Gaming|Cubes 2|not read|board|Wins add rings to the board up to 11x11|each base spin|11x11|size stays in free spins|not read|96.33%|11,000x|https://www.slotstemple.com/us/free-slots/cubes-2/
Play'n GO|Honey Rush|2019-10-31|area|A meter of 20 / 40 / 80 / 160 winning symbols lays a growing colony of one symbol|not stated on the page|37 symbols|no free spins found on the page|not read|94.5% listed|9,000x|https://slotcatalog.com/en/slots/Honey-Rush'''
for l in E.split('\n'):
    s,n,d,sub,ru,re_,cap,bo,mo,rt,mx,u=l.split('|');R.append(['Elsewhere',s,n,d,'','','','','',sub,ru,re_,cap,bo,'all',mo,rt,mx,'',u,''])
with open(O+'games.csv','w',newline='',encoding='utf-8-sig') as f:w=csv.writer(f);w.writerow(H);w.writerows(R)
print(len(R),'rows');
for r in R[:26]:print(' | '.join(str(x)[:46] for x in (r[2],r[3],r[4],r[6],r[7],r[9],r[15],r[16],r[17],r[18])))
