from analyse import *
print('age-band medians (days/player, bets/player), n:',{b:(round(BM[b][0],2),round(BM[b][1]),len(base[b])) for b in BM})
print('top players range',top[0]['players'],top[-1]['players'],'rnd median',st.median(e['players'] for e in rnd),'mid',st.median(e['players'] for e in rnd if e['group']=='mid'),'low',st.median(e['players'] for e in rnd if e['group']=='low'))
print('released<=30d top',sum(age(e)<=30 for e in top),'rnd',sum(age(e)<=30 for e in rnd))
table('LOOK',lk('look'));table('CARTOON merged',lambda e:'cartoon' if 'cartoon' in look[e['k']]['look'] else 'not cartoon')
table('FACE',lk('face'));table('CAST',lk('cast'));table('COLOUR',lk('colour'))
table('MECHANIC',lambda e:M.get(e['k'],('unknown',))[0])
