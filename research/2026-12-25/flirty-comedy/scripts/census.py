"""Writes ../census.csv: one row per flirty game (classes A, V, D, B, C). Names, dates and players are measured; class, premise, act and mechanic are filled only where a real description or the game's own rules were read."""
import csv,json,os,sys
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
from odds import K,M,prior,strength,T
from ties import TIED,PUSH
def J(n):
    p=os.path.join(H,'../cache',n);return json.load(open(p,encoding='utf8')) if os.path.exists(p) else {}
D,P,R=J('cand_details.json'),J('pages.json'),J('holding.json')
CL={'A':'love and dating comedy','V':'vanity and looks','D':'romance, no joke seen','B':'sexy character','C':'crude title'}
# premise | main act | mechanic, only from descriptions or rules actually read
N={
'donut-gaming/hot-tub-kuck':('A streamer sits in a hot tub while gifts arrive','A gift box opens and picks one feature at random','Tablet board; 10 winning cells give a random gift feature'),
'getaway/gigolo':('A vain Vegas charmer, 20 years in the game and never one phone number','He squeezes a cologne bulb; a pink cloud rolls over the first 3-5 reels and turns the admirers it touches into him','5x4, 1,024 ways; expanding group of wilds about once in 16 spins'),
's3i-interactive/bf-from-hell':('Your worst ex leans on the board frame and reacts','Four moods change the board (wilds, shuffle, multipliers, locked reel)','5x5 clusters with tumbles; five red flags start the bonus'),
'tremor-studio/grim-date':('A lonely Reaper on his first dating app','Hearts flip to a match and multiply the spin','6x5 pay anywhere, tumbles, x2-x100 hearts'),
'stormcrank/dad-bod':('A proud round dad plays lifeguard at his own pool','He throws a golden ball on to the board','6x6 clusters, 3x3 block'),
'stormcrank/love-death-and-diamonds':('A Vegas chapel wedding of a bride and a tiny old millionaire','Ring wilds grow, hop and merge','7x6 clusters'),
'rop-games/mirror-darling':('A flamingo diva and her mirror','Pairs that match their reflection lock','12 mirrored pairs, match and lock'),
'playmint-studios/obsessed':('A clingy admirer never lets go','Winning symbols are kissed away; her hotline rings','7x5 clusters, meter inside one bet, multiplier added'),
'naughtygaming/obsession':('A smitten admirer with a red string','The string turns symbols into her favourite','Symbol change, details not read'),
'double-up/weddingcrush':('The bride chases a groom who runs; his ex and his mother turn up','The chase smashes four waves of wedding props','Clusters with cascades; a love meter that empties every spin; garter toss'),
'bad-meow/the-fifth-husband':('A black widow and her four late husbands','Every winning symbol becomes poison for the next husband','5x5 clusters; steps at 8, 16, 30 and 48 poisoned symbols'),
'inkvice/shotgun-divorce':('Exes split up and duel','A broken heart tears through a row and doubles every portrait on it','Lines turn to ways; VS duel reels x2-x100'),
'betketing/kiss-cam':('A stadium kiss camera','Each camera blows a kiss at a win: one more multiplier step','Pay anywhere or clusters with drops (type not confirmed)'),
'heatcheck/booty-call':('Mermaids answer a ringing phone on a pirate shore','A heart in her colour drops as a multiplier wild and stays until it breaks','Ways with tumbles; pearl multipliers up to x1,000'),
'obscure-studio/mogged':('A looks contest between chads','One GIGA symbol turns every character on the board into GIGA','Ways; pays nothing on 95% of spins'),
'energi/hairy-business':('Hairy wilds get shaved','A shaver runs over a wild; the hair falls on other cells and turns them wild','Lines; shaved wild shows an ability; respins with a life'),
'badmilk-studio/glam-office':('A glamorous office','A stamp doubles a 3x3 square','Clusters with cascades and board multipliers'),
'badmilk-studio/glam-police':('A neon police station','Fluffy handcuffs collect the evidence on the board','5x4, 1,024 ways, collect and hold and win'),
'badmilk-studio/glam-hotel':('A penthouse hotel','Room service sends whole wild reels walking left','5x4, 1,024 ways, walking wild reels'),
'ovryx-gaming/marry-me-3':('Brides walk the board','A bride walks a trail and leaves wilds','Lines; wild multipliers added; trails in free spins'),
'noodlebox/alien-seduction':('An alien nightclub with VIP booths and a late show','A wild lands with a multiplier; in the bonus it locks until the end','Lines; wild multipliers added; locked wilds in free spins'),
'twisted-soul-studios/blonde-betrayal':('A scorned woman with a knife and a saw blade (horror, not romance)','She nudges down row by row until she fills the reel','4x4 ways with counters on the tiles'),
'beachside/vampire-spa':('Vampires at a spa','Not read','Not read'),
}
F=['class','name','studio','key','released','players_all_time','players_30d','rank_in_release_month_0_100','days_per_player_vs_similar_untied_games','tied_studio','studio_strength_before_release','best_earlier_game_players','premise','main_act','mechanic','rtp_pct','max_win_x','pays_nothing_pct','ends_in_profit_pct','listed_at','evidence']
rows=[]
for k,c in K.items():
    if c=='X' or k not in M:continue
    m=M[k];d=D.get(k) or {};f=d.get('facts') or {};p=P.get(k) or {};n=N.get(k,('','',''));has=bool(d.get('desc') or d.get('tag'))
    ev=[]
    if has:ev.append('studio description')
    if os.path.exists(os.path.join(H,'../cache/rules',k.replace('/','__')+'.txt')) and os.path.getsize(os.path.join(H,'../cache/rules',k.replace('/','__')+'.txt'))>300:ev.append('game rules text')
    if not ev and n[0]:ev.append('earlier teardown')
    rows.append({'class':CL[c],'name':m['name'].strip(),'studio':T(k),'key':k,'released':m['released'],'players_all_time':m['p'],'players_30d':m.get('p_30d') or 0,'rank_in_release_month_0_100':m['pct'],
     'days_per_player_vs_similar_untied_games':(R.get(k) or {}).get('adj',''),'tied_studio':'yes' if T(k) in TIED else 'unexplained shared push' if T(k) in PUSH else 'none found','studio_strength_before_release':{'tiny':'tiny (no earlier game over 1,000 players)','small':'small (best earlier game 1,000-9,999)','big':'big (an earlier game over 10,000)'}[strength(k)],
     'best_earlier_game_players':prior[k] if prior[k]>=0 else 'first game','premise':n[0],'main_act':n[1],'mechanic':n[2],'rtp_pct':round(f['rtp']*100,2) if f.get('rtp') else (p.get('rtp') or ''),'max_win_x':f.get('maxWin') or '','pays_nothing_pct':p.get('nothing') or '','ends_in_profit_pct':p.get('profit') or '','listed_at':p.get('av') or '','evidence':' + '.join(ev) or 'name only'})
o={v:i for i,v in enumerate(CL.values())}
rows.sort(key=lambda r:(o[r['class']],-r['players_all_time']))
with open(os.path.join(H,'../census.csv'),'w',encoding='utf-8-sig',newline='') as h:
    w=csv.DictWriter(h,F);w.writeheader();w.writerows(rows)
import collections
print(len(rows),'rows',collections.Counter(r['class'] for r in rows),'| evidence',collections.Counter(r['evidence'] for r in rows))
