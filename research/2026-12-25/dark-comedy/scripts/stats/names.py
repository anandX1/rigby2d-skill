"""Name, sequel, theme and mechanic features. Everything is a rule, so anyone can rerun it."""
import re,csv,collections
from common import *
SUF=re.compile(r"\b(\d{1,3}(?:[,.]?\d{3})+|\d+\s?[kKxX]|ii+|iv|v|\d+|xmas|christmas|halloween|deluxe|super|mega|max|remastered|reloaded|returns|edition|lx|megaways|matchwin)\b",re.I)
def core(n):
    n=re.sub(r"[^\w\s]",' ',n.lower());n=SUF.sub(' ',n);w=[x for x in n.split() if x not in('the','a','of','and')];return ' '.join(w)
def sequel(d):
    """sequel_name: name carries a series marker (2, II, X, 1000, Xmas edition...). sequel_link: an EARLIER game of the same studio has the same core name or the same first two core words."""
    seen=collections.defaultdict(set);link=[]
    for s,n in zip(d.studio,d.name):                       # d is in release order
        c=core(n);w=c.split();two=' '.join(w[:2]) if len(w)>=2 else None
        link.append(int(bool(c) and (c in seen[s] or (two is not None and two in seen[s]))))
        if c:seen[s].add(c)
        if two:seen[s].add(two)
    mark=[int(bool(re.search(r"(?:\s|\b)(?:[2-9]|ii|iii|iv)\s*(?:$|:|-)",n.strip(),re.I))) for n in d.name]
    big=[int(bool(re.search(r"\b\d{1,3}[,.]?000\b|\b\d+k\b|\b1000\b",n,re.I))) for n in d.name]
    return mark,link,big
