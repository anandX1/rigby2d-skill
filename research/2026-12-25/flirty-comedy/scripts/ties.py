"""Studios tied to Stake or to a streamer (dark-comedy/13-ADVANTAGE-AUDIT.md + advantages.csv, CONFIRMED or LIKELY) and the ones in the unexplained shared push."""
import csv,os
H=os.path.dirname(os.path.abspath(__file__))
TIED=set('paperclip twist massive uppercut titan valkyrie donut-gaming evoslot giga knucklehead monstrums the-originals xposed-studios colorful-play creative-city butter partyhat-play spinify blackout slotgpt coban meta-gaming infinity-labs elevation lucky-labs maverick-studios all-or-nothing mercy-labs bad-decision'.split())
for r in csv.DictReader(open(os.path.join(H,'../../dark-comedy/advantages.csv'),encoding='utf-8-sig')):
    if r['creator_grade'] in('CONFIRMED','LIKELY') or r['stake_grade'] in('CONFIRMED','LIKELY'):TIED.add(r['game_id'].split('/')[0])
PUSH=set('hyper-play daedalus monolith glass-cannon phantom-interactive pocket-play terminal-games'.split())
