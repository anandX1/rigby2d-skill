"""Step 16. Is the act study only an effect of which games had been fetched? Repeat against the randomly drawn rest only, before/after October; then theme x act cells."""
import sys
from actstudy import *
P=[x for x in A if x['hit'] or x['fair']]
G={'comic (any kind)':lambda x:x['tone'] in 'dsf' ,'silly/light comic':lambda x:x['tone']=='s','dark comedy':lambda x:x['tone']=='d','serious dark mood':lambda x:x['tone']=='x','horror theme':lambda x:'H' in x['th'],'flirty theme':lambda x:'A' in x['th'],'job theme':lambda x:'J' in x['th'],'meme/modern':lambda x:'M' in x['th'],'animals':lambda x:'Z' in x['th'],'western':lambda x:'E' in x['th'],'full-reel wild':lambda x:'RW' in x['act'],'numbered wilds or full-reel wild':lambda x:{'RW','WM'}&set(x['act']),'numbers grow on squares':lambda x:'SQ' in x['act'],'collects':lambda x:'CO' in x['act'],'not reels':lambda x:'BU' in x['act'],'character changes board':lambda x:x['who']==1,'character + numbered wilds':lambda x:x['who']==1 and {'RW','WM'}&set(x['act']),'horror comic':lambda x:'H' in x['th'] and x['tone'] in 'dsf','horror serious':lambda x:'H' in x['th'] and x['tone'] not in 'dsf'}
print('all hits against RANDOM rest',sum(x['hit'] for x in P),sum(not x['hit'] for x in P));show([line(n,t,P) for n,t in G.items()])
for nm,f in(('released before 1 Oct 2026',lambda x:x['r']<'2026-10-01'),('released since 1 Oct 2026',lambda x:x['r']>='2026-10-01')):
    q=[x for x in A if f(x)];print('\n'+nm,sum(x['hit'] for x in q),sum(not x['hit'] for x in q));show([line(n,t,q) for n,t in G.items()])
print('\nTheme x act, all games')
TG={'horror/dark serious':lambda x:x['tone']=='x' or('H' in x['th'] and x['tone'] not in 'dsf'),'horror comic':G['horror comic'],'flirty':G['flirty theme'],'myth/fantasy serious':lambda x:({'F','W'}&set(x['th'])) and x['tone'] in 'nw','western+crime':lambda x:{'E','C'}&set(x['th']),'animals comic':lambda x:'Z' in x['th'] and x['tone'] in 'sd','job/modern comic':lambda x:{'J','M'}&set(x['th']) and x['tone'] in 'sd','food/candy':lambda x:'D' in x['th']}
AG={'numbered/full-reel wild':G['numbered wilds or full-reel wild'],'growing squares':G['numbers grow on squares'],'collect':G['collects'],'pays anywhere':lambda x:'PA' in x['act'],'rising number':lambda x:'LD' in x['act'],'character acts':G['character changes board'],'not reels':G['not reels'],'duel':lambda x:'VS' in x['act']}
rows=[]
for a,f in TG.items():
    for b,g in AG.items():
        r=line(a+' + '+b,lambda x:f(x) and g(x))
        if r['hit']+r['rest']>=8:rows.append(r)
show(rows)
