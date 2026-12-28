"""Same frozen method, but eight comparison languages instead of three. Written after the three-language result was known; nothing else changed
(same sound table, link model, scores). Every language of the two spheres is held out once; its comparison languages come from other families.
python run_confirm3.py <ids cldf folder> <out prefix> [number of comparison languages]"""
import os,sys,itertools,collections; os.environ['OMP_NUM_THREADS']='1'
_ids,_out,_n=sys.argv[1],sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 8; sys.argv=['x',_ids,_out]
import numpy as np,pandas as pd,multiprocessing as mp
import run_confirm as C, run_shared2 as R2
def job(a):
    d,h,ls,sd=a; one=lambda l: np.ones(len(C.lang(l)['L']),bool); R2.LEAVE=list(ls); pr=[R2.Pair(d,x,y,one(x),one(y),sd,0) for x,y in itertools.combinations(ls,2) if C.FAMI[x]!=C.FAMI[y]]; L=[R2.lr(d,p.x,p.bor) for p in pr]; al=np.concatenate; B=al([p.bor for p in pr]); A=al(L); w=np.clip(np.exp(.7*(B-B.mean())),.2,4); g=R2.GRID[np.argmax([np.log1p(np.minimum(q*w,.6)*(np.exp(A)-1)).sum() for q in R2.GRID])]; inC=set()
    for p,q in zip(pr,L):
        pi=np.minimum(g*np.clip(np.exp(.7*(p.bor-B.mean())),.2,4),.6); po=pi*np.exp(q)/(1-pi+pi*np.exp(q))
        for (i,j),v in zip(p.links,po):
            if v>=.7: inC|={(p.a,int(p.ia[i])),(p.b,int(p.ib[j]))}
    R2.LEAVE=list(ls)+[h]; X=C.lang(h); best=np.full(len(X['L']),-6.)
    for l in ls:
        p=R2.Pair(d,h,l,one(h),one(l),sd,0); q=R2.lr(d,p.x,p.bor)
        for (i,j),v in zip(p.links,q): best[i]=max(best[i],v+(2.5 if (l,int(p.ib[j])) in inC else 0))
    o=best+.8*R2.rate(X['con'],R2.LEAVE)+np.random.default_rng(sd).random(len(best))*1e-6; t=np.argsort(-o)[:20]; R2.RAW.clear()
    return [(d,h,'+'.join(ls),k+1,X['Form'][i],X['mean'][i].replace('the ',''),float(o[i])) for k,i in enumerate(t)]
if __name__=='__main__':
    for d in ('Spanish','Russian'): R2.TAB[d]=R2.train_table([x for x in R2.ALLD if x!=d])
    R2.rates()
    for d in ('Spanish','Russian'): R2.LM[d]=R2.train_links(d,[x for x in R2.ALLD if x!=d]); R2.RAW.clear()
    J=[]
    for d,G in (('Spanish',C.SPAN),('Russian',C.RUSS)):
        for q,h in enumerate(sorted(G)): f=[l for l in sorted(G) if G[l]!=G[h]]; r=np.random.default_rng([q,808]); J.append((d,h,tuple(sorted(f[i] for i in r.permutation(len(f))[:_n])),q))
        for l in G: C.lang(l)
    with mp.get_context('fork').Pool(2) as p: o=p.map(job,J,chunksize=1)
    pd.DataFrame([y for r in o for y in r],columns=['donor','held_out','langs','rank','word','meaning','score']).to_csv(_out+'_top20.csv',index=False)