TH=[('versus',r"\bvs?\.?\b(?=\s\w)|\bversus\b|\bduels?\b|\bshowdown\b"),
('holiday',r"x-?mas|christmas|santa|krampus|\belf\b|elves|reindeer|rudolph|sleigh|jingle|yule|snowman|halloween|pumpkin|easter|gingerbread|grinch|new year|mistletoe|frosty|noel"),
('flirty',r"milf|booty|naughty|\bsexy?\b|strip|babes?\b|baddie|baddies|bikini|hot tub|cougar|sugar (?:mama|daddy|nana)|\bnurse|playboy|seduc|kinky|onlyf|dating|rizz|flirt|lust|waifu|bunny girl|thicc|\bass\b|twerk|mistress|\bdaddy\b"),
('crime',r"mafia|heist|gang|cartel|mob\b|\bdon\b|father\b.*|outlaw|robber|bandit|thief|thieves|prison|jail|crime|criminal|detective|\bcops?\b|police|\bboss\b|hustl|contraband|syndicate|kingpin|robb"),
('job',r"\boffice|\bjob\b|shift\b|worker|chef|cook\b|barista|plumber|mechanic|mailman|delivery|driver|trucker|clerk|butcher|dentist|doctor|teacher|builder|construction|janitor|landlord|bureau|overtime|payday|corporate|\bCEO\b|cubicle|clocked|factory"),
('meme',r"meme|doge|pepe|chad|stonk|crypto|bitcoin|moon\b|degen|trump|elon|karen|crashout|brain ?rot|sigma|skibidi|\bbro\b|\bfart|poop|toilet|drunk|beer|bong|weed|ganja|stoner|kush|tax|broke\b|scam|simp|boomer|goon|yolo|rage|wtf|lol"),
('horror',r"horror|dead|death|zombie|blood|demon|devil|hell|vampir|ghost|haunt|grave|skull|skelet|reaper|witch|curse|cursed|dracul|franken|evil|satan|doom|nightmare|crypt|coffin|lich|necro|ghoul|plague|sinister|macabre|occult|abyss|inferno|damned|hollow"),
('myth',r"\bgods?\b|zeus|odin|thor\b|loki|anubis|\bra\b|horus|osiris|egypt|pharaoh|cleopatra|medusa|hades|poseidon|olymp|valhalla|viking|dragon|wizard|knight|kingdom|castle|sorcer|magic|mystic|legend|titan|minotaur|kraken|phoenix|goblin|orc\b|elven|samurai|ninja|spartan|gladiator|atlant|aztec|mayan?|tomb|temple|relic|rune|myth|norse|troy|hercul|midas|hydra|cerberus|gorgon|throne|king\b|queen\b|excalibur|merlin|genie|aladdin|sphinx|scarab|book of|tome of"),
('food',r"candy|candies|sugar|sweet|bonanza|fruit|cake|donut|cookie|pizza|burger|sushi|ramen|taco|cherry|cherries|berry|lemon|melon|banana|juice|juicy|choco|jelly|gummy|honey|coffee|kebab|cheese|noodle|chili|pepper|bakery|dessert|ice cream|lollipop|kitchen|hot ?dog|bacon|egg"),
('asian',r"fortune|lucky (?:cat|dragon|koi|panda)|koi\b|geisha|panda|\blunar\b|dynasty|emperor|jade|mahjong|shogun|sakura|tokyo|kyoto|oriental|bamboo|gong|lantern|tiger\b"),
('western',r"west\b|western|cowboy|cowgirl|sheriff|saloon|bounty|rodeo|gunsling|desperad|revolver|six ?shooter|frontier|texas|tombstone|buffalo|gold rush|prospector|miner\b|wanted"),
('scifi',r"space|alien|galax|cosmi|cosmos|robot|cyber|neon|mars\b|planet|star\b|stars\b|astro|nebula|quantum|laser|ufo|mech\b|android|orbit|rocket|lab\b|future|matrix|glitch|pixel|hacker|virus|mutant|nuclear|toxic"),
('sport',r"football|soccer|basket|hoops|boxing|boxer|\bgolf|tennis|racing|race\b|racer|\bnba\b|goal|striker|knockout|\bko\b|gym|wrestl|\bufc|champion|derby|olympic|bowling|skate|surf|hockey|baseball|dunk|penalty|darts"),
('classic',r"blackjack|baccarat|roulette|poker|keno|plinko|\bmines\b|\bdice\b|crash\b|limbo|hi-?lo|\b777\b|sevens?\b|\bbars?\b|classic|retro|joker|wheel|coin ?flip|scratch|tower|dragon tiger|chicken road"),
('animal',r"dogs?\b|cats?\b|pupp|kitt|wolf|wolves|bear\b|bears\b|fox\b|frog|toad|duck|goose|geese|chicken|rooster|hen\b|cow\b|bull\b|pig|goat|sheep|raccoon|rat\b|rats\b|mouse|mice|monkey|ape\b|gorilla|kong|lion|shark|fish|whale|octopus|squid|crab|lobster|penguin|seal\b|walrus|snail|snake|cobra|croc|gator|lizard|gecko|capybara|sloth|otter|beaver|squirrel|hamster|rabbit|bunny|horse|zebra|elephant|rhino|hippo|bee\b|bees\b|spider|scorpion|owl|eagle|hawk|crow|raven|parrot|flamingo|pigeon|seagull|trout|bass\b|moth|beetle|bug|hedgehog|possum|yeti|dino|raptor|rex\b|pony|donkey|llama|alpaca|camel|savann|safari|jungle|zoo"),
('sea',r"pirate|treasure|ocean|\bsea\b|captain|mermaid|sail|ship\b|reef|tide|deep\b|harbor|submarine|anchor"),
('money',r"cash|money|rich|gold\b|golden|diamond|gems?\b|jewel|million|billion|vault|bank|dollar|coins?\b|wealth|luxur|treasur|crystal")]
TH=[(a,re.compile(b,re.I)) for a,b in TH]
def kw(n):
    for a,r in TH:
        if r.search(n):return a
    return 'none'
