"""Writes clean-timeline.csv: release, every month, every saved day (90 days to 24 Dec 2026) and dated outside events. python -X utf8 clean_timeline.py"""
from clean_daily import *
API='https://stake-engine.com/api/insights/games/'
E=[ # game, date, kind, what, label, source
('coreffect-interactive/angry-balls','2026-01-30','press','win.gg explains the game; no challenge or streamer named','SOURCE','https://win.gg/play-angry-balls-game/'),
('black-coffee-studios/the-kraken','2026-03-30','promo','Stake.us challenges on The Kraken (same game): five prizes, 250 to 500 SC each, 1,875 SC in all','SOURCE','https://next.io/win/us/stake-us-casino-launches-the-kraken-slot-by-black-coffee-with-exclusive-challenges/'),
('mirror-image-gaming/drop-the-boss','2025-07-07','promo','Stake X post with a $1,000 leaderboard (date from the audit link)','SOURCE','https://x.com/Stake/status/1942083537274101864'),
('mirror-image-gaming/drop-the-boss','2026-04-29','press','win.gg reviews the game; names no streamer or promotion','SOURCE','https://win.gg/drop-the-boss-stake-game/'),
('all games','2026-11-26','platform','Stake post-monthly bonus, 07:43 UTC','SOURCE','https://dropsiren.com/stake-bonuses'),
('all games','2026-12-01','platform','Stake monthly bonus','SOURCE','https://dropsiren.com/stake-bonuses'),
('all games','2026-12-11','platform','Stake post-monthly bonus, 07:06 UTC; Stake.us stops new sign-ups the same day','SOURCE','https://dropsiren.com/stake-bonuses')]
if __name__=='__main__':
    P=panel();pl=platform();f=open(os.path.join(R,'clean-timeline.csv'),'w',encoding='utf-8-sig',newline='');w=csv.writer(f)
    w.writerow(['game','date','kind','what happened','players','bets','money bet USD','times own level of the 7 days before, platform swings removed','label','source'])
    n=0
    for k in WIN:
        x=P[k];u=API+k;w.writerow([k,x['released'],'release',f"{x['name']} released",'','','','','MEASURED',u]);i=MONTHS.index(x['released'][:7])
        for m in range(i,36):
            if x['mt'][m] or x['mp'][m]>1:w.writerow([k,MONTHS[m],'month','month total'+(' (24 days)' if m==35 else '')+('' if x['mp'][m]>1 else '; players not published for this month'),x['mp'][m] if x['mp'][m]>1 else '',x['mb'][m],x['mt'][m],'','MEASURED',u]);n+=1
        D=series(k);ds=sorted(D)
        for j,d in enumerate(ds):
            if d not in pl:continue
            b=st.median([D[y]['players']/pl[y] for y in ds[max(0,j-7):j] if y in pl]) if j>=3 else None
            w.writerow([k,d,'day','day total',D[d]['players'],D[d]['bets'],round(D[d]['turnoverUsd']),round(D[d]['players']/pl[d]/b,2) if b else '','MEASURED',u+'?range=90d']);n+=1
        for e in E:
            if e[0]==k:w.writerow([k,e[1],e[2],e[3],'','','','',e[4],e[5]])
    for e in E:
        if e[0]=='all games':w.writerow([*e[:4],'','','','',e[4],e[5]])
    f.close();print('rows',n)
