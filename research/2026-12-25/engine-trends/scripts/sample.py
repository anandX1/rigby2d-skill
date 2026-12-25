"""Step 5. Draw the games to tag by hand, shuffled and without any number beside them.
Population: games since 1 Oct 2025 whose studio was outside the top 50 by turnover in the month before release, creator-linked studios left out.
Oct 2025 - Jun 2026: every game. Jul-Sep and Oct-Dec 2026: all or some of the top tenth plus a random part of the rest; weights undo the oversampling."""
import json,random,collections as C
FL={'donut-gaming','valkyrie','meta-gaming','infinity-labs','elevation','lucky-labs','maverick-studios','all-or-nothing','xposed-studios'}
Q=[json.loads(l) for l in open('../cache/scored.jsonl',encoding='utf8')]
def per(r):return {'2025-1':'25Q4'}.get(r[:6]) or {'01':'26Q1','02':'26Q1','03':'26Q1','04':'26Q2','05':'26Q2','06':'26Q2','07':'26Q3','08':'26Q3','09':'26Q3'}.get(r[5:7],'26Q4')
def main():
    pop=[x for x in Q if x['srank']>50 and x['s'] not in FL]
    S=C.defaultdict(list)
    for x in pop:S[per(x['r']),x['reach']>=90].append(x)
    take={('26Q3',True):9999,('26Q3',False):600,('26Q4',True):500,('26Q4',False):700}
    rnd=random.Random(77);out=[]
    for k in sorted(S):
        l=sorted(S[k],key=lambda x:x['k']);n=min(len(l),take.get(k,9999));s=rnd.sample(l,n)
        print(k,'population',len(l),'taken',n)
        out+=[dict(k=x['k'],n=x['n'],w=len(l)/n) for x in s]
    rnd.shuffle(out)
    json.dump([dict(id=i+1,**o) for i,o in enumerate(out)],open('../cache/sample.json','w',encoding='utf8'),ensure_ascii=False)
    print(len(out),sum(len(o['n']) for o in out))
if __name__=='__main__':main()
