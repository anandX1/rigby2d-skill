"""Adds the timed offers, the New Releases weeks and the twin games to clean-timeline.csv (run after clean_timeline.py). python -X utf8 clean_timeline_add.py"""
from clean_newrow2 import *
import csv
API='https://stake-engine.com/api/insights/games/'
if __name__=='__main__':
    p=os.path.join(R_,'clean-timeline.csv') if 'R_' in globals() else r'F:\stake\docs\research\dark-comedy\clean-timeline.csv'
    have=open(p,encoding='utf-8-sig').read()
    rows=[]
    for k,d,n in(('black-coffee-studios/clash-of-freedom','2026-11-30',0),('laser-pvp/outlaw-coast','2026-11-30',0),('vandal/hard-hat-havoc','2026-12-01',0),('maskon/mummy-issues','2026-12-01',0),('madlab-gaming/mummy-mayhem','2026-12-03',0),('clover-labs/hellglaive','2026-12-07',0),('wild-goose/golem-mine','2026-12-08',0)):
        g=k if k in D else next((z for z in D if z.split('/')[0]==k.split('/')[0] and z.split('/')[1][:5]==k.split('/')[1][:5]),None)
        if not g:print('not found',k);continue
        i=(dt.date.fromisoformat(d)-d0).days;t=D[g][2];rows.append([g,d,'timed offer','one-week jump starts; days 1-8: '+' '.join(map(str,t[i:i+8]))+'; days 9-11: '+' '.join(map(str,t[i+8:i+11])),t[i],'','',round(t[i]/max(st.median(t[max(0,i-7):i]),1),1),'MEASURED shape, cause LIKELY',API+g+'?range=30d'])
    for g in('mirror-image-gaming/drop-the-neta','mirror-image-gaming/drop-the-neta-diwali'):
        g=g if g in P else next((z for z in P if z.startswith('mirror-image') and 'diwali' in (P[z]['name'] or '').lower()),None)
        if not g:continue
        x=P[g];rows.append([g,x['released'],'release',f"{x['name']} released: same maths table as Drop the Boss",'','','','','MEASURED',API+g])
        for m in range(MONTHS.index(x['released'][:7]),36):
            if x['mp'][m]>1:rows.append([g,MONTHS[m],'month','month total'+(' (24 days)' if m==35 else ''),x['mp'][m],x['mb'][m],x['mt'][m],'','MEASURED',API+g])
    if 'timed offer' in have:print('already added')
    else:
        with open(p,'a',encoding='utf-8',newline='') as f:csv.writer(f).writerows(rows)
        print('added',len(rows))
