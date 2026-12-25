"""Prints the markdown table of the main games for GROWING-BOARD.md from games.csv."""
import csv
R={(r['studio'],r['game']):r for r in csv.DictReader(open('F:/stake/docs/research/growing-board/games.csv',encoding='utf-8-sig'))}
K='''donut-gaming|Ganja Snail|Winning square lights up, then doubles; three helper symbols double more. A win pays × the sum of its squares
donut-gaming|Hot Tub Kuck|First win ×2, later wins +2. Every 10 winning squares fire one of five helpers
titan|Sugar Nana|Candy bombs leave numbers. Numbers under one win are multiplied together
paperclip|Zeus Dash|Winning square doubles, thunderbolts help, sum
paperclip|Candy Dash 2|Starts at ×2, then doubles. Some symbols blast 3×3
titan|Chonk|Lit, then ×2, then doubles. Every 25 winning symbols fire a helper
paperclip|Midas Squares|One golden zone. A win touching it doubles its number and adds a row or column
one-tick-gaming|Viking Dash|Marked, then doubles. Hammer and rainbow wilds help
popi|Sugar Free|×2, then doubles
spinify|Gummy Outlaws|Square numbers grow and stay in the bonus (exact rule not read)
paperclip|Candy Dash|Numbers that land stay in the bonus
valkyrie|Waylanders Cup|Doubles with each win landing on it
colorful-play|Sugar Rift 1K|Marked, ×2, doubles
massive|Jawsome|Bubble, ×2, doubles
butter|Viking Roos 1k|×2 up to ×1,024
sunnie-gaming|Lab Breach|Slime patches carry numbers, touching patches add
shift-gaming|Infected|Zombie head spreads the infection, infected wins multiply (opening screen only)
donut-gaming|Gym Rat|Glowing zone, 1 square to 3×3, rising number
velvet-arc-studios|Seventh Eye II: The Gaze|In one bonus a full row opens the next row
nila-gaming|Bomboclock|A compass adds a row or a reel, 5×3 to 8×8'''
T={'creator co-owned':'creator','tied':'tied','Stake prize push or shared push':'Stake prize','none listed':'none listed'}
print('| Game | Studio tie | Released | Players | Days per player | Against same age | Same age and size | How it grows | Resets (base) | Cap | Bonus | Max win |\n|---|---|---|---:|---:|---:|---:|---|---|---|---|---:|')
miss=[]
for l in K.split('\n'):
    s,g,rule=l.split('|');r=R.get((s,g))
    if not r:miss.append((s,g,[k for k in R if k[0]==s]));continue
    print(f"| {g} | {T[r['studio_tie_from_audit']]} | {r['release']} | {int(r['players_30_days']):,} | {r['days_per_player'] or '–'} | {r['vs_same_age'] or '–'} | {r['vs_same_age_and_size'] or '–'} | {rule} | {r['resets']} | {r['cap']} | {r['bonus_rule']} | {r['max_win'] or 'not found'} |")
print(miss)
