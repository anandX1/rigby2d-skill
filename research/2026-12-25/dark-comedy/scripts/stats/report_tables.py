"""Tables of 9-STATISTICS.md, written from 9-failure-rates.csv so that no number is typed by hand."""
import pandas as pd
from common import *
R=pd.read_csv(os.path.join(DC,'9-failure-rates.csv'));R=R[R.version=='without shared-push group'];B='\\|'
n=lambda v,k=2:'-' if pd.isna(v) else f'{v:.{k}f}'
rg=lambda r,q:'-' if pd.isna(r[q+'_ratio']) else f"{r[q+'_ratio']:.2f} ({r[q+'_lo']:.2f}-{r[q+'_hi']:.2f})"
se=lambda r,q,k=0:'-' if pd.isna(r[q]) else f"{int(r[q])} / {r[q+'_exp']:.{k}f}"
dv=lambda r:'-' if pd.isna(r.days_vs_age) else f"{r.days_vs_age:.2f} ({int(r.days_vs_age_n)})"
def row(kind,g):
    x=R[(R.kind==kind)&(R.group==g)];return x.iloc[0]
def types(rows):
    print('| Type | Games (studios) | Passed 1,000: seen / expected | Times expected, one vote per studio | Passed 5,000 | Passed 10,000 | 4x normal | Still 300+ a month after 60 days: seen / expected | Times expected | Days per player against age (games) |\n|---|---:|---:|---|---:|---:|---:|---:|---|---:|')
    for k,g,l in rows:
        r=row(k,g);z=pd.isna(r.g1000)
        print(f"| {l} | {int(r.games)} ({int(r.studios)}) | "+('too few |'*1+' - |'*7 if z else f"{se(r,'g1000')} ({r.g1000_share:.0f}%) | {rg(r,'g1000')} | {se(r,'g5000',1)} | {se(r,'g10000',1)} | {se(r,'g4x',1)} | {se(r,'alive300',1)} of {int(r.alive300_n)} | {rg(r,'alive300')} | {dv(r)} |"))
N='type, from the name (all games)';D='type, described games only'
types([(N,'no type word in the name','No type word in the name (nearly all reel slots)'),(N,'pick or number','**Keno, mines, dice**'),(N,'table','**Table games**'),(N,'plinko','**Plinko**'),(N,'burst or drop','Crash or "drop the..."'),(N,'scratch','Scratch cards'),(N,'cluster','"Cluster" in the name'),(N,'all non-reel types together','**All non-reel types together**')]);print()
types([(D,'all plain reel slots','Plain reel slots'),(D,'cluster','Cluster'),(D,'growing board','Growing board'),(D,'hold and win','Hold and win'),(D,'swipe','Swipe or swap'),(D,'burst or drop','Burst or drop')]);print()
print('| Setting | Games | Passed 1,000: seen / expected | Times expected (95%) | 4x normal: seen / expected | Still 300+: seen / expected | Days per player against age (games) |\n|---|---:|---:|---|---:|---:|---:|')
def sec(kind,title,gs):
    for g in gs:
        r=row(kind,g)
        if pd.isna(r.g1000):print(f'| {title}: {g} | {int(r.games)} | too few | - | - | - | - |');continue
        print(f"| {title}: {g} | {int(r.games)} | {se(r,'g1000')} | {rg(r,'g1000')} | {se(r,'g4x')} | {se(r,'alive300',1)} | {dv(r)} |")
sec('max win, reel-like games only (random sample)','Max win',['under 5,000x','5,000-9,999x','10,000-14,999x','15,000-24,999x','25,000-49,999x','50,000x+'])
sec('volatility (random sample)','Volatility',['SD under 8','8-12','12-17','17-23','23-30','30-45','45+'])
sec('RTP (random sample)','RTP',['under 95.9','96.0','96.1-96.2','96.3-96.4','96.5-96.6','96.7-96.8','over 96.8'])
sec('number of modes, reel-like games only','Modes',['up to 4','5','6','7','8+'])
sec('cheapest price above the normal bet, reel-like games only','Lowest price above 1x',['1.1-2x','2-5x','5-74x','75x+'])
sec('dearest price, reel-like games only','Dearest price',['up to 150x','151-300x','301-500x','501-1,000x','over 1,000x'])
sec('base spins that pay nothing (Sep-Nov 2026)','Empty spins',['under 55%','55-65%','65-72%','72-80%','80-88%','88%+'])
sec('spins that pay back less than the bet (Sep-Nov 2026)','Crumbs',['under 2%','2-8%','8-14%','14-20%','20-30%','30%+']);print()
print('| Released | Games | Passed 1,000 | 5,000 | 10,000 | 4x normal | Middle game, launch players |\n|---|---:|---:|---:|---:|---:|---:|')
for r in R[R.kind=='release month'].itertuples():print(f'| {r.group} | {int(r.games)} | {r.g1000_share:.0f}% | {r.g5000_share:.1f}% | {r.g10000_share:.1f}% | {r.g4x_share:.1f}% | {r.median_launch:.0f} |')
print();print('themes');[print(r.group,int(r.games),se(r,'g1000'),rg(r,'g1000'),se(r,'g4x',1),rg(r,'g4x'),se(r,'g10000',1)) for _,r in R[(R.kind=='theme (name or blind tag)')&R.g1000.notna()].iterrows()]
print('acts');[print(r.group,int(r.games),'' if pd.isna(r.g1000) else se(r,'g1000',1)) for _,r in R[R.kind.str.startswith('main act')].iterrows()]
