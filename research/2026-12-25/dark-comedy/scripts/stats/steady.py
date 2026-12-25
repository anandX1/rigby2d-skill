"""Do the main results hold when success means steady daily players after the first two weeks, so that one-off jumps do not count?
s14 = middle (median) daily players on days 14-27, games released 25 Sep - 25 Nov 2026 (daily data reaches back 90 days).
s30 = middle daily players over the last 30 days, games at least 45 days old. A median ignores a jump of a few days.
Only games drawn at random inside their release month. python -X utf8 steady.py -> cache/stats/steady.csv"""
import pickle,sys
from common import *
import numpy as np,pandas as pd,models as M,ties,gametype as GT,untied as U
from mathstats import bh
RUN=False                                              # set True to run from another script
def load():
    d=M.prep(pickle.load(open(os.path.join(C,'master.pkl'),'rb')));D=pickle.load(open(os.path.join(C,'details.pkl'),'rb'))
    s14,s30,jump,last=[],[],[],[]
    ends=[max(z['date'] for z in o['90d']['series']) for o in D.values() if o and o.get('90d') and o['90d'].get('series')];end=pd.Timestamp(pd.Series(ends).mode()[0])
    for k,rd in zip(d.key,d.rdate):
        a=(D.get(k) or {}).get('90d');v14=v30=j=np.nan
        if a and a.get('series') is not None:
            t={pd.Timestamp(z['date']):z['players'] for z in a['series']};full=end-pd.Timedelta(days=1);st=max(rd,full-pd.Timedelta(days=87));x=np.array([t.get(q,0) for q in pd.date_range(st,full)],float);age0=(st-rd).days
            if age0==0 and len(x)>=28:v14=np.median(x[14:28])
            if (full-rd).days>=45 and len(x)>=30:v30=np.median(x[-30:])
            j=0.
            for i in range(3,len(x)):
                b=np.median(x[max(0,i-7):i])
                if x[i]>=1500 and b<500 and x[i]>=5*max(b,1):j=1.;break
        s14.append(v14);s30.append(v30);jump.append(j)
    d['s14'],d['s30'],d['jump']=s14,s30,jump;d['Y_s14']=np.log10(d.s14+.5);d['Y_s30']=np.log10(d.s30+.5);print('last day in the data',end.date(),'| s14 known',d.s14.notna().sum(),'| s30 known',d.s30.notna().sum(),'| jumps',int(np.nansum(jump)));print('jump games:',', '.join(d[d.jump==1].key.tolist())[:900])
    NR=['plinko','pick or number','table','scratch','burst or drop'];tn=pd.Series([GT.by_name(n) for n in d.name],index=d.index);d['p_nonreel']=tn.isin(NR)*1.;d['p_rtp_967']=np.where(d.rtp.between(95.9,96.85),(d.rtp>=96.65)*1.,np.nan);d['p_sd_under_12']=np.where(d.p_sd.notna(),(d.sd<12)*1.,np.nan);d['p_crumbs_under_14']=np.where(d.p_crumbs.notna(),(d.p_crumbs<14)*1.,np.nan);d['p_max_under_5k']=np.where(d.max_win.notna(),(d.max_win<5000)*1.,np.nan)
    M.CTRL['Y_s14']=M.CTRL['Y_s30']=M.CTRL['Y_reach'];M.CTRL['Y_s14h']=M.CTRL['Y_s30h']=M.CTRL['Y_keep'];d['Y_s14h'],d['Y_s30h']=d.Y_s14,d.Y_s30;return d
