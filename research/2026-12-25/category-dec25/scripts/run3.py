from analyse import *
for n,rx in {'swipe':r'match-?win|swipe','tongue':r'tongue|frog','capsule':r'gacha|capsule|gashapon|rolly|claw','merge':r'\bmerge','drop-the-X':r'\bdrop the\b','shoot':r'shoot|sniper|bounty|hunter','drive/run':r'car run|\bdrive\b|crossing|chicken road','mine-dig':r'mine ?drop|crazy mine|\bdig\b'}.items():
    q=sorted([e for e in P if e['released'] and re.search(rx,e['name'],re.I)],key=lambda e:e['released'])
    print('\n',n,len(q),'since Sep',sum(e['released']>='2026-09-01' for e in q),'| >=1000 players:',[(e['released'],e['name'][:30],e['studio'][:14],e['players']) for e in q if e['players']>=1000][:14])
    print('   first 4:',[(e['released'],e['name'][:30],e['players']) for e in q[:4]])
for k in ('coban/rolly','paperclip/dragonspire-matchwin','coreffect-interactive/candy-swipe','twist/40-tongue-game','vandal/hard-hat-havoc'):
    d=D[k];dd=[x['players'] for x in d['days']];s=stay(k)
    print(k,PD[k]['released'],len(dd),'first7',round(st.mean(dd[:7])),'last7',round(st.mean(dd[-7:])),'days/pl',round(s[0],2),'bets/pl',round(s[1]),'adj',[round(x,2) for x in adj(PD[k])])
