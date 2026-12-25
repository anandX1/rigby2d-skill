"""Game type from the name (whole census) or, when the name is silent, from a public description. Rules only, so anyone can rerun or correct them."""
import re
X=lambda p:re.compile(p,re.I)
NAME=[('plinko',X(r'plinko|pachinko')),('scratch',X(r'(?<!cat )scratch(?! magpie)')),('table',X(r'blackjack|baccarat|roulette|poker(?!fall)|sic ?bo|\bcraps\b|dragon tiger|hold.?em')),
('pick or number',X(r'\bkeno\b|\bmines\b|\bdice\b|\blimbo\b|coin ?flip|\bhi-?lo\b|\bbingo\b|chicken (?:road|cross)')),('burst or drop',X(r'\bcrash\b|^drop (?:the|my|em|it|dat)\b|slingshot')),
('swipe',X(r'\bswipe')),('cluster',X(r'\bcluster')),('hold and win',X(r"hold ?(?:and|&|'?n'?) ?(?:win|spin)"))]
REEL=X(r'\breels?\b|pay ?lines?|\bways\b|\bscatters?\b|free spins?|\b\d\s?[x×]\s?\d\b|\bwilds?\b|\bsymbols?\b')
DESC=[('plinko',X(r'plinko|pachinko|\bpegs?\b')),('scratch',X(r'scratch[- ]?(?:card|ticket|off|and|game)')),('table',X(r'blackjack|baccarat|\broulette\b|video poker|poker (?:hand|table|game)|\bcraps\b|sic ?bo')),('pick or number',X(r'\bkeno\b|\bmines\b (?:game|style)|mines-style|\bdice\b (?:game|roll)|coin ?flip|\blimbo\b|hi-?lo'))]
BURST=X(r'crash[- ]?(?:game|style)|physics|slingshot|burst game|instant[- ]win|how far|as far as|distance|altitude|flies|falls? (?:from|through|down)|launch(?:es|ed)? (?:the|a|your|him|her|it)|multiplier (?:climbs|rises)')
SWIPE=X(r'\bswip(?:e|es|ing)\b|\bswaps?\b (?:two|adjacent|neighbou?ring|symbols|places)|match-?(?:3|three)')
GROW=X(r'(?:grid|board|reels?|play ?field)[^.]{0,40}(?:grows?|expands?|gets? (?:bigger|taller|larger)|enlarge)|(?:extra|additional|new|another|more) (?:row|reel)s?\b|expanding (?:grid|reels|board)|unlocks? [^.]{0,20}rows?')
HOLD=X(r"hold ?(?:and|&|'?n'?) ?(?:win|spin)|respins? (?:counter )?resets?|resets? (?:the )?(?:respins?|spins?|counter|to (?:3|three))|lock and (?:re)?spin")
CLUS=X(r'\bclusters?\b');ANY=X(r'scatter[- ]pay|pays? anywhere|anywhere on the (?:grid|reels|board)');LINE=X(r'pay ?lines?|\blines?\b|\bways\b')
TYPES=['reel slot, lines or ways','reel slot, pays anywhere','reel slot, pay rule not stated','cluster','hold and win','growing board','swipe','plinko','burst or drop','pick or number','scratch','table']
def by_name(n):return next((t for t,r in NAME if r.search(n)),'')
def by_text(t):
    if len(t)<150:return ''
    reel=len(REEL.findall(t))>=2
    for k,r in DESC:
        if r.search(t) and not reel:return k
    if BURST.search(t) and not reel:return 'burst or drop'
    if SWIPE.search(t):return 'swipe'
    if HOLD.search(t):return 'hold and win'
    if GROW.search(t):return 'growing board'
    if CLUS.search(t):return 'cluster'
    if ANY.search(t):return 'reel slot, pays anywhere'
    if LINE.search(t):return 'reel slot, lines or ways'
    return 'reel slot, pay rule not stated' if reel else ''
