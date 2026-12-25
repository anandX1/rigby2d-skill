"""Step 7. Named waves: first big game, followers per month, and how the followers did. Exact counts by name over all 13,785 listed games."""
import json,re,collections as C
from names import norm
P=[json.loads(l) for l in open('../cache/base.jsonl',encoding='utf8')];Q={}
for l in open('../cache/scored.jsonl',encoding='utf8'):
    x=json.loads(l);Q[x['k']]=x
W=dict(weed=r'ganja|kush|weed|420|bong|stoned|stoner|blunt|rasta|pluffy|baked|canna|dank|reefer|hippie',
 plinko=r'plinko',keno=r'keno',mines=r'\bmines?\b',dice=r'\bdice\b',swipe=r'swipe|match ?win',versus=r'\bvs\b|versus|duel',drop_the=r'drop the|\bdrop\b',tongue=r'tongue|lick|frog|toad|chameleon',
 brainrot_sixseven=r'brainrot|six ?seven|\b67\b|skibidi|rizz|sigma|gyat|ohio',chad=r'\bchad',goon=r'\bgoon|horn(e?)y|naughty|milf|baddie|bunda|booty',exe=r'\bexe\b|\.exe',toilet_poop=r'toilet|turd|poop|fart|butt|shit|sh!t',
 hundredk=r'\b\d+ ?k\b|\b1000\b|\b\d{4,6}x?\b',heist=r'heist|robbery',puppet_clown=r'puppet|clown|circus|jester|freak',fat=r'\bfat\b|fatty|chonk',lazy=r'\blazy\b',snail=r'snail',boss=r'\bboss',egg=r'\begg',possum=r'\bposs(um)?\b',
 lab_mutant=r'\blab\b|mutant|mutation|toxic',capsule_claw=r'claw|gacha|capsule|rolly|unboxing|crack pack|packs?\b|\bcases?\b',cat=r'\bcats?\b|kitt|neko|meow',vampire=r'vampire|\bvamp|dracul',reaper=r'reaper|grim',witch=r'witch|hex',zombie=r'zombie|undead',krampus=r'krampus|kramp',santa=r'santa|claus|xmas|christmas',halloween=r'halloween|pumpkin|spooky|boo\b',
 xpand=r'xpand|expand|expansion',merge=r'merge',crash=r'crash',tiki=r'tiki',anubis=r'anubis',zeus=r'zeus|olymp',viking=r'viking|odin|valhalla|asgard|thor\b',football=r'football|soccer|goal|world cup|penalty|striker',crypto=r'crypto|hodl|bitcoin|rug pull|stonks|bull run',granny=r'gran(n|d)|nana|uncle|grandpa|gramps',subway_street=r'street|hood|alley|subway|ghetto',laundry_job=r'laundry|office|shift\b|motel|diner|repair|shop\b')
M=['25-10','25-11','25-12']+[f'26-{m:02d}' for m in range(1,13)]
tot=C.Counter(x['r'][2:7] for x in P);print('ALL'.ljust(18),' '.join(f'{tot[m]:4}' for m in M))
small=lambda k:Q[k]['srank']>50 and Q[k]['s'] not in {'donut-gaming','valkyrie'}
out=[]
for w,r in W.items():
    r=re.compile(r);L=sorted((x for x in P if r.search(norm(x['n']))),key=lambda x:x['r']);c=C.Counter(x['r'][2:7] for x in L)
    big=[x for x in L if x['p']>=40000];f=big[0] if big else None
    fo=[Q[x['k']] for x in L if f and x['r']>f['r'] and x['k'] in Q and small(x['k'])]
    be=[Q[x['k']] for x in L if f and x['r']<=f['r'] and x['k'] in Q and small(x['k'])]
    h=sum(x['reach']>=90 for x in fo);mp=sum(x['reach'] for x in fo)/max(len(fo),1)
    print(w.ljust(18),' '.join(f'{c[m]:4}' for m in M),'| first 40K:',(f['n'][:18]+' '+f['r'][2:]+f" {f['p']//1000}K") if f else '-','| small followers',len(fo),f'hit {h} ({100*h/max(len(fo),1):.0f}%) pct {mp:.0f}')
    out.append((w,f and f['k'],f and f['r'],len(L)))