P=['p_nonreel','p_sd','p_sd_under_12','p_max_win','p_max_under_5k','p_max_under_10k','p_max_50k_plus','p_rtp','p_rtp_967','p_rtp_over_96_8','p_modes','p_buys','p_crumbs','p_crumbs_under_14','p_nothing','p_nothing_90_plus','p_top_price','p_top_price_1000_plus','p_theme_horror','p_theme_myth','p_theme_classic','p_theme_flirty','p_theme_sport','p_theme_meme','p_later_in_week','p_sequel']
def go():
    d=load();f=d[(d.in_fair_sample==1)&(d.launch_players>0)&(d.m>='2025-10')];rows=[];K=['launch, same games','all','within','clean','untied_nopush','small','no jumps','launch size held']
    for o in('s14','s30'):
        z=f[f[o].notna()];print(f'\n{o}: games {len(z)}, small {int((z.small==1).sum())}; middle game {z[o].median()} a day; share with 10+ a day {100*(z[o]>=10).mean():.1f}%, 50+ {100*(z[o]>=50).mean():.1f}%, 200+ {100*(z[o]>=200).mean():.1f}%')
        for p in P:
            x=z[z[p].notna()]
            if p in M.PAGE or p=='p_crumbs_under_14':x=x[(x.released>='2026-09-01')&(x.released<='2026-12-10')&(x.players_all>=100)]
            y='Y_'+o;R={'launch, same games':M.one(x,'Y_reach',p),'all':M.one(x,y,p),'within':M.one(x,y,p,True),'clean':M.one(x[x.clean==1],y,p),'untied_nopush':M.one(x[x.untied_nopush==1],y,p),'small':M.one(x[x.small==1],y,p),'no jumps':M.one(x[x.jump!=1],y,p),'launch size held':M.one(x,y+'h',p)}
            rows.append((o,p,R))
    ok=[i for i,(o,p,R) in enumerate(rows) if R['all']];q=dict(zip(ok,bh([rows[i][2]['all']['p'] for i in ok])));out=[]
    print('\n'+f'{"outcome parameter":32}'+' | '.join(['q','step']+K))
    for i,(o,p,R) in enumerate(rows):
        t=lambda r:'-' if not r else f"{r['eff']:+.0f}%({r['lo']:+.0f},{r['hi']:+.0f}) p{r['p']:.3f} n{r['n']}"
        a=R['all'];print(f'{o} {p:28}',f"{q[i]:.3f}" if i in q else '-','|',(a or {}).get('step','-'),(a or {}).get('yes',''),'|',' | '.join(t(R[k]) for k in K))
        for k in K:
            if R[k]:out.append(dict(outcome=o,parameter=p,run=k,q_all=q.get(i),**R[k]))
    pd.DataFrame(out).to_csv(os.path.join(C,'steady.csv'),index=False,encoding='utf-8-sig')
    # failure table: untied studios without an earlier hit, share with 10+ / 30+ / 100+ steady players a day
    u0=U.load()
    for c in('s14','s30','jump','p_nonreel'):u0[c]=d[c].reindex(u0.index).values if (u0.key.values==d.key.values).all() else u0.key.map(d.set_index('key')[c])
    u=U.prep(u0,False);u=u[u.in_fair_sample==1].copy()
    for o in('s14','s30'):
        for h in(5,20,100):u[f'{o}_{h}']=np.where(u[o].notna(),(u[o]>=h)*1.,np.nan)
    U.OUTS=['s14_5','s14_20','s14_100','s30_5','s30_20','s30_100','g1000'];T=[]
    def cut(col,e,l,name,base=True):
        b=pd.cut(u[col],e,labels=l,right=False);ba=u[col].notna()&base
        for v in l:U.table(u,(b==v),f'{name} {v}',ba,T,'steady')
    single=(u.n_base.isna())|(u.n_base<=1);pg=(u.released>='2026-09-01')&(u.players_all>=100)
    U.table(u,u.p_nonreel==1,'non-reel types',None,T,'steady');U.table(u,u.p_nonreel==0,'all other games',None,T,'steady')
    cut('sd',[0,8,12,17,23,30,45,999],['<8','8-12','12-17','17-23','23-30','30-45','45+'],'SD',single);cut('max_win',[0,5000,10000,15000,25000,50000,1e9],['<5k','5-10k','10-15k','15-25k','25-50k','50k+'],'max win');cut('rtp',[0,95.85,96.05,96.25,96.45,96.65,96.85,101],['<95.9','96.0','96.1-2','96.3-4','96.5-6','96.7-8','>96.8'],'RTP')
    cut('n_modes',[0,5,6,7,8,99],['<=4','5','6','7','8+'],'modes',pg);cut('base_crumbs_pct',[0,8,14,20,30,101],['<8','8-14','14-20','20-30','30+'],'crumbs',pg&(u.n_base==1));cut('base_nothing_pct',[0,55,65,72,80,88,101],['<55','55-65','65-72','72-80','80-88','88+'],'empty',pg&(u.n_base==1))
    for t in('horror','myth','flirty','sport','meme','classic','crime'):U.table(u,u.theme==t,'theme '+t,None,T,'steady')
    print('\nUNTIED, no earlier hit, random sample. seen/expected of n, ratio (95%)')
    for r in T:
        if 's14_5' not in r:print(f"{r['group']:20} {r['games']} too few");continue
        g=lambda k:f"{r[k]}/{r[k+'_exp']:.1f} of {r[k+'_n']} {r[k+'_ratio']:.2f}({r[k+'_lo']:.2f}-{r[k+'_hi']:.2f})" if r[k+'_n'] else '-'
        print(f"{r['group']:20} {r['games']:4} | d14-27: 5+ {g('s14_5')} ; 20+ {g('s14_20')} ; 100+ {r['s14_100']}/{r['s14_100_exp']:.1f} || last 30 days: 5+ {g('s30_5')} ; 20+ {g('s30_20')} ; 100+ {r['s30_100']}/{r['s30_100_exp']:.1f}")
    pd.DataFrame(T).to_csv(os.path.join(C,'steady_failure.csv'),index=False,encoding='utf-8-sig')
if __name__=="__main__" or RUN:go()
