"""Resumable fetch for 12-WHY-THEY-WORKED. python -X utf8 why_fetch.py. Official public Insights API, 2 parallel, cached in cache/why/."""
import json,os,sys,time,urllib.request,urllib.error
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__));C=os.path.join(H,'../cache/why');os.makedirs(C,exist_ok=True);I='https://stake-engine.com/api/insights/'
W=['donut-gaming/ganja-snail','twist/40-tongue-game','paperclip/lazy-vampire','twist/48-bank-basher-2','valkyrie/odins-vault','evoslot/haunted_duels','coreffect-interactive/candy-swipe','paperclip/midas-squares','donut-gaming/rack-city-baddies','mirror-image-gaming/drop-the-boss-2-maralago']
S=['donut-gaming/cattle-clash','donut-gaming/gym-rat','twist/46-clock','paperclip/toon-biker','twist/58-samurai-dogs-2','valkyrie/tiki-wiki-wild','evoslot/pumpoween','coreffect-interactive/bouncy-skelly','paperclip/zephyrs-blessing','donut-gaming/gates-of-love','mirror-image-gaming/drop-the-neta']
X=['donut-gaming/ganja-snail-xmas-matchwin','donut-gaming/rack-city-riches','donut-gaming/hot-tub-kuck','twist/31_97','twist/39-fish','twist/55-chop','paperclip/lazy-santa','paperclip/lazy-pirate','paperclip/lazy-thief','paperclip/lazy-viking','paperclip/lazy-knight','valkyrie/the-lokis-vault','valkyrie/midas-multiplier','evoslot/deadly-duels','evoslot/xmas-duels','coreffect-interactive/angry-balls','paperclip/dragonspire-matchwin','colorful-play/sugar-rift-matchwin','mirror-image-gaming/drop-the-boss','mirror-image-gaming/drop-the-boss-click-cloning-factory','mirror-image-gaming/drop-the-neta-diwali',
'bolly-studios/milf-snail','blockr/snail-trail','blockr/lazy-haze','7elevenlabs/robot-snail','match-3/xmas-snail','butter/racing-snail','mechaniqa/snail-king','greed/snail-snack','fat-reels/fat-snail','gcr-gaming/snail-hunt','loki-empire/snail-mail',
'grim-grin-studio/tongue-twister','compay-studios/tongue-hustle-cs','pigeon-studios/tongue-lash','pocket-change/sticky-tongue',
'grindhouse/lazy-haze','surreal-gaming/lazy-evening','cc-studios/lazy-santa','stalker/lazy-parrot','fablerush-studios/lazy-fins','oops-studio/lazy-xmas','breaker-game-studios/lazy-riches',
'match-3/sugar-swipe','polarfox-gaming/polar-swipe','grindhouse/cane-factory-2-swipe2win','riddleborn/swipe-to-love','yeamaka-studio/sweet-swipe','kiwii/alley-swipe','mattgine-studios/obsidian-swipe',
'pg-labs/pengu-duels','pg-labs/bird-duels','pg-labs/pig-duels','mugshot-studios/black-waltz-duels','mestro-studios/ghost-duels','idealistic-play/gumrilla-duels',
'uppercut/midas-1000','sidequest/midas-well','strikeryo/midas-well','emporium/midas-loot-route','blockrr/midas-feast','crimsonclover/midas-citadel','karma/midas-medals-coins','vaultgames/midas-curse','giro-games/midas-golden-era','aether-games/midass-decree',
'tofu/bike-baddies','big-booty-latinas/bandit-baddies','big-booty-latinas/baddies-of-the-bloc','big-ducking-wings/goth-baddies',
'minewin/drop-the-santa','minewin/drop-the-jeffrey','minewin/drop-the-rapper','bolly-games/drop-the-llama','big-bart-company/drop-the-balls','lk7/drop-the-plinko-100000','red-owl-gaming/drop-the-bass']
P=['donut-gaming','twist','paperclip','valkyrie','evoslot','coreffect-interactive','mirror-image-gaming']
def fn(u):return os.path.join(C,u.replace('/','__').replace('?','_').replace('=','-').replace('&','_')+'.json')
def get(u):
    p=fn(u)
    if os.path.exists(p):return json.load(open(p,encoding='utf8'))
    for k in range(4):
        try:
            o=json.loads(urllib.request.urlopen(urllib.request.Request(I+u,headers={'User-Agent':'slot-category-study/1.0'}),timeout=30).read());break
        except urllib.error.HTTPError as e:
            if e.code==404:o={'_404':True};break
            time.sleep(5*(k+1))
        except Exception:time.sleep(3*(k+1))
    else:return None
    json.dump(o,open(p+'.tmp','w',encoding='utf8'),ensure_ascii=False);os.replace(p+'.tmp',p);time.sleep(.4);return o
if __name__=='__main__':
    t=time.time();U=['summary?range=all','summary?range=90d','summary?range=30d']+[f'publishers/{p}?range={r}' for p in P for r in('all','90d')]+[f'games/{g}?range={r}' for g in W+S+X[:21] for r in('all','90d')]+[f'games/{g}?range=all' for g in X[21:]]
    todo=[u for u in U if not os.path.exists(fn(u))]
    def one(u):
        if time.time()-t<80:get(u)
    with ThreadPoolExecutor(2) as ex:list(ex.map(one,todo))
    print('left',sum(not os.path.exists(fn(u)) for u in U),'of',len(U))
