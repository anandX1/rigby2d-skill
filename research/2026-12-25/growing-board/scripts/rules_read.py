import sys,re
B=re.compile(r'autoplay|spacebar|malfunction|social|button|copyright|disclaimer',re.I);W=re.compile(r'square|multipl|grid|cell|tile|cascade|cluster|max win|grow|expand|sticky|free spin|position|row|unlock',re.I)
for n in sys.argv[2:]:
    print('===',n);S=set()
    for s in open(f'F:/stake/studio/library/ideas/data/rules/{n}.txt',encoding='utf8'):
        s=s.strip()
        if any(ord(c)>255 and c not in '×–—’“”·→' for c in s) or re.search('[àâéèêëîïôûçäöüßñáíóú¿¡ãõ]',s) or B.search(s) or not W.search(s):continue
        if not re.search(r'\b(the|of|with|and|every|on|to)\b',s):continue
        q=re.sub(r'\W','',s.lower())[:60]
        if q in S:continue
        S.add(q);print('-',s[:460])
        if len(S)>=int(sys.argv[1]):break
