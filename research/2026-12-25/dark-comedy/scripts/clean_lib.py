"""Shared list and helpers for 14-WHY-CLEAN-GAMES-WORKED. Reads only; official Insights answers are cached in cache/why."""
import csv,os,json,sys,datetime as dt,statistics as st
H=os.path.dirname(os.path.abspath(__file__));R=os.path.join(H,'..')
csv.field_size_limit(10**7)
def master():
    with open(os.path.join(R,'games-master.csv'),encoding='utf-8-sig',newline='') as f:
        return [r for r in csv.DictReader(f)]
PANEL=os.environ.get('CLEAN_PANEL',os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'cache','clean','panel.json'))
def panel():
    """Small copy of cache/stats/master.pkl + panel.pkl: facts, description text and 36 monthly player (mp), money (mt), bet (mb) totals; last month = Dec 2026 to date."""
    return json.load(open(PANEL,encoding='utf8'))
MONTHS=[f'{y}-{m:02d}' for y in (2024,2025,2026) for m in range(1,13)]
WIN=['vandal/hard-hat-havoc','coreffect-interactive/angry-balls','mirror-image-gaming/drop-the-boss','black-coffee-studios/grease-monkey','black-coffee-studios/the-kraken','lk7/plinko-100000','lk7/blackjack-100','knockout-labs/sugar-factory-2','degen-lab/plinko-xtreme','iron-panda/scratch-mania',
'terminal-games/motherclucker','terminal-games/five-horsemen','terminal-games/immortal','daedalus/dead-canyon','monolith/liliths-curse','glass-cannon/skull-gates','freaky-lab/gate-of-zeus','voidstudios/treasure-hunt','loody-games/ice-bite','hotspot-gaming/dead-and-breakfast']
LIKELY_TIED={'giga','butter','meta-gaming','infinity-labs','elevation','lucky-labs','maverick','all-or-nothing','bad-decision','partyhat-play','xposed','spinify','coban','colorful-play','creative-city','evoslot','donut-gaming','valkyrie','twist','massive','paperclip','uppercut','knucklehead','titan'}
PUSH={'hyper-play','daedalus','monolith','glass-cannon','phantom','phantom-interactive','pocket-play','terminal-games'}

def audit_tied():
    """Studios with a CONFIRMED or LIKELY creator tie, or a CONFIRMED Stake tie, in advantages.csv (13-ADVANTAGE-AUDIT)."""
    o=set()
    with open(os.path.join(R,'advantages.csv'),encoding='utf-8-sig',newline='') as f:
        for r in csv.DictReader(f):
            if r['creator_grade'].startswith(('CONFIRMED','LIKELY')) or r['stake_grade'].startswith('CONFIRMED'):o.add(r['game_id'].split('/')[0])
    return o
LIKELY_TIED|=audit_tied()|{'maverick-studios','xposed-studios','spinify-games','partyhat-play','giga-gaming','bad-decision-studios'}