A2={'adult/flirty':'flirty','versus/duel':'versus','animals':'animal','food/candy/fruit':'food','crime/gangster':'crime','horror/dark fantasy':'horror','mythology/fantasy':'myth','meme/satire/dark humour':'meme','sports':'sport','job/roleplay':'job','Asian luck':'asian','western':'western','classic/retro/table':'classic','sci-fi':'scifi','seasonal/holiday':'holiday','money/luxury':'money','other':'other','unclear from name':'none'}
C2={'fantasy':'myth','myth':'myth','other':'other','animal':'animal','crime_urban_meme':'crime','horror':'horror','scifi':'scifi','candy_food':'food','pirate_sea':'sea','western':'western','sport':'sport','holiday':'holiday','asian':'asian','gems_nature':'money'}
def themes(d):
    """Best tag available -> (theme, confidence, source). Order: blind tags from study A, hand tags from study C, keyword rule on the name."""
    R={r['key']:r for r in csv.DictReader(open(os.path.join(CAT,'games-tagged.csv'),encoding='utf-8-sig'))}
    H2={(r['studio'],' '.join(r['name'].split()).lower()):r['theme'] for r in csv.DictReader(open(os.path.join(CAT,'C-studio-releases.csv'),encoding='utf-8-sig'))}
    out=[]
    for k,s,n in zip(d.key,d.studio,d.name):
        a=R.get(k);c=H2.get((s,n.lower()));w=kw(n)
        if a and a['conf']!='low':out.append((A2[a['cat']],a['conf'],'study A, '+a['basis']))
        elif c:out.append((C2[c],'medium','study C, hand tag'))
        elif a and a['cat']!='unclear from name':out.append((A2[a['cat']],'low','study A guess'))
        elif w!='none':out.append((w,'low','keyword in name'))
        else:out.append(('unknown','none',''))
    return out
MECH={
'squares':r"(?:tile|cell|position|square|grid (?:position|spot)|spot|space|patch|field)s?\b[^.]{0,90}\b(?:multipl|x\d|×|doubl)|(?:multipl\w+)[^.]{0,60}\b(?:on|under|behind|to|of) (?:the|each|every|its|that|a|winning)? ?(?:tile|cell|position|square|spot|space|patch)",
'collect':r"\bcollect(?:s|or|ed|ing)?\b",
'full_reel_wild':r"(?:full|entire|whole)[- ]reel|expand\w* (?:wild|to (?:fill|cover) (?:the|an|its|a) (?:entire |whole |full )?reel)|wild reels?|reel wilds?|cover\w* (?:an|the) entire reel",
'wild_mult':r"wilds?[^.]{0,60}\bmultipl|multipl\w*[^.]{0,30}\bwilds?",
'chain_mult':r"(?:each|every|after|with) (?:cascade|tumble|avalanche|chain|win|drop|collapse)[^.]{0,70}(?:multipl|increas|\+1|x\d|×)|(?:global|progressive|win|rising|growing) multiplier",
'cascade':r"cascad|tumbl|avalanch|drop(?:s|ping)? in(?:to)?|new ones (?:drop|fall)|collaps",
'sticky':r"\bsticky\b|stay(?:s)? (?:in place|locked|on the)|lock(?:s|ed)? in place|remain in place",
'cluster':r"\bclusters?\b",'lines':r"\bpay ?lines?\b|\blines\b",'ways':r"\bways\b",'anywhere':r"scatter[- ]pay|pays? anywhere|anywhere on the (?:grid|reels|board)",
'big_wild':r"walking wild|giant|colossal|oversized|mega symbol|\b[234]\s?[x×]\s?[234] (?:wild|symbol)",
'duel':r"\bvs\.?\b|\bversus\b|\bduel",'throw':r"throws?|hurls?|toss(?:es)?|launch(?:es)?|shoots?|fires? ",
'hold_win':r"hold (?:and|&|'?n'?) (?:win|spin)|respins? reset|reset(?:s)? to (?:3|three)",
'not_reels':r"plinko|keno|\bmines\b|\bdice\b|crash game|slingshot|\bpegs?\b|blackjack|baccarat|roulette|\bpoker\b"}
MECH={a:re.compile(b,re.I) for a,b in MECH.items()}
def mech(t):
    return {a:int(bool(r.search(t))) for a,r in MECH.items()}
