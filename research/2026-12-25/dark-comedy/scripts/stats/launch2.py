"""Part 2b: daily launch curves, the two kinds of launch, and the best 10% of small-studio games. Needs master.pkl and details.pkl."""
import pickle
from common import *
import numpy as np,pandas as pd
from mathstats import *
d=pickle.load(open(os.path.join(C,'master.pkl'),'rb'));D=pickle.load(open(os.path.join(C,'details.pkl'),'rb'));END=pd.Timestamp('2026-12-24')
d['band']=np.where(d.studio_band=='top25','1 top 25',np.where(d.studio_band=='26-100','2 rank 26-100','3 small'))
def curve(k,rel,L=85):
    a=(D.get(k) or {}).get('90d');full=(END-rel).days-1
    if not a:return None
    s={(pd.Timestamp(z['date'])-rel).days:z['players'] for z in a['series']};x=np.full(L,np.nan);m=min(L,full+1);x[:m]=[s.get(i,0) for i in range(m)];return x
f=d[(d.released>='2026-09-25')&(d.released<='2026-11-25')&(d.in_fair_sample==1)];X={k:curve(k,r) for k,r in zip(f.key,f.rdate)};f=f[[X[k] is not None for k in f.key]]
print('FAIR SAMPLE with daily data, released 25 Sep - 25 Nov:',len(f),f.band.value_counts().to_dict())
print('\nDaily players, median (25-75, 90th) by studio band')
for b,x in f.groupby('band'):
    A=np.array([X[k] for k in x.key])
    for t in(0,1,2,3,5,7,10,14,21,28,42,56):
        v=A[:,t];v=v[~np.isnan(v)]
        if len(v)>=12:q=np.percentile(v,[25,50,75,90]);print(b,'day',t,'n',len(v),f'{q[1]:.0f} ({q[0]:.0f}-{q[2]:.0f}, {q[3]:.0f})')
    s=x.half_life_days.dropna();print(b,'half-life days, median (25-75)',np.percentile(s,[50,25,75]),'n',len(s),'| settled share (days 14-27 / days 1-7)',np.round(np.nanpercentile(x.settled_share,[25,50,75,90]),2),'| days per player life',np.round(np.nanpercentile(x.days_per_player_life,[25,50,75,90]),2))
# --- two kinds of launch
print('\nTWO KINDS OF LAUNCH, small studios, best of days 0-2')
s=f[f.small==1].copy();h=np.histogram(np.log10(s.day0_2_best+1),bins=np.arange(0,4.21,.3));print([(f'{10**a:.0f}-{10**b:.0f}',int(n)) for n,a,b in zip(h[0],h[1],h[1][1:])])
a=d[(d.small==1)&(d.m>='2026-04')&(d.m<='2026-11')].copy();cut={'2026-04':0,'2026-05':0,'2026-06':0,'2026-07':0,'2026-08':0,'2026-09':0};a['spike']=(a.launch_players>=700)*1
print('share of small-studio releases with 700+ launch players by week');w=a.groupby(a.rdate.dt.to_period('W')).spike.agg(['size','mean']);print(' '.join(f"{str(i)[:10]}:{r['mean']:.0%}(n{int(r['size'])})" for i,r in w.iterrows()))
o=a[(a.m>='2026-10')].sort_values('rdate').copy();o['prev']=o.groupby('studio').spike.shift(1);t=o[o.prev.notna()];print('Oct-Nov: chance of a spike after a studio\'s previous game spiked',f"{t[t.prev==1].spike.mean():.0%} (n={int((t.prev==1).sum())})",'after it did not',f"{t[t.prev==0].spike.mean():.0%} (n={int((t.prev==0).sum())})",'first game in the window',f"{o[o.prev.isna()].spike.mean():.0%}")
for c,l in(('studio_games_before','games before'),('rtp','rtp'),('max_win','max win')):print('spike vs none, median',l,o[o.spike==1][c].median(),o[o.spike==0][c].median())
sm=o[o.in_fair_sample==1];print('after the spike: players on days 14-27, median, spike',sm[sm.spike==1].settled_avg_players.median(),'n',sm[sm.spike==1].settled_avg_players.notna().sum(),'none',sm[sm.spike==0].settled_avg_players.median(),'n',sm[sm.spike==0].settled_avg_players.notna().sum())
sb=d[(d.small==1)&d.key.isin(D)];sb=sb[(sb.released>='2026-09-25')&(sb.released<='2026-11-25')&(sb.launch_players>=700)&sb.settled_avg_players.notna()];print('small games 700+ launch with daily data',len(sb),'day0-2 best median',sb.day0_2_best.median(),'week-1 avg',sb.week1_avg_players.median(),'days 14-27',np.round(np.percentile(sb.settled_avg_players,[25,50,75,90,95]),1),'days per player',np.round(sb.days_per_player_life.median(),2))
# --- best 10% of small-studio games
print('\nBEST 10% OF SMALL-STUDIO GAMES, by launch players against all small-studio games of the same month')
z=d[(d.small==1)&(d.m>='2025-10')&(d.m<='2026-11')].copy();z['r']=z.groupby('m').launch_players.rank(pct=True);z['top']=z.r>.9;print('games',len(z),'top',int(z.top.sum()),'threshold by month',z[z.top].groupby('m').launch_players.min().round().astype(int).to_dict())
def line(lab,a,b,fm='{:.2f}'):print(f'{lab:40} top {fm.format(a)}  rest {fm.format(b)}')
for c in('month2_share','month3_share','month6_share','days_per_player_30d','bets_per_player','avg_bet_usd','studio_games_before'):line(c+' median',z[z.top][c].median(),z[~z.top][c].median(),'{:.3f}')
z=z.sort_values('rdate');z['e']=z.groupby('studio').top.transform(lambda s:s.astype(float).shift(1).fillna(0).cummax());line('share from a studio with an earlier top game',z[z.top].e.mean(),z[~z.top].e.mean())
line('studios with no earlier game',(z[z.top].studio_games_before==0).mean(),(z[~z.top].studio_games_before==0).mean())
for c in('sequel_link','sequel_mark','big_number_name','name_words'):line(c+' mean',z[z.top][c].mean(),z[~z.top][c].mean())
print('median players in the last full month (Nov) for games released Apr-Aug: top',np.median([int(s.split(';')[-2]) for s in z[z.top&(z.m>='2026-04')&(z.m<='2026-08')].monthly_players]),'rest',np.median([int(s.split(';')[-2]) for s in z[~z.top&(z.m>='2026-04')&(z.m<='2026-08')].monthly_players]))
big=z.sort_values('reach_vs_normal',ascending=False).head(40);print(big[['name','studio','released','launch_players','reach_vs_normal','month2_share','days_per_player_30d','players_30d','rtp','max_win','theme','clean']].round(2).to_string())
kept=z[(z.launch_players>=2000)&(z.m<='2026-09')&(z.clean==1)].sort_values('month2_share',ascending=False).head(25);print('\nsmall games that KEPT players best (2,000+ launch, released by Sep, clean)');print(kept[['name','studio','released','launch_players','month2_share','month3_share','days_per_player_30d','players_30d','bets_per_player','rtp','max_win','theme']].round(2).to_string())
# last month audience for every small game
y=z[(z.m<='2026-09')];print('\nsmall games released Oct25-Sep26 still with 1,000+ players in Nov:',sum(int(s.split(';')[-2])>=1000 for s in y.monthly_players),'of',len(y))

