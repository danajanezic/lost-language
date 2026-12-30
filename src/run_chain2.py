"""A rule that tells a chain from a shared source, tested on fresh sets. FROZEN and committed before running.
run_chain.py showed that the rule "all three" (pooled evidence above 8.1 and every language above 14.7) calls a chain of borrowing a shared source in
13 of 60 chains. In those 60 chains and 22 true sets a simpler rule did better, seen only after the run: EVERY PAIR of the three languages has evidence
above 8.1. In a chain the two end languages share nothing, so their pair should fail. That was 3 of 60 chains and 14 of 22 true sets.
This run tests the rule on sets it was not read off from: the 154 chains that run_chain.py did not draw, and the true sets of three for Arabic,
Spanish and Russian beyond the first eight of each (up to twelve more each). Scoring as in run_chain.py.
GOALS 1 "every pair" calls a chain a shared source in 10 percent of the fresh chains or fewer
      2 it calls a true shared set a shared source in 60 percent of the fresh true sets or more
REPORTED: the old "all three" rule on the same sets.
python run_chain2.py <ids cldf folder> <out prefix>"""
import sys,itertools,collections; _o=sys.argv[2]
import run_chain as RC
from run_chain import R2,SU,TAB,NP,L3,LS,Q,R1,GROUP,BAD,fam,run
import numpy as np,pandas as pd,multiprocessing as mp
if __name__=='__main__':
    R2.TAB[TAB]=R2.train_table(Q.TRAIN); R2.rates(); R2.LM[TAB]=R2.train_links(TAB,Q.TRAIN); R2.RAW.clear(); ls=sorted(set(R1.F.Language_ID)); big=collections.defaultdict(dict)
    for l in ls:
        for d,n in collections.Counter(R2.lang(l)['kind']).items():
            if d!='native' and n>=15: big[d][l]=n
    ch=[]
    for X,Y in itertools.permutations(sorted(big),2):
        if GROUP(X)==GROUP(Y) or frozenset((X,Y)) in BAD or X>Y: continue
        for B in sorted(set(big[X])&set(big[Y])):
            for A in sorted(big[X]):
                for C_ in sorted(big[Y]):
                    if len({fam(A),fam(B),fam(C_)})==3 and A not in big[Y] and C_ not in big[X]: ch.append(('chain',(A,C_,B),(['native',X],['native',Y],['native',X,Y])))
    r=np.random.default_rng(7); ch=[ch[i] for i in r.permutation(len(ch))[60:]]; J=[(n,l,k,i) for i,(n,l,k) in enumerate(ch)]
    for d in ('Arabic','Spanish','Russian'): J+=[('shared',tuple(c),(['native',d],)*3,100+i) for i,c in enumerate(R2.sets_of(d,10**6)[0][8:20])]
    print('fresh chains',len(ch),'| fresh true sets',len(J)-len(ch),flush=True)
    with mp.get_context('fork').Pool(2) as q: R=pd.DataFrame(q.map(run,J,chunksize=2))
    R['every_pair']=[all(float(x)>L3 for x in p.split()) for p in R.pairs]; R['all_three']=(R.pooled>L3)&(R.weakest_language>LS); R.to_csv(_o+'_sets.csv',index=False)
    print(R.groupby('kind').agg(sets=('every_pair','size'),every_pair=('every_pair','sum'),all_three=('all_three','sum')).to_string()); print(R[R.every_pair&(R.kind=='chain')].to_string()); print(R[R.kind=='shared'].to_string())
