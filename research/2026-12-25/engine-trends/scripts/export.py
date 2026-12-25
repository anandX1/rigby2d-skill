"""Step 24. scored-games.csv: one row per game with the fair score, the flags and every tag."""
import csv,json,re,collections as C
from names import norm
from traits_def import T
from robust import Q,D as RTP,H as HAND,NM
from flags import *
from case200 import TH,TN,AC
FX={(z:=json.loads(l))['k']:z['reach'] for l in open('../cache/scored_fix.jsonl',encoding='utf8')}
sid={}
for f in('sample','sample_top'):
    for s in json.load(open(f'../cache/{f}.json',encoding='utf8')):sid[s['k']]=HAND.get(s['id'],'')
tx={}
import actstudy as A2
for x in A2.T+A2.R200:tx[x['k']]=x
cs={r['k']:r['case'] for r in json.load(open('../cache/case200.json',encoding='utf8'))}
RX={t:re.compile(r) for t,r in T.items() if r};n=0
with open('../scored-games.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f);w.writerow('key,name,studio,released,players_all_time,players_30d,studio_rank_before_release,earlier_games_of_studio,first_of_its_release_week,normal_players_of_peers,times_normal,fair_score_0_100,hit_top_tenth,fair_score_corrected,hit_corrected,staying_score_0_100,late_score_0_100,tie_creator,tie_stake_house,unexplained_shared_push,special_rtp,odd_betting_pattern,untied_small,name_groups_exact_words,name_tag_by_hand,text_theme,text_tone,text_act,text_character_changes_board,best100_or_control'.split(','))
    for x in sorted(Q.values(),key=lambda x:(-x['reach'],-x['x'])):
        r=RTP.get(x['k']);bp=x['b']/max(x['p'],1);ab=x['t']/max(x['b'],1);odd=x['p']>=200 and (bp>1340 or (bp>700 and ab<.10));z=tx.get(x['k']);nm=norm(x['n']);g=lambda v,d=1:'' if v is None else round(v,d)
        w.writerow([x['k'],x['n'],x['sn'],x['r'],x['p'],x.get('p30') if x.get('p30') is not None else '','' if x['srank']==9999 else x['srank'],x['nprior'],int(bool(x['firstwk'])),g(x['norm'],0),g(x['x'],2),g(x['reach'],1),int(x['reach']>=90),g(FX[x['k']],1),int(FX[x['k']]>=90),g(x['stay_pct'],0),g(x['late_pct'],0),int(x['s'] in CREATOR),int(x['s'] in HOUSE),int(x['s'] in PUSH),int(bool(r and r<2 and (r>.968 or r<.955))),int(odd),int(x['s'] not in ALL and x['srank']>50),' '.join(t for t,c in RX.items() if c.search(nm)),'/'.join(NM[c] for c in sid.get(x['k'],'') if c in NM),'/'.join(TH.get(c,'') for c in z['th']) if z else '',TN.get(z['tone'],'') if z else '','; '.join(AC.get(a,a) for a in z['act']) if z else '',z['who'] if z else '',{1:'best100',0:'control'}.get(cs.get(x['k']),'')]);n+=1
print(n,'rows; with text tags',len(tx),'hand name tags',len(sid))
