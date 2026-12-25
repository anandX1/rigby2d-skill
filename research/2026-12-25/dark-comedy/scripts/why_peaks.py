"""Peaks: daily players vs the median of the 7 days around (previous 7), after dividing by the platform total and by the median of old (>120 day) games in the set."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from why_an import *
import datetime as dt
s=json.load(open(fn('summary?range=90d'),encoding='utf8'));pl={x['date']:x['players'] for x in s['series']}
if __name__=='__main__':
    wd=['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
    # platform days above their previous-7 median
    ds=sorted(pl)
    print('PLATFORM peaks',[(d,wd[dt.date.fromisoformat(d).weekday()],pl[d],round(pl[d]/st.median([pl[x] for x in ds[max(0,i-7):i]]),2)) for i,d in enumerate(ds) if i>3 and pl[d]/st.median([pl[x] for x in ds[max(0,i-7):i]])>1.09])
    for k in W+['twist/46-clock','evoslot/pumpoween','coreffect-interactive/bouncy-skelly','twist/31_97','twist/39-fish','paperclip/lazy-viking','paperclip/lazy-pirate','donut-gaming/rack-city-riches','evoslot/deadly-duels','valkyrie/tiki-wiki-wild','donut-gaming/gym-rat']:
        D=daily(k);D={d:v for d,v in D.items() if d in pl and v['players']};ds=sorted(D);out=[]
        for i,d in enumerate(ds):
            if i<2:continue
            prev=ds[max(0,i-7):i];b=st.median([D[x]['players']/pl[x] for x in prev]);r=D[d]['players']/pl[d]/b
            if r>1.17 and D[d]['players']>200:out.append(f"{d} {wd[dt.date.fromisoformat(d).weekday()]} {D[d]['players']} x{r:.2f}")
        print('\n##',k);print('  '+'; '.join(out))
        # turnover spikes
        o=[]
        for i,d in enumerate(ds):
            if i<4:continue
            prev=ds[max(0,i-7):i];b=st.median([D[x]['turnoverUsd'] for x in prev])
            if D[d]['turnoverUsd']>2*b and D[d]['turnoverUsd']>1e5:o.append(f"{d} ${D[d]['turnoverUsd']/1e6:.2f}M x{D[d]['turnoverUsd']/b:.1f} avg ${D[d]['turnoverUsd']/D[d]['bets']:.2f}")
        print('  TURN '+'; '.join(o))
