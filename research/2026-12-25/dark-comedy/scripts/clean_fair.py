"""Fair test, step 2: facts of the winner beside failed games of the same type (untied studio, released within 30 days). Failed = best month under a tenth of the winner's. python -X utf8 clean_fair.py"""
from clean_types import *
from clean_studio import share
from clean_fetch import cached,run
F={'vandal/hard-hat-havoc':['devplaygames/cranegang','midnight-mint/tower-crane','volatilitylabs/dynamite-mole','chocolate-fish/wreck-the-bank','opalinplay/blockfoundry'],
'coreffect-interactive/angry-balls':['bolly-games/drop-the-llama','bolly-games/race-eddie','ornate-square/dodge-bomb','1000-lakes-studios/ufo-double-up','tank-gaming/tumbler'],
'black-coffee-studios/grease-monkey':['keyframe-gaming/hyper-monkey','paco-21/ape-wreckage','paco-21/ape-ape-and-appie','killshot/shock-monkey','rafet-games/primal-ape','lunora-games/portal-panic'],
'terminal-games/motherclucker':['similar-games/cluckout-championship','gold-loot/chicken-or-the-egg','funny-games/cluck-a-doodle','outworld-games/forest-friends-egg-hunt','axiom-gaming/cluck-farm'],
'degen-lab/plinko-xtreme':['inc-games/plinko-100000x','og-gaming/plinko-bonus-ball','fastplay/plinko-of-gates-50000x','fastplay/plinko-infinity','ovryx-gaming/elemental-plinko'],
'lk7/plinko-100000':['last-hit-gaming/zodiac-plinko','mw/plinko-zero','saloon-slots/bit-shot-plinko','on-the-button-games/plinko-dare-to-drop','mw/plinko-candy'],
'lk7/blackjack-100':['bolly-games/extreme-blackjack','xlab/blackjack-1000'],
'iron-panda/scratch-mania':['gemini-gaming/boom-boom-scratch','gemini-gaming/egypt-cat-scratch','iron-panda/scratch-mania-2']}
def line(P,k,win=False):
    x=P[k];s=lambda v,f='{:.0f}':'-' if v is None else f.format(v)
    d=cached(f'games/{k}?range=all') or cached(f'games/{k}?range=90d') or {};p=d.get('profile') or {};t=(p.get('tagline') or '')+' | '+(p.get('description') or '')
    print(f"  {'WIN ' if win else 'fail'} {x['name'][:26]:26} {x['released']} {x['weekday'][:3]} best {best(x):6} all {x['players_all']:6} left {[s(None if share(x,n) is None else 100*share(x,n)) for n in(1,2,3)]} rtp {s(x['rtp'],'{:.1f}')} max {s(x['max_win'])} sd {s(x['sd'],'{:.1f}')} prices [{x['prices']}] beats {s(x['base_beats_pct'],'{:.1f}')} nothing {s(x['base_nothing_pct'],'{:.1f}')} buy {s(x['buy_price'])}:{s(x['buy_beats_pct'],'{:.0f}')}% bets/pl {s(x['bets_per_player'])} avg$ {s(x['avg_bet_usd'],'{:.2f}')} days/pl {s(x['days_per_player_30d'],'{:.2f}')} rank {s(x['studio_rank_release'])} before {x['studio_games_before']} media {len(d.get('media') or [])}");
    tx=t if len(t)>8 else (x.get('text') or '')
    if len(tx)>8:print('        ',tx[:520].replace('\n',' '))
if __name__=='__main__':
    U=[f'games/{g}?range=all' for L in F.values() for g in L];run(U,45)
    P=panel()
    for k,L in F.items():
        print('\n##',k);line(P,k,True)
        for g in L:
            if g in P:line(P,g)
            else:print('   missing',g)
