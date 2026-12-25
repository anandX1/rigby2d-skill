"""Hand tags after reading each game's own description or rules page (not names). key | sub-type | rule | reset | cap | bonus | scope | source
sub: double = a winning square turns on then doubles; step = squares climb a ladder or add; placed = a symbol or character puts numbers on squares; store = winning squares are marked and later opened for prizes;
area = one zone grows; board = rows, reels or cells are added; column = a number per reel grows; spread = squares pass it to neighbours; creature = one wild creature grows (neighbour type, kept out of the main group)
scope: all = base game and bonus, bonus = bonus only. source: rules = rules page, desc = official description, low = description leaves it open"""
T='''one-tick-gaming/viking-dash|double|Every win marks its cells; each new win there doubles the mark|each base spin|x4096|10 spins, marks stay; Super and Hidden start with random marks x2 and up|all|rules
popi/sugar-free|double|A win sets a position to x2, each win doubles it|each base spin|x8192|8-10 spins, stay; tiers start at x2, random x2-x1024, or x32 and up|all|rules
mercy-labs/cosmic-clusters|step|Each winning position moves up one tier; three gems help|each base spin|not stated|10 spins, stay; one tier starts at x2|all|rules
shift-gaming/infected|spread|Zombie head spreads the infection; infected wins multiply (opening screen only, exact rule not read)|not stated|x4,142 shown|three bonuses|all|low
spinify/gummy-outlaws|placed|Grid multipliers grow and stay in the bonus; one bonus starts at x2|not stated|not stated|10 spins, stay|bonus|low
donut-gaming/ganja-snail|double|Winning cells start a multiplier; lighter, grinder and bong symbols double cells; cluster x sum of its cells|each base spin and each normal bonus spin|x4096 + MAX cell|sticky only in the 300x bonus|all|rules
donut-gaming/hot-tub-kuck|double|First win x2, later wins +2; every 10 winning cells fires one of five helpers, two of them double cells|each base spin|x4096 + MAX cell|cells and charge stay 10 spins|all|rules
paperclip/zeus-dash|double|Winning cells double; thunderbolts help; cluster x sum|each base spin|x4096 + MAX cell|never reset for 10 spins; Super starts at x2|all|rules
paperclip/candy-dash-2|double|Exploded cell starts at x2 then doubles; some symbols blast 3x3|each base spin|x4096|sticky|all|desc
paperclip/candy-rush|placed|Multipliers that land stay on the board in the bonus|each base spin|not stated|10 spins, sticky|all|low
valkyrie/waylanders-cup|double|Squares double with each win landing on them|each base spin|not stated|carry through free spins|all|desc
titan/chonk|double|Win highlights a tile, next win x2, then doubles; belly meter fires helpers|each base spin|x512|sticky; tiers start lit, x2, x4, x8|all|rules
titan/sugar-nana|placed|Candy bomb leaves a number on its square; numbers under one cluster are MULTIPLIED together|each base spin|not stated|sticky; tiers start with 1-2 numbers|all|rules
colorful-play/sugar-gates-1k|double|Cleared spot marked, then x2, doubles|each base spin|x1024|three tiers|all|desc
massive/10_jawsome|double|Win leaves a bubble, then x2, doubles; golden shell lifts 1-10 levels in the bonus|each base spin|x1024|bubbles stay|all|desc
creative-city/gummy-rush-1000|double|Multipliers on cells; hidden bonus doubles all and lifts all to x64|each base spin|not stated|sticky|all|low
butter/viking-roosh-1000|double|Cells x2 to x1024|each base spin|x1024|not described|all|low
sunnie-gaming/lab-breach|area|Slime patches carry a number; wins on a mutated patch double it; patches add|not stated|not stated|Merge / Unknown Sample|all|desc
4rstudio/grand-twerk-auto|double|Gun shots stick x2-x64 on cells or double them; a win doubles touched cells|each base spin|x1024|sticky|all|desc
llamaplay/miss-claws|placed|Slashes put x2-x500 on a row; numbers climb a step each bonus spin|each base spin|x500|stay and climb each spin|all|desc
keyturn/hammer-hold|double|Win makes a cell READY, then x2, doubles; five helpers grow cells in their reach|each base spin|x4096|carry|all|desc
talore-labs/santa-rex|double|Win primes then doubles a mark; gun volleys help|each base spin|x1024|not stated|all|desc
shitpost-games/feetish|double|Cleared cell leaves a footprint, then doubles; plus a cascade multiplier|each base spin|x256|carry|all|desc
shitpost-games/mindmelt|double|Cleared again, cell doubles; plus a tumble multiplier|each base spin|x256|carry|all|desc
shitpost-games/room-420|double|Cleared tile doubles; 20-cell meter doubles the whole board|each base spin|x2048|not stated|all|desc
scool-games/last-kiss|double|Kiss mark, each new win doubles|each base spin|x1024|never fade; top tier starts all marked|all|desc
herogaming/baked-santa|double|Winning field gets a tile, doubles; candle doubles a ring|each base spin|x4096|three bonuses|all|desc
blockrr/slushie-stand|double|Winning cell freezes, then x2, doubles|each base spin|x128|ice stays|all|desc
major-play/rust-and-ruin|double|Plate heats: hot, x2, doubles|each base spin|x128|keeps its heat|all|desc
titan/airstrike|double|Tiles grow as connections are made, sum applied|each base spin|not stated|three bonuses|all|desc
rumblestrike/casey-the-stripper|double|In one bonus every winning place gets a kiss that doubles; wild doubles its reel|bonus only|x1024|10 spins|bonus|desc
lucky-bastards-studio/cow-abduction|double|Winning spot climbs x2 to x1024|each base spin|x1024|stay 10 spins|all|desc
haystack-gaming/candy-snaps|double|First hit x2, doubles; sixth wild lifts all cells|each base spin|x128|stay|all|desc
drowsy-studios/sleep-paralysis|store|Winning place leaves a seal; an eye opens all seals to coins|each base spin|coins to 500x|not stated|all|desc
gig-gaming/magic-city-mayor|step|Winning place climbs x2, x3, x5, x10, x25, x50, x100|bonus only|x100|10-15 spins|bonus|desc
celery-interactive/gummy-grab|double|Sugar glass, x2, doubles; bombs add|each base spin|x1024|not stated|all|desc
emporium/fangs-for-the-money|double|Square lights up, doubles|each base spin|x8192|tiers start x2 or lit|all|desc
binroll/npc|step|Square marked, then x2, x3, x4 and on|bonus only|x512|marked squares keep|bonus|desc
compay-studios/sticker-shock|double|Hot spots double with every win; plus a shared wild multiplier|each base spin|not stated|not stated|all|desc
gremory-studios/storm-area-51|store|Winning square stays golden; a card opens all to coins|each base spin|coins to 500x|gold piles up over spins|all|desc
colhis/capybara-springs|step|Steam builds on winning cells|each base spin|x5|steam stays|all|desc
forge3/mystery-gnomes|double|Fairy ring, x2, doubles|each base spin|x1024|three bonuses|all|desc
blockrr/gangsters-cut|double|Boss stamps one cell each time his counter fills; same cell doubles|each base spin|x128|stamps and counter stay|all|desc
taro-gaming/stardark-princess|double|x2 on first win, doubles|each base spin|none|stay|all|desc
syntora-games/carbon-copy|double|One bonus doubles every winning cell|bonus only|not stated|stay|bonus|desc
valent-studio/plunger-punks|double|One bonus opens cells that keep doubling|bonus only|not stated|10 spins|bonus|desc
heat/fallen-kingdom|store|Winning cluster leaves gold squares; a chalice flips them|each base spin|not stated|gold carries|all|desc
voryntis-games/bauble-blitz|double|Frost x2, doubles|each base spin|x1024|10 spins|all|desc
sevenstudiosio/to-the-cleaners|double|Soaped, then x2, doubles|each base spin|x128|nothing wiped|all|desc
flak-gaming/royal-raid|double|Cluster leaves a number, doubles; kegs and sacks lift|each base spin|x1024|stay|all|desc
minewin/fake-zeus|double|Winning cell marked, doubles; plus clouds|each base spin|x1024|not stated|all|desc
chef-box-studio/smash-avo|double|Cell doubles with each win; bombs double 3x3|each base spin|x4096|one bonus doubles a whole column each spin|all|desc
dodep-club/ganja-granny|double|Frame x2 to x32|each base spin|x32|frames stay|all|desc
vantixgames/scoop-queen|double|Drizzled, x2, doubles|each base spin|x128|stay|all|desc
balarex-studio/crazy-christmas|double|Marked, doubles; bomb lifts neighbours|each base spin|x2048|stay|all|desc
kraze/count-suck|double|x2 or doubles|each base spin|x1024, x4096 in bonus|stay|all|desc
jorward/mudgut|double|Troll slams the floor after every win; cells crack x2, double|each base spin|x256|never clear; last blow lifts every mark|all|desc
chocolate-fish/wreck-the-bank|double|Win cracks a panel, next lights x2, doubles|each base spin|x256|not stated|all|desc
gold-leaf-studios/sugar-paws-2000|double|First win activates, then x2, doubles|each base spin|x2048|grid keeps growing|all|desc
gold-leaf-studios/sugar-paws-x-mas-2000|double|First win marks, doubles|each base spin|x2048|grid stays|all|desc
4rstudio/kinky-teacher|step|Circle, double circle, flower mark|each base spin|not stated|marks stay or keep growing|all|desc
gexor-games/trash-stash|double|Cell multipliers; bazooka and laser helpers|each base spin|not stated|three bonuses|all|low
rop-games/filou-heist|store|Grid tagged gold, money bag opens it|each base spin|not stated|not stated|all|desc
southstreetgaming/crazy-vietnam-vacation|store|Lantern on winning cell upgrades red, gold, lotus; vehicles collect|each base spin|not stated|not stated|all|desc
hexa-rash/the-nuclear-guy-unleashed|placed|x2 cells land; in the bonus they stay and stack x2, x4, x8|each base spin|x8|stay|all|desc
lunora-games/glimbrik-forge|double|Marks double when cleared again; hammer 3x3; prism leaves x128+|each base spin|not stated|stay|all|desc
cricket-gaming/moth-magnet|double|Winning cells glow x2, double|bonus only|x16 / x64|stay|bonus|desc
hyperion/asterion-mines|double|One bonus: winning places become multipliers|bonus only|x32|stay|bonus|desc
blockr/axo-humbug|step|Frosted spots grow x2 to x20|each base spin|x20|stay|all|desc
orc-studio/orc-ink-riot|double|Cleared cell doubles; a full stained row fires a press|each base spin|x128|carry|all|desc
surotto/hot-desk|double|Heated spot x2, doubles; heat also spreads|each base spin|x64, x256 in bonus|never cools|all|desc
lucky-bastards-studio/stoned-panda|double|Spot powers up x2 to x1024; remote pre-powers 3-8 spots|each base spin|x1024|tiers start x4|all|desc
killswitch/sawdini|placed|Saw cuts a symbol, spot counts x2, x4 to x16|bonus only|x16|sticky|bonus|desc
layered-labs/wreckin-puss|store|Win cracks the tile; a broken tile feeds one global multiplier each hit|each base spin|none|cracks and meter stay|all|desc
blooball-gaming/outbreak-5g|double|x2 on, doubles; C4 doubles 3x3|each base spin|x4096|four tiers|all|desc
superhigh/slick-brick|step|Blast marks 3x3; overlapping blasts add|bonus only|not stated|10 spins, stay|bonus|desc
hexa-rash/grave-party|double|Win leaves a number, doubles|each base spin|not stated|stay|all|desc
gold-leaf-studios/neon-rush|step|Cells gain with consecutive wins; wild fires a row or column|each base spin|not stated|not stated|all|desc
sparta-studio/spear-slam|double|Shield mark, x2, doubles; slam drops 3 marks|each base spin|x256|stay|all|desc
redage/grumbolds-toll|step|Win leaves coins that add; troll stamps coins|each base spin|not stated|starts with 30 marked cells in top tier|all|desc
kontrolleur/zeus-juice|double|Stain x2, doubles; plus orbs|each base spin|x512|stay|all|desc
lotors/clone-ray|placed|Cow bombs; every hit doubles that cell|each base spin|not stated|saucers stay|all|desc
opalinplay/blockfoundry|double|Cell doubles|each base spin|x256|not stated|all|desc
kontrolleur/retro-raccoon|store|Cells climb bronze to diamond; prism opens them|each base spin|not stated|not stated|all|desc
npc-studio/just-a-butcher|store|Win cuts the cells, 3 levels; knife opens cuts for prizes|each base spin|prizes to 500x|not stated|all|desc
darkframe/yuzu-springs|double|Square heats, doubles; at x8 it boils over and clears neighbours|each base spin|x1024|hidden spring|all|desc
doubledown-studios/super-ego-power-trip|store|Paying places become golden; laser opens them|each base spin|not stated|persistent in one bonus|all|desc
redage/neon-eclipse|double|Cleared cell doubles|each base spin|x128|stay|all|desc
moonvault-games/gull-gang|double|Gulls peck winning squares, doubles|each base spin|x1024|stay|all|desc
oddshift-games/scrap-punch|double|Square hit doubles|each base spin|x1024|stay|all|desc
lunora-games/portal-panic|placed|Multipliers on places, sum on a line|each base spin|not stated|stay|all|desc
frone-studio/saintfire|double|Places build when they win|bonus only|not stated|stay|bonus|desc
infinity-labs/chop-shop|double|Cell multipliers climb|not stated|x1024|not stated|all|desc
greed/gummy-elves|double|First win lights, then x2, doubles|each base spin|x1024|carry; tiers start higher|all|desc
degen-lab/storm-of-zeus|placed|Zeus strikes multiplier spots|each base spin|not stated|not stated|all|desc
talore-labs/don-lou|store|Tile brass, silver, gold, ruby; dial cracks all lit tiles|each base spin|not stated|not stated|all|desc
esmera-studios/big-bad-bandit|store|Chest leaves a frame that upgrades; detonator opens|bonus only|not stated|stay|bonus|desc
cipher-games/da-guinea|store|Winning symbols leave coin cells; collectors gather|each base spin|not stated|not stated|all|desc
fortex-labs/santas-hangover|store|Win turns cells gold; Santa opens them|each base spin|not stated|top tier starts all gold|all|desc
paperclip/midas-squares|area|A golden square; a win touching it is multiplied, doubles its number and adds a row or column|each base spin|full 7x7 board|starts 3x3, keeps size and number 10 spins|all|rules
donut-gaming/gym-rat|area|A glowing zone 1 cell to 3x3; wins touching it take a rising number; goop levels it up|each base spin|x4096|6 spins, number stays|all|desc
dazzle-gaming/imperial-cut|area|Purple field; group touching it takes its number, then it doubles; lit squares expand it, 5 levels|each base spin|not stated|carries|all|desc
valhallaslots/fist-of-brontes|area|One bonus: a square jumps and grows to 6x6|bonus only|x500|10 spins|bonus|desc
nila-gaming/bomboclock|board|A compass adds one row or reel; 5x3 up to 8x8|each base spin|8x8|size stays|all|desc
azurfield-games/xmas-ops|board|6x6 grows to 8x8|each base spin|8x8|size kept|all|desc
love-struck-slots/late-bloomer|board|Watering can grows its reel by a cell, 4 to 6|each base spin|6 cells a reel|grown reels stay|all|desc
numa-studio-games/strikers-fortune|board|3x3 grows to 6x6 through stages|each base spin|6x6|not stated|all|desc
mythic-reel-gaming/tower-of-greed|board|A pack of 6+ opens the next floor|each base spin|not stated|3 lives climb|all|desc
velvet-arc-studios/seventh-eye-ii-the-gaze|board|One bonus: a full row opens the next row|bonus only|6x6|respins|bonus|desc
bow21-studios/midnight-pawn|board|One bonus: burnt outer ring opens where wins touch|bonus only|7x7|10 spins|bonus|desc
jo-studio/fire-demon|board|Symbols split and the board grows; each split raises the number|each base spin|not stated|carries over|all|desc
forge-gaming/sewer-flush|double|Slime stain x2, doubles; in one bonus a tide rises a row every 3 spins and doubles all it reaches|each base spin|x1024|slime stays|all|desc
tieda3/yes-chef|column|Burner under each column x1, x2, x5, x10; on high it spreads|each base spin|x10|stays hot|all|desc
pinelane/kiln-it|column|4 winning cells fire a column's kiln one step, x2 to x100|each base spin|x100|never cool|all|desc
gold-leaf-studios/were-cooked|column|Each winning symbol adds +1 to its reel|each base spin|x100 a reel|not stated|all|desc
gold-leaf-studios/mountie-bounties|column|Gun chambers build a reel's number|each base spin|not stated|build all round|all|desc
gold-leaf-studios/iron-curtain-call|column|A falling man adds his number to the spot under his reel|each base spin|not stated|stay lit and add|all|desc
stormcrank/dad-bod|placed|Thrown ball makes a 3x3 wild splash; puddles stay and add|each base spin|not stated|puddles stay|all|desc
sf-labs/ww3|placed|Shells leave craters, a second hit adds|each base spin|x25|craters stay|all|desc
nox-gaming/babushka-boom|placed|Shots leave wild cells with numbers; a second hit adds|each base spin|not stated|not stated|all|desc
gold-leaf-studios/toshi-kwon-do-your-job|placed|Slashed squares keep a number, later slashes add|each base spin|not stated|marks stay in one bonus|all|desc
vandrixa-gaming/bustin-wilds|placed|Paintballs turn target spots into wilds x2-x5|each base spin|x10|targets and wilds stay|all|desc
yeyi-gaming/totally-not-zeus|placed|Bolt runs down a serpent, leaves stones; they add|each base spin|not stated|serpent grows, stones stay and double|all|desc
hypergames-studio/color-whirl|placed|Balloon paints 3x3 and multiplies clusters touching wet paint|each base spin|not stated|separate palette number|all|desc
yeyi-gaming/dump-daddy|placed|Gas column leaves tiles|each base spin|not stated|not stated|all|desc
blockr/axoweed|spread|Win grows a plant x1, x2, x5; buds spread to neighbours; harvest at the end|each base spin|x5|plants stay|all|desc
yeamaka-studio/sir-shivers-a-lot|spread|Frozen wild spreads to a neighbour with its own value|each base spin|x5|stay and bloom each spin|all|desc
red-comet/molotov-madman|spread|Fire burns rows, embers keep value|each base spin|x100|everything stays on fire in top tier|all|desc
moonvault-games/fine-print|placed|Stamps with numbers|not stated|not stated|stamps kept|all|low
artheagamelab/shifty|store|Eggs climb bronze, silver, gold on their cells|bonus only|not stated|stay|bonus|desc
lucky-bastards-studio/grow-op|step|Rooted plants grow a stage each winning drop, x2 to x100|each base spin|x100|not stated|all|desc
gazz/none|x|||||all|x
paperclip/xmas-xpand|creature|Wild grows a cell each bonus spin, multiplied by gifts it covers|each base spin|full reel|stays and grows|all|rules
paperclip/alice|creature|A wild girl grows up to 4 reels wide|each base spin|4 reels|not stated|all|rules
hustlehouse/zombie-buffet|creature|Square wild eats brains, 2x2 to 5x5|each base spin|5x5|stays|all|desc
passq/hug-me|creature|Bear block collects hearts and grows|bonus only|full grid = max|grows|all|desc
clean-high/protein-hamster|creature|Hamster drinks shakes, 1x1 to 5x5, +1 each|each base spin|5x5|keeps growing|all|desc
aetherfall-studios/hungry-hydra|creature|Eats rubies, a size per 3, to 5x5 = max|each base spin|5x5|not stated|all|desc
spin-riot/smashtown|creature|Monsters grow their territory|each base spin|whole board|canisters|all|desc
mammoth/snap-trap|creature|Flytrap eats neighbours, +1 each; grows to 4x4 in bonus|each base spin|4x4|stick|all|desc
heatcheck/creepy-crawlers|creature|Low|not stated|not stated|not stated|all|low'''
R={}
for l in T.split('\n'):
    a=l.split('|')
    if a[1]!='x':R[a[0]]=dict(zip(('sub','rule','reset','cap','bonus','scope','src'),a[1:]))
MAIN=('double','step','placed','store','area','board','column','spread')
if __name__=='__main__':
    import pop,collections;P=pop.load();print(len(R),collections.Counter(v['sub'] for v in R.values()),[k for k in R if k not in P])
