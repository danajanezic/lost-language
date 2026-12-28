"""Set the level for 'this language supports the shared source' on the World Loanword Database: two languages keep the donor's loans, the third keeps
only native words (it should NOT be supported), against sets where all three keep them.   python dev_support.py <out prefix>"""
import os,sys,itertools; os.environ['OMP_NUM_THREADS']='1'
_out=sys.argv[1]; sys.argv=['x']
import numpy as np,pandas as pd,multiprocessing as mp
import run_shared2 as R2, support as SU
def study(a):
    d,ls,odd,sd=a; R2.LEAVE=list(ls); ms=[np.isin(R2.lang(l)['kind'],['native']+([] if q==odd else [d])) for q,l in enumerate(ls)]; pr=[R2.Pair(d,x,y,mx,my,sd,60) for (x,mx),(y,my) in itertools.combinations(list(zip(ls,ms)),2)]; z,_,zl=SU.evidence(d,pr,60)
    return [dict(donor=d,langs='+'.join(ls),odd=ls[odd] if odd<3 else '',z=z,lang=l,zl=v,has=l!=(ls[odd] if odd<3 else ''),loans=int((R2.lang(l)['kind'][m]==d).sum())) for l,m in zip(ls,ms) for v in [zl[l]]]
if __name__=='__main__':
    for l in {l for v in R2.DONORS.values() for l in v}: R2.lang(l)
    R2.rates()
    with mp.get_context('fork').Pool(2) as p:
        for d,t,m in p.imap(R2.prep,R2.ALLD): R2.TAB[d],R2.LM[d]=t,m
        pass
    J=[]
    for d in R2.ALLD:
        for a,b in R2.pairs_of(d): R2.raw(d,a,b)
        J+=[(d,ls,o,q) for q,ls in enumerate(R2.sets_of(d)[0]) for o in range(4)]
    with mp.get_context('fork').Pool(2) as p: o=p.map(study,J,chunksize=1)
    R=pd.DataFrame([x for v in o for x in v]); R.to_csv(_out+'_support.csv',index=False); n=R[~R.has]; print('levels leaving each donor out:',{d:round(np.quantile(n[n.donor!=d].zl,.95),2) for d in R2.ALLD},' all:',round(np.quantile(n.zl,.95),2))
    f=R[R.odd=='']; g=R[R.odd!='']; lv=np.quantile(n.zl,.95); print('all three share: every language supported',f.groupby(['donor','langs']).zl.min().gt(lv).mean().round(3),' two share: every language supported',g.groupby(['donor','langs','odd']).zl.min().gt(lv).mean().round(3),' two share: pooled rule (8.1) says found',g.groupby(['donor','langs','odd']).z.first().gt(8.1).mean().round(3)); print(R.groupby(['donor','has']).zl.describe().round(1).to_string())
