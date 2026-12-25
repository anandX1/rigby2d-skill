"""Candidate growing-board games from the text. Prints the sentences for a human read."""
import re,sys,pop
P=pop.load()
POS=r'(?:cells?|squares?|positions?|tiles?|spots?|grid|board|spaces?|places?|frames?|slots?)'
GR=r'(?:grow\w*|doubl\w*|increas\w*|build\w*|upgrad\w*|climb\w*|expand\w*|spread\w*|persist\w*|sticky|stay\w*|stack\w*|raise\w*|add(?:s|ed|ing)?|extra|unlock\w*|open\w*|leav\w*|mark\w*|multipl\w*|remain\w*|collect\w*|accumul\w*|charg\w*|heat\w*)'
R=re.compile(rf'\b{POS}\b.{{0,110}}\b{GR}\b|\b{GR}\b.{{0,110}}\b{POS}\b|(?:unlock|extra|more|additional|new)\w* (?:rows?|reels?)|(?:rows?|reels?) (?:unlock|open|added|grow)',re.I)
N=re.compile(r'multiplier (?:cells?|squares?|positions?|tiles?|spots?|grid)|(?:cell|square|position|tile|spot|grid)s? multipli|rush|squares?\b',re.I)
if __name__=='__main__':
    L=[]
    for k,v in P.items():
        if len(v['desc'])<40:continue
        S=[s.strip() for s in re.split(r'(?<=[.!?])\s+|\n+|\|\|',v['desc'].split(' ## ')[0]) if R.search(s)]
        S=[s for s in S if not re.search(r'bonus buy|max(?:imum)? win of|published odds|paytable',s,re.I) or N.search(s)]
        if S:L.append((v['p'],k,v['rel'],S))
    L.sort(reverse=True);a,b=map(int,sys.argv[1:3]);print(len(L))
    for p,k,r,S in L[a:b]:print(f'{k} [{p} {r}]',' | '.join(S)[:430])