# --- who still gets the day-one crowd
print('\nWHO STILL GETS THE DAY-ONE CROWD: small studios, Oct-Nov 2026, share with 700+ launch players');q=o.copy();rk=q.studio_rank_release
q['rb']=np.select([rk<=200,rk<=400,rk<=800,rk>800],['101-200','201-400','401-800','801+'],np.where(q.studio_games_before==0,'first game ever','no turnover last month'))
f2=lambda v:f"{v.mean():.0%} (n{len(v)})"
for c in('rb','week_slot','weekday'):print(c,{k:f2(v) for k,v in q.groupby(c).spike})
print('slot x previous',{k:f2(v) for k,v in q[q.prev.notna()].groupby(['prev','week_slot']).spike})
q['first_seen']=q.groupby('studio').rdate.transform('min');al=d.groupby('studio').rdate.min();q['debut']=q.studio.map(al).dt.strftime('%Y-%m');print('by month the studio debuted',{k:f2(v) for k,v in q.groupby('debut').spike})
print('number of small games per week with the crowd',{str(k)[:10]:int(v) for k,v in a.groupby(a.rdate.dt.to_period('W')).spike.sum().items()});allw=d[(d.m>='2026-04')&(d.m<='2026-11')];print('same, all studios',{str(k)[:10]:int(v) for k,v in (allw.launch_players>=700).groupby(allw.rdate.dt.to_period('W')).sum().items()})
def d0(k,rel):
    a=(D.get(k) or {}).get('90d')
    if not a:return None
    s=sorted(a['series'],key=lambda z:-z['players'])[:1];return (s[0]['players'],s[0]['bets']/max(1,s[0]['players']),s[0]['turnoverUsd']/max(1,s[0]['bets']),(pd.Timestamp(s[0]['date'])-rel).days) if s else None
for sp in(1,0):
    v=[d0(k,r) for k,r in zip(q[q.spike==sp].key,q[q.spike==sp].rdate)];v=np.array([x for x in v if x],float);print('best day, spike' if sp else 'best day, no spike','n',len(v),'median players, bets per player, average bet, day number',np.round(np.median(v,0),2),'share on day 0/1',round((v[:,3]<=1).mean(),2))
both=q.groupby('studio').spike.agg(['size','sum']);both=both[(both['size']>=4)];print('studios with 4+ games in Oct-Nov: never',int((both['sum']==0).sum()),'always',int((both['sum']==both['size']).sum()),'mixed',int(((both['sum']>0)&(both['sum']<both['size'])).sum()),'expected mixed if pure luck',round(float(np.sum(1-.2**0*(1-q.spike.mean())**both['size']-q.spike.mean()**both['size'])),0))
