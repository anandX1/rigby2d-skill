"""Critic 2: search the 854 stored descriptions for twins of a template.  python -X utf8 mech_twins.py <template number> [max rows]"""
import json,re,sys,os
H=os.path.dirname(os.path.abspath(__file__));D=json.load(open(H+'/mech_desc.json',encoding='utf8'))
Q={1:r'domino|toppl|knock(s|ed|ing)? (over|down)|fall(s|ing)? over|bowling|skittle|pushover|knock-?on|chain[- ]reaction|(push|shov)\w* .{0,40}(crowd|queue|line)|ragdoll|stampede|tip(s|ping)? over|collaps\w+ (building|tower|crowd)',
2:r'nudg|shov(e|es|ing)|push(es|ing)? .{0,25}(reel|symbol|column|row)|(kick|slam|hit|punch|headbutt|bump)\w* .{0,20}(machine|reel|cabinet|board|frame)|\btilt|reel\w* (slide|move|shift|drop)s? (down|up)|stretch\w* .{0,30}(reel|wild)|step by step',
3:r'(grid|board|reels?|rows?) .{0,30}(expand|grow|enlarg|widen|bigger|unlock|open)|(expand|grow|enlarg|unlock|open|add)\w* .{0,30}(grid|board|extra row|new row|rows|extra reel|new reel)|\bwalls?\b|demoli|wrecking|dynamite',
4:r'between (them|the two|two|both|wild|the)|(link|join|connect)\w* .{0,40}(wild|symbol|pair|two)|\brope\b|tether|(path|line|bridge|beam) .{0,30}(wild|between)|distance|couple|lovers|both land',
5:r'(remov|kick|throw|ban|evict|bounc|purg|eliminat|destroy|clear|wip)\w* .{0,40}(all|every|low|one kind|a symbol type|symbol type|kind|symbols? of)|never (come|return)|for the rest of the (bonus|feature|round)|bouncer|blacklist',
6:r'\bsits?\b|sitting|squash|flop|crush|stomp|(giant|mega|colossal|oversized|huge|[2-6]x[2-6]) (symbol|block|wild)|merge\w* into (one|a)|lands on the (board|grid)|jumps? on',
7:r'(losing|dead|non-?winning|no-win) (spin|board|round|drop)|(spin|board|round) (that )?(loses|does not win|fails|without a win|has no win)|when (there is )?no win|second chance|repair|handyman|\\bDIY\\b|turns? a (loss|losing)',
8:r'collect\w* .{0,40}(all|every|cash|prize|coin|value)|grab|reach(es)? (in|out)|scoop|hook|snatch|steal',
9:r'stagger|stumbl|drunk|walk(s|ing)|wander|trail|step(s|ping)? .{0,20}(cell|across|grid)|roam|crawl|moves? (one|a) (cell|step|position|reel)',
10:r'magnet|gather|pull(s|ed|ing)? .{0,40}(together|symbol|all|one)|vacuum|(all|every) .{0,30}(cluster together|move together|join|pile)|suck'}
P={}
try:
    import csv
    for r in csv.DictReader(open(H+'/../../cache/census/all_names.csv',encoding='utf-8-sig')):P[r['key']]=(r['game'],int(r['players_all_time'] or 0),r['released'])
except Exception as e:print(e)
def show(n,mx):
    rx=re.compile(Q[n],re.I);R=[]
    for k,t in D.items():
        m=[x for x in rx.finditer(t)]
        if m:R.append((P.get(k,(k,0,''))[1],k,m,t))
    R.sort(key=lambda r:-r[0]);print(f'## {n}: {len(R)} of {len(D)} descriptions match')
    for p,k,m,t in R[:mx]:
        s=[];last=-999
        for x in m:
            if x.start()-last<120:continue
            last=x.start();s.append(t[max(0,x.start()-70):x.end()+70].replace('\n',' '))
            if len(s)==2:break
        print(f'{p:>7} {P.get(k,("","",""))[2]} {k}: '+' ... '.join(s))
if __name__=='__main__':
    show(int(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else 25)
