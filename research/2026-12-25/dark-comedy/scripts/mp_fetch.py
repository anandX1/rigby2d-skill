"""10-MATHS-PROVEN step 1. Official Insights facts + public circus.fyi demo page text for the proven games and their siblings.
Only the public page is read; its /api/ is closed to programs and is not touched. Resumable. python -X utf8 mp_fetch.py"""
import json,os,re,time,html,urllib.request
H=os.path.dirname(os.path.abspath(__file__));C=os.path.join(H,'../cache/maths');os.makedirs(C+'/pages',exist_ok=True);os.makedirs(C+'/insights',exist_ok=True)
WIN=['donut-gaming/ganja-snail','twist/40-tongue-game','paperclip/lazy-vampire','twist/48-bank-basher-2','valkyrie/odins-vault','evoslot/haunted_duels','coreffect-interactive/candy-swipe','paperclip/midas-squares','donut-gaming/rack-city-baddies','mirror-image-gaming/drop-the-boss-2-maralago']
SIB=['donut-gaming/cattle-clash','donut-gaming/gym-rat','twist/46-clock','paperclip/toon-biker','twist/58-samurai-dogs-2','valkyrie/tiki-wiki-wild','evoslot/pumpoween','coreffect-interactive/bouncy-skelly','paperclip/zephyrs-blessing','donut-gaming/gates-of-love','mirror-image-gaming/drop-the-neta','mirror-image-gaming/drop-the-boss']
CLEAN=['vandal/hard-hat-havoc','coreffect-interactive/angry-balls','terminal-games/motherclucker','black-coffee-studios/grease-monkey','black-coffee-studios/the-kraken','daedalus/dead-canyon','terminal-games/immortal']  # clean first, order of 25 December 03:40
def get(u):
    for k in range(3):
        try:return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'slot-maths-study/1.0'}),timeout=40).read().decode('utf8','replace')
        except Exception as e:err=e;time.sleep(4*(k+1))
    print('fail',u,err);return None
if __name__=='__main__':
    t0=time.time()
    for g in CLEAN+WIN+SIB:
        n=g.replace('/','__');f=f'{C}/insights/{n}.json'
        if not os.path.exists(f):
            s=get('https://stake-engine.com/api/insights/games/'+g+'?range=all')
            if s:open(f,'w',encoding='utf8').write(s)
            time.sleep(.5)
        f=f'{C}/pages/{n}.html'
        if not os.path.exists(f):
            s=get('https://www.circus.fyi/casinos/demo/'+g)
            if s:open(f,'w',encoding='utf8').write(s)
            time.sleep(1.5)
        if time.time()-t0>85:print('run again');break
    print(len(os.listdir(C+'/insights')),len(os.listdir(C+'/pages')))
