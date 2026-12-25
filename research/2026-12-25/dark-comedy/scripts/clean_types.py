"""Fair test, step 1: every game of the same type by an untied studio, released within 30 days of the winner. python -X utf8 clean_types.py"""
from clean_lib import *
import re
from clean_studio import best
T={ # winner: (type in words, pattern on name + official text)
'vandal/hard-hat-havoc':('building-site or demolition slot',r'construct|demolit|bulldoz|wreck|hard ?hat|crane|building site|excavat|builder|jackhammer|dynamite'),
'coreffect-interactive/angry-balls':('aim-and-fire or bouncing-ball physics game',r'slingshot|catapult|pinball|pachinko|cannon ?ball|launch(es)? (a|the|your) ball|golf|archer|darts|basketball|bowling|penalty|brick|bounc(e|ing) ball|ragdoll|physics'),
'mirror-image-gaming/drop-the-boss':('any game',r'.'),
'black-coffee-studios/the-kraken':('sea slot',r'ocean|\bsea\b|kraken|underwater|undersea|\bdeep\b|shark|pirate|fish|octopus|siren|atlantis|poseidon'),
'lk7/plinko-100000':('plinko',r'plinko'),'degen-lab/plinko-xtreme':('plinko',r'plinko'),'lk7/blackjack-100':('blackjack',r'black ?jack'),
'knockout-labs/sugar-factory-2':('candy or sweets slot',r'candy|candies|sugar|sweets?\b|gumm|jelly|choco|lolli|bonbon|dessert'),
'iron-panda/scratch-mania':('scratch card',r'scratch'),
'terminal-games/motherclucker':('chicken game',r'chicken|\bhen\b|\bhens\b|rooster|cluck|\beggs?\b|poultry'),
'terminal-games/five-horsemen':('dark riders, death, hell',r'horsem|apocaly|skelet|reaper|\bhell|demon|undead|grave|death|necro'),
'terminal-games/immortal':('Greek gods slot',r'greek|zeus|olymp|titan|athena|\bgods?\b|hades|medusa|spartan|immortal'),
'freaky-lab/gate-of-zeus':('Greek gods slot',r'greek|zeus|olymp|titan|athena|\bgods?\b|hades|medusa|spartan|immortal'),
'daedalus/dead-canyon':('western slot',r'western|cowboy|outlaw|canyon|gunsling|wild west|sheriff|bandit|saloon|bounty|desert'),
'monolith/liliths-curse':('demon, witch or vampire slot',r'lilith|demon|succub|vampire|witch|curse|grimoire|occult|dracula'),
'glass-cannon/skull-gates':('dark riders, death, hell',r'horsem|apocaly|skelet|skull|reaper|\bhell|demon|undead|grave|death|necro'),
'voidstudios/treasure-hunt':('treasure or pirate slot',r'treasure|pirate|\bchest'),
'loody-games/ice-bite':('ice, fishing or tooth game',r'\bice\b|icy|fishing|frozen|frost|bite|penguin'),
'hotspot-gaming/dead-and-breakfast':('demon, witch or vampire slot',r'lilith|demon|succub|vampire|witch|curse|grimoire|occult|dracula|coffin|haunted hotel'),
}
def tied(k,x):
    q=k.split('/')[0];return q in LIKELY_TIED or x.get('adv_creator_strict')==1 or x.get('adv_stake_tie')==1 or x.get('adv_audit')==1
def pool(P,k,days=30):
    n,pat=T[k];p=re.compile(pat,re.I);w=P[k];d0=dt.date.fromisoformat(w['released']);q=k.split('/')[0];o=[]
    for g,x in P.items():
        if g==k or not x.get('released') or x['released'][:7] not in MONTHS or g.split('/')[0]==q or tied(g,x):continue
        d=(dt.date.fromisoformat(x['released'])-d0).days
        if abs(d)>days:continue
        nm=x['name'] or '';tx=x.get('text') or ''
        if p.search(nm) or (n!='any game' and p.search(tx[:700])) or n=='any game':o.append((best(x),d,g,x))
    return sorted(o,key=lambda z:-z[0])
if __name__=='__main__':
    P=panel()
    for k in WIN:
        if k not in T:print('\n##',k,'no type yet');continue
        o=pool(P,k);b=[z[0] for z in o];w=best(P[k]);np=[z for z in o if z[2].split('/')[0] not in PUSH]
        if not o:print('\n##',k,T[k][0],'none');continue
        print(f"\n## {k} | {T[k][0]} | winner {w} | pool {len(o)} games, middle best month {st.median(b):.0f}, 1,000+: {sum(v>=1000 for v in b)}, 10,000+: {sum(v>=10000 for v in b)}, above winner {sum(v>w for v in b)} | without push group n={len(np)} middle {st.median([z[0] for z in np]) if np else 0:.0f}")
        for v,d,g,x in o[:9]:print(f"   top  {v:6} {d:+3}d {g[:52]:52} {(x['name'] or '')[:26]:26} rtp {x['rtp'] and round(x['rtp'],1)} max {x['max_win']} sd {x['sd'] and round(x['sd'],1)} rank {x['studio_rank_release']} | {(x.get('text') or '')[:90]!r}")
        f=[z for z in o if z[0]<max(1000,w/20) and len(z[3].get('text') or '')>=150];f.sort(key=lambda z:(abs(z[1]),-z[0]))
        for v,d,g,x in f[:9]:print(f"   fail {v:6} {d:+3}d {g[:52]:52} {(x['name'] or '')[:26]:26} rtp {x['rtp'] and round(x['rtp'],1)} max {x['max_win']} sd {x['sd'] and round(x['sd'],1)} rank {x['studio_rank_release']} | {(x.get('text') or '')[:150]!r}")
