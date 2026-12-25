"""Writes timeline.csv: monthly life of 10 winners + 11 siblings (MEASURED) and every dated peak, drop, promotion and sequel with its cause or 'unexplained'."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from why_an import *
import csv
OUT=os.path.join(H,'..','timeline.csv')
OUT=os.path.join(H,'../timeline.csv') if os.path.basename(os.path.normpath(H))=='scripts' else os.path.join(H,'timeline.csv')
API='https://stake-engine.com/api/insights/games/'
s=json.load(open(fn('summary?range=90d'),encoding='utf8'));pl={x['date']:x['players'] for x in s['series']}
gj='donut-gaming/ganja-snail';to='twist/40-tongue-game';lv='paperclip/lazy-vampire';bb='twist/48-bank-basher-2';od='valkyrie/odins-vault';hd='evoslot/haunted_duels';cs='coreffect-interactive/candy-swipe';ms='paperclip/midas-squares';rc='donut-gaming/rack-city-baddies';db='mirror-image-gaming/drop-the-boss-2-maralago'
BON='https://dropsiren.com/stake-bonuses'
NR='category-dec25 B report: New Releases row starts Friday, one game per studio'
# game, date, kind, what, cause, strength of cause, link
E=[
(gj,'2026-07-28','promo','$1,000 bonus from Stake Challenges for first max win (Donut X post, launch day)','paid challenge','SOURCE','https://x.com/donut_slot/status/2082093139943100720'),
(gj,'2026-08-06','promo','Stake X posts Drake max win, reported as $12.68M','celebrity post; no daily data exists for August, so its lift cannot be measured','SOURCE','https://x.com/Stake/status/2085201000273727915/photo/1'),
(gj,'2026-08-29','promo','C$4,713.75 max-win bounty by the studio','paid challenge','SOURCE','https://x.com/donut_slot/status/2093695536964485149'),
(gj,'2026-09-29','promo','Stake X post: $0.42 turned into over $21K','casino account post; no lift seen','SOURCE','https://x.com/Stake/status/2105080720893088136'),
(gj,'2026-09-30','promo','Stake X post with Drake','celebrity post; no lift seen','SOURCE','https://x.com/Stake/status/2105164486139396274'),
(to,'2026-09-25','peak','first Friday jump','New Releases placement (fits the Friday rule; placement itself not seen)','LIKELY',NR),
(to,'2026-10-03','peak','highest day, x2.3 above platform trend, 1 to 5 October','unexplained','unexplained',''),
(to,'2026-11-02','turnover spike','$6.23M at $7.30 a bet, few extra players','a few big bettors (from average bet)','LIKELY',API+to),
(lv,'2026-10-20','promo','Stake Halloween post names the game','casino account post','SOURCE','https://outposts.io/project/stake-5511/article/stake-debuts-lazy-vampire-by-playpaperclip-cmvg5j3z200ws06l509jcnvkr'),
(lv,'2026-10-24','peak','second day after its first Friday, x5.2','New Releases placement + Halloween week','LIKELY',NR),
(lv,'2026-11-01','drop','20k a day falls to 10k, then 4k by mid November','two weeks of New Releases over + Halloween over; cannot be separated','LIKELY',NR),
(bb,'2026-10-16','peak','first Friday jump','New Releases placement','LIKELY',NR),
(bb,'2026-10-19','promo','Stake.us challenge, first to 500x (week of 19 October)','casino-paid challenge (search extract)','SOURCE','https://rg.org/news/gambling-industry/stake-us-challenges-57390-sc-five-fangs-only-on-stake'),
(bb,'2026-10-23','promo','Stake blog calls it most played new release that week','casino blog (search extract)','SOURCE','https://stake.com/blog/new-casino-releases-2026-10-23'),
(bb,'2026-10-28','peak','x2.1 for one day','post-monthly bonus day on the whole platform; the extra jump of this game is unexplained','PARTLY',BON),
(bb,'2026-12-01','turnover spike','$4.27M at $11.28 a bet','a few big bettors','LIKELY',API+bb),
(od,'2026-08-21','promo','Stake: most played new release of the week, later most-played new slot of August','casino blog (search extract)','SOURCE','https://stake.com/blog/august-casino-sports-betting-highlights-stats'),
(od,'2026-08-27','promo','article: xQc wins $213,964 on it','streamer','SOURCE','https://win.gg/xqc-hits-200000-dream-board-on-odins-vault/'),
(od,'2026-11-13','peak','x1.18 above trend','platform peak day, probably the monthly bonus','LIKELY',BON),
(od,'2026-11-28','peak','lift 24 to 28 November','Stake promotion on Engine games from 23 November (announced; other unrelated games rose too)','LIKELY','https://igamingfuture.com/stake/slots/'),
(od,'2026-12-10','turnover spike','$8.83M at $7.25 a bet','a few big bettors','LIKELY',API+od),
(od,'2026-12-17','promo','Drake max win of $10.66M on a Kick stream (16-17 December)','celebrity stream; no player lift seen','SOURCE','https://www.ibtimes.co.uk/drake-reported-gambling-payouts-stake-livestream-1839574'),
(hd,'2026-11-25','peak','lift 23 to 27 November, x1.7','Stake promotion on Engine games from 23 November; other Evoslot games also jumped on 22-23 November','LIKELY','https://igamingfuture.com/stake/slots/'),
(cs,'2026-10-15','promo','Stake.us challenges, 2,121 SC','casino-paid challenge','SOURCE','https://sweepscash.com/deals/stake-us/candy-swipe-matchwin-2100-sc-challenges/'),
(cs,'2026-10-26','promo','Candy Swipe Mania starts: $50,000, 500 prizes of $100, minimum bet $0.20','casino-paid draw','SOURCE','https://www.130.bet/en/stake/promotions/stake-candy-swipe-mania-20261027-0001/'),
(cs,'2026-11-05','peak','6k to 34.5k players in a day, x4.2; lifted the whole platform','inside the $50,000 draw; exact trigger unexplained','PARTLY','https://www.hugestakes.com/en/promotions/casino/50000-usd-stake-candy-swipe-mania-20261104-0047/'),
(cs,'2026-11-17','peak','x1.8','inside the $50,000 draw; exact trigger unexplained','PARTLY','https://www.hugestakes.com/en/promotions/casino/50000-usd-stake-candy-swipe-mania-20261104-0047/'),
(cs,'2026-11-27','drop','draw ends; about 5k a day, then 2.5-3k by late December','end of paid draw + age','LIKELY','https://www.instantwithdrawals.io/en/crypto-casinos/candy-swipe-mania-at-stake-20261026-0001/'),
(ms,'2026-11-14','drop','5-7k a day falls to 1.5k in days','two weeks of New Releases over','LIKELY',NR),
(ms,'2026-12-06','turnover spike','$4.09M at $35.37 a bet','one or a few very big bettors','LIKELY',API+ms),
(rc,'2026-10-09','peak','first Friday after launch','New Releases placement','LIKELY',NR),
(rc,'2026-10-13','peak','x1.9 above trend on a platform peak day (x3.1 the day before)','partly platform bonus day; 12 October unexplained','PARTLY',BON),
('twist/46-clock','2026-10-30','peak','first Friday jump','New Releases placement','LIKELY',NR),
('twist/46-clock','2026-11-08','drop','collapse to about 100 a day','placement over; players did not come back','LIKELY',NR),
('evoslot/pumpoween','2026-11-22','peak','x3.6, same days as Deadly Duels x7.9','studio-wide event, not found','unexplained',''),
('valkyrie/tiki-wiki-wild','2026-11-06','peak','x2 to x3 for four days, same days as Lazy Viking x14','unexplained','unexplained',''),
]
# sequels / related launches: (winner, slug of later or earlier game, relation)
Q=[(gj,'donut-gaming/ganja-snail-xmas-matchwin','sequel'),(to,'twist/39-fish','earlier collect game, same studio'),(to,'twist/55-chop','later game, same studio'),(lv,'paperclip/lazy-viking','first of series'),(lv,'paperclip/lazy-pirate','series'),(lv,'paperclip/lazy-knight','series'),(lv,'paperclip/lazy-thief','series'),(lv,'paperclip/lazy-santa','sequel'),(bb,'twist/31_97','first game'),(od,'valkyrie/the-lokis-vault','first game (98% RTP)'),(hd,'evoslot/deadly-duels','first game'),(hd,'evoslot/xmas-duels','sequel'),(cs,'paperclip/dragonspire-matchwin','same swipe system, other studio'),(rc,'donut-gaming/rack-city-riches','first game'),(db,'mirror-image-gaming/drop-the-boss','first game')]
rows=[]
def add(g,d,kind,what,pn,mult,bpp,avg,share,cause,lab,link):rows.append([g,d,kind,what,pn,mult,bpp,avg,share,cause,lab,link])
def mult(k,d):
    D=daily(k);ds=sorted(x for x in D if x in pl and D[x]['players'] and x<d)[-7:]
    if d not in D or d not in pl or len(ds)<2:return ''
    return round(D[d]['players']/pl[d]/st.median([D[x]['players']/pl[x] for x in ds]),2)
for k in W+S:
    a=G(k)
    if not a:print('missing',k);continue
    P=json.load(open(fn(f"publishers/{k.split('/')[0]}?range=all"),encoding='utf8'));pm={x['date']:x['players'] for x in P['series']}
    add(k,a['facts']['released'],'release','released','','','','','','','MEASURED',API+k)
    for x in a['series']:
        if x['players']>1:add(k,x['date'][:7],'month','players in the month'+(' (to 23-24 December)' if x['date'][:7]=='2026-12' else ''),x['players'],'',round(x['bets']/x['players']),round(x['turnoverUsd']/x['bets'],2),round(x['players']/pm[x['date']],2) if pm.get(x['date']) else '','','MEASURED',API+k)
for g,d,kind,what,cause,lab,link in E:
    D=daily(g).get(d) or {};add(g,d,kind,what,D.get('players',''),mult(g,d) if kind in('peak','promo','drop') else '','',round(D['turnoverUsd']/D['bets'],2) if D.get('bets') else '','',cause,lab,link)
for g,q,rel in Q:
    a=G(q)
    if not a:print('missing',q);continue
    m=max(a['series'],key=lambda x:x['players']);add(g,a['facts']['released'],'related game',f"{q} ({rel}); best month {m['date'][:7]} {m['players']}",a['totals']['players'],'','','','','','MEASURED',API+q)
o={k:i for i,k in enumerate(W+S)};rows.sort(key=lambda r:(o[r[0]],r[1],r[2]))
with open(OUT,'w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f);w.writerow(['game','date','kind','what happened','players (that day, that month, or all-time for related games)','times above own recent level after removing platform swings','bets per player','average bet USD','share of studio players','cause','label','source']);w.writerows(rows)
print(len(rows),os.path.abspath(OUT))
