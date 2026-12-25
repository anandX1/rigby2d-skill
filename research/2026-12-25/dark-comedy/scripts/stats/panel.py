"""Census panel: one row per listed game (13,785), monthly players / turnover / bets, and the studio's standing at release."""
import numpy as np,pandas as pd,glob,sys
from common import *
MON=[f'{y}-{m:02d}' for y in(2024,2025,2026) for m in range(1,13)]
def load():
    P=census();T={'turnover':{},'bets':{}}
    for c in T:
        for f in sorted(glob.glob(os.path.join(C,f'rank_{c}_p*.json'))):
            for e in J(f)['games']:T[c][e['team']['slug']+'/'+e['game']['slug']]=e['trend']
    ks=[k for k in P if P[k].get('all') and k in T['turnover'] and k in T['bets']]
    pl=np.array([P[k]['all']['trend'] for k in ks],float);tu=np.array([T['turnover'][k] for k in ks],float);be=np.array([T['bets'][k] for k in ks],float)
    d=pd.DataFrame(dict(key=ks,name=[P[k]['name'] for k in ks],studio=[P[k]['studio'] for k in ks],studio_name=[P[k]['studio_name'] for k in ks],released=[P[k]['released'] for k in ks],
        players_all=[P[k]['all']['p'] for k in ks],bets_all=[P[k]['all']['b'] for k in ks],turnover_all=[P[k]['all']['t'] for k in ks],
        players_30d=[P[k].get('30d',{}).get('p',0) for k in ks],bets_30d=[P[k].get('30d',{}).get('b',0) for k in ks],turnover_30d=[P[k].get('30d',{}).get('t',0) for k in ks],
        daysum_30d=[sum(P[k].get('30d',{}).get('trend') or [0]) for k in ks]))
    d['rdate']=pd.to_datetime(d.released,errors='coerce');d['m']=d.released.str[:7]
    d['mi']=[MON.index(x) if x in MON else -1 for x in d.m]
    # studio standing: turnover in the calendar month BEFORE release (never uses the game's own result)
    st=pd.DataFrame(tu,columns=range(36)).groupby(d.studio.values).sum();rk=st.rank(ascending=False,method='min')
    prev=[(st.at[s,i-1] if i>0 else 0) for s,i in zip(d.studio,d.mi)];d['studio_prev_turnover']=prev
    d['studio_rank_release']=[rk.at[s,i-1] if i>0 and p>0 else np.nan for s,i,p in zip(d.studio,d.mi,prev)]
    sp=pd.DataFrame(pl,columns=range(36)).groupby(d.studio.values).sum();d['studio_prev_players']=[(sp.at[s,i-1] if i>0 else 0) for s,i in zip(d.studio,d.mi)]
    d=d.sort_values(['rdate','key']);o=d.index.values;pl,tu,be=pl[o],tu[o],be[o];d=d.reset_index(drop=True)
    # games the studio had released on an earlier date; same-day releases do not count
    d['studio_games_before']=d.groupby('studio').rdate.rank(method='min')-1
    d['week']=((d.rdate-pd.Timestamp('2025-01-03')).dt.days//7)   # Friday weeks, as New Releases uses
    d['nth_in_week']=d.groupby(['studio','week']).cumcount()+1;d['studio_games_in_week']=d.groupby(['studio','week']).key.transform('size')
    return d,pl,tu,be
if __name__=='__main__':
    d,pl,tu,be=load();print(len(d));print('turnover trend / total',np.nanmedian(tu.sum(1)/d.turnover_all.clip(1)),'bets',np.nanmedian(be.sum(1)/d.bets_all.clip(1)))
    print('players by month',dict(zip(MON[16:],pl.sum(0)[16:].astype(int))))
    r=d.studio_rank_release;print('rank at release: top25',(r<=25).sum(),'26-100',((r>25)&(r<=100)).sum(),'101-500',((r>100)&(r<=500)).sum(),'500+',(r>500).sum(),'no earlier turnover',r.isna().sum())
    d['band']=np.select([r<=25,r<=100,r<=500,r>500],['a top25','b 26-100','c 101-500','d 500+'],'e none')
    g=d[(d.m>='2025-10')&(d.m<='2026-11')];x=g.assign(L=np.maximum(pl[g.index,g.mi],pl[g.index,np.minimum(g.mi+1,35)]))
    print(x.pivot_table(index='m',columns='band',values='L',aggfunc=['median','size']).round(0).to_string())
    print(d.studio_games_before.describe());print(d.sort_values('studio_rank_release').groupby('m').studio.first())
