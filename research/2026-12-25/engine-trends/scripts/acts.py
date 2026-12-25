"""Step 12. Read the main act from public descriptions with word rules, check the rules against 200 hand tags, then compare results by act."""
import json,re,math,random,collections as C
import numpy as np
from robust import Q
RX=dict(
 GROWNUM=r"(double[sd]?|doubling|×2|x2|upgrade|level[s]? up|climb)[^.]{0,90}(cell|square|spot|position|tile|under|ring|stain|footprint)|(cell|square|spot|position|tile)s?[^.]{0,80}(double[sd]?|doubling|keeps? (its|their) (own )?multiplier|(own|marked|grow\w*|leave\w*)[^.]{0,20}multiplier)",
 COLLECT=r"collect(s|ed|or|ing)?\b[^.]{0,60}(value|coin|cash|crate|bag|egg|eye|prize|multiplier|fish|snack|gem|loot|banana)|(coin|cash|bag|crate|egg|snack)s?[^.]{0,60}(collect|eats?|grab|swallow)",
 HOLD=r"hold (and|&|n|'n') (win|respin|spin)|respins?\b[^.]{0,40}(reset|lock)|(lock|stick)[^.]{0,60}(reset|respin)",
 FULLREEL=r"(fill|cover|expand|turn|drown)[^.]{0,50}(whole|full|entire|its) (reel|column)|(whole|full|entire) (reel|column)[^.]{0,40}wild|reels? (turns?|goes|into)[^.]{0,20}wild|expand\w* (wild|to fill)|wild reels?|full (log |sticky )?wild reel",
 WILDNUM=r"wilds?[^.]{0,90}(multiplier|[x×]\s?\d)|multiplier wilds?|wild multiplier",
 RISING=r"(each|every|with every) (winning )?(cascade|tumble|win|chain|drop)[^.]{0,70}(multiplier|[x×]\s?\d|raises?|double)|multiplier[^.]{0,50}(climb|rises?|grow|increas|doubles?)[^.]{0,40}(cascade|tumble|win\b|chain)",
 ANYWHERE=r"(pay|win|wins?|land)s?[^.]{0,30}anywhere|8 or more|scatter[- ](pays|win)",
 CLUSTER=r"cluster|touch(ing|es)? |connected|match 4 or more",
 DUEL=r"\bVS\b|\bduel|versus|fight for the reel",
 NOTREEL=r"plinko|\bkeno\b|\bdice\b[^.]{0,30}(roll|slider)|burst game|drop game|arcade|crash|slingshot|capsule|cannon|ball drops|flight|launch(es)? (a|the) ball|physics|scratch|roulette|blackjack|\bmines\b",
 MERGE=r"\bmerge|\bfuse|swipe|match-?3|\bswap",
 REVEAL=r"myster(y|ies)|reveal|transform|turns? into (one|the same|another)",
 GRIDGROW=r"(grid|board|reels?)[^.]{0,30}(expand|grows?|bigger|extra rows?|unlock)|(adds?|open|unlock)[^.]{0,20}(rows?|reels?)\b",
 BIGWILD=r"(2x2|2×2|3x3|3×3|giant|huge|colossal|walking|roaming|grow\w*)[^.]{0,40}wild|wild[^.]{0,60}(2x2|2×2|3x3|3×3|grows?|walks?|moves|hops)",
 STICKY=r"stick(y|s)|stay[s]? (in place|on|put|until|between)",
 ACTOR=r"(throws?|hurls?|swings?|smash\w*|chops?|slam\w*|punch\w*|kicks?|shoots?|fires?|spits?|eats?|swallow\w*|bites?|swoops?|steals?|stamps?|strikes?|cuts?|blasts?|devours?|flops?|grabs?|licks?)\b",
)
CR={k:re.compile(v,re.I) for k,v in RX.items()}
def acts(t):return {k for k,c in CR.items() if c.search(t)}
D={}
for l in open('../cache/details.jsonl',encoding='utf8'):
    d=json.loads(l);p=d.get('prof') or {};t=((p.get('tagline')or'')+'. '+(p.get('description')or''))
    if len(t)>250 and d['k'] in Q:D[d['k']]=t
def wmean(v,w):return sum(a*b for a,b in zip(v,w))/sum(w)
if __name__=='__main__':
    m=dict(GROWNUM='SQ',COLLECT='CO',HOLD='HW',FULLREEL='RW',WILDNUM='WM',RISING='LD',ANYWHERE='PA',CLUSTER='CL',DUEL='VS',NOTREEL='BU',MERGE='SW',REVEAL='TR',GRIDGROW='GG',BIGWILD='GR',ACTOR='AC')
    T={r['k']:r for r in json.load(open('../cache/case200.json',encoding='utf8'))}
    print('described games',len(D),'of which in the 200:',sum(k in D for k in T))
    print('rule check against hand tags: found / right')
    for a,b in m.items():
        h=[b in T[k]['act'] or(b=='AC' and T[k]['who']==1) for k in T if k in D];r=[a in acts(D[k]) for k in T if k in D]
        tp=sum(x and y for x,y in zip(h,r));print(f'  {a:9} hand {sum(h):3} rule {sum(r):3} found {tp/max(1,sum(h)):.2f} right {tp/max(1,sum(r)):.2f}')
    json.dump({k:sorted(acts(t)) for k,t in D.items()},open('../cache/acts.json','w'))
