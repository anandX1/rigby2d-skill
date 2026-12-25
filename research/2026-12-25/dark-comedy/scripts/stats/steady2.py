"""Second half of steady.py: daily visits over the last 30 days (sum of daily players), known for EVERY game, games at least 45 days old, so days 0-14 never count.
Settings: random sample. Themes and types: every game. python -X utf8 steady2.py -> cache/stats/steady2.csv, steady2_failure.csv"""
import steady as Z,sys
from steady import *
def go2():
    d=load();d['v30']=pd.to_numeric(d.daysum_30d,errors='coerce').fillna(0);old=(d.age_days>=45)&(d.launch_players>0)&(d.m>='2025-10');d['Y_v30']=np.where(old,np.log10(d.v30+1),np.nan);d['Y_v30h']=d.Y_v30
    M.CTRL['Y_v30']=M.CTRL['Y_reach'];M.CTRL['Y_v30h']=M.CTRL['Y_keep']
    print('games 45+ days old',int(old.sum()),'| daily visits last 30 days: middle',d.v30[old].median(),'| 5+ a day',round(100*(d.v30[old]>=150).mean(),1),'% 20+',round(100*(d.v30[old]>=600).mean(),1),'% 100+',round(100*(d.v30[old]>=3000).mean(),1),'%')
    names={c for c in P if c.startswith('p_theme_')}|{'p_nonreel','p_later_in_week','p_sequel'};K=['launch, same games','all','within','clean','untied_nopush','small','small_within','no jumps','launch size held'];rows=[]
    for p in P:
        x=d[d.Y_v30.notna()&d[p].notna()]
        if p not in names:x=x[x.in_fair_sample==1]
        if p in M.PAGE or p=='p_crumbs_under_14':x=x[(x.released>='2026-09-01')&(x.players_all>=100)]
        y='Y_v30';s=x[x.small==1];rows.append((p,{'launch, same games':M.one(x,'Y_reach',p),'all':M.one(x,y,p),'within':M.one(x,y,p,True),'clean':M.one(x[x.clean==1],y,p),'untied_nopush':M.one(x[x.untied_nopush==1],y,p),'small':M.one(s,y,p),'small_within':M.one(s,y,p,True),'no jumps':M.one(x[x.jump!=1],y,p),'launch size held':M.one(x,y+'h',p)}))
    ok=[i for i,(p,R) in enumerate(rows) if R['all']];q=dict(zip(ok,bh([rows[i][1]['all']['p'] for i in ok])));out=[];print(f'{"parameter":24} q | step | '+' | '.join(K))
    t=lambda r:'-' if not r else f"{r['eff']:+.0f}%({r['lo']:+.0f},{r['hi']:+.0f}) p{r['p']:.3f} n{r['n']}"
    for i,(p,R) in enumerate(rows):
        a=R['all'] or {};print(f'{p:24}',f"{q[i]:.3f}" if i in q else '-','|',a.get('step','-'),a.get('yes',''),'|',' | '.join(t(R[k]) for k in K))
        out+=[dict(outcome='visits last 30 days',parameter=p,run=k,q_all=q.get(i),**R[k]) for k in K if R[k]]
    pd.DataFrame(out).to_csv(os.path.join(C,'steady2.csv'),index=False,encoding='utf-8-sig')
    print('\nJOINT: each setting with the others held')
    d['Y_J']=d.Y_s14;d['Y_JV']=d.Y_v30
    for y,b in(('Y_J','days 14-27'),('Y_JV','last 30 days')):
        for cols,pg in((['p_sd','p_max_win','p_rtp_967'],False),(['p_sd','p_max_win','p_rtp_967','p_modes','p_crumbs'],True)):
            x=d[(d.in_fair_sample==1)&d[y].notna()&d[cols].notna().all(axis=1)]
            if pg:x=x[(x.released>='2026-09-01')&(x.players_all>=100)]
            for lab,z in(('all',x),('untied',x[x.untied_nopush==1]),('small',x[x.small==1])):
                o=[]
                for c in cols:M.CTRL[y]=M.CTRL['Y_reach']+[k for k in cols if k!=c];o.append(c[2:]+' '+t(M.one(z,y,c)))
                print(b,lab,'|',' ; '.join(o))
    u0=U.load();same=(u0.key.values==d.key.values).all()
    for c in('v30','jump','p_nonreel'):u0[c]=d[c].values if same else u0.key.map(d.set_index('key')[c]).values
    u=U.prep(u0,False);a=u.age_days>=45
    for h in(5,20,100):u[f'v{h}']=np.where(a,(u.v30>=30*h)*1.,np.nan)
    U.OUTS=['v5','v20','v100','g1000'];T=[];fs=u.in_fair_sample==1;single=(u.n_base.isna())|(u.n_base<=1);pg=(u.released>='2026-09-01')&(u.players_all>=100)&fs
    def cut(col,e,l,name,base):
        b=pd.cut(u[col],e,labels=l,right=False)
        for v in l:U.table(u,(b==v),f'{name} {v}',u[col].notna()&base&a,T,'steady')
    U.table(u,(u.p_nonreel==1),'non-reel types',a,T,'steady');U.table(u,(u.p_nonreel==0),'all other games',a,T,'steady')
    R=u.p_nonreel==0
    cut('sd',[0,8,12,17,23,30,45,999],['<8','8-12','12-17','17-23','23-30','30-45','45+'],'SD',single&fs&R);cut('max_win',[0,5000,10000,15000,25000,50000,1e9],['<5k','5-10k','10-15k','15-25k','25-50k','50k+'],'max win',fs&R);cut('rtp',[0,95.85,96.05,96.25,96.45,96.65,96.85,101],['<95.9','96.0','96.1-2','96.3-4','96.5-6','96.7-8','>96.8'],'RTP',fs&R)
    cut('n_modes',[0,5,6,7,8,99],['<=4','5','6','7','8+'],'modes',pg&R);cut('base_crumbs_pct',[0,8,14,20,30,101],['<8','8-14','14-20','20-30','30+'],'crumbs',pg&R&(u.n_base==1));cut('base_nothing_pct',[0,55,65,72,80,88,101],['<55','55-65','65-72','72-80','80-88','88+'],'empty',pg&R&(u.n_base==1))
    for k in('horror','myth','flirty','sport','meme','classic','crime','animal','food'):U.table(u,(u.theme==k),'theme '+k,a,T,'steady')
    print('\nUNTIED, no earlier hit, 45+ days old: average daily players over the last 30 days, seen/expected of n, ratio (95%)')
    for r in T:
        if 'v5' not in r:print(f"{r['group']:20} {r['games']} too few");continue
        g=lambda k:f"{r[k]}/{r[k+'_exp']:.1f} of {r[k+'_n']} {r[k+'_ratio']:.2f}({r[k+'_lo']:.2f}-{r[k+'_hi']:.2f}) p{r[k+'_p']:.3f}"
        print(f"{r['group']:20} {r['games']:4} | 5+ {g('v5')} | 20+ {g('v20')} | 100+ {r['v100']}/{r['v100_exp']:.1f} | launch 1,000+ {r['g1000']}/{r['g1000_exp']:.0f}")
    pd.DataFrame(T).to_csv(os.path.join(C,'steady2_failure.csv'),index=False,encoding='utf-8-sig')
go2()
