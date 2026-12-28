"""Development on the World Loanword Database only: does using every available language help when loans are few, and how should evidence from
several languages be combined? Everything learned leaves the hidden donor out (as in run_shared2.py).   python dev_many.py <out prefix>"""
import os,sys,itertools,collections,pickle; os.environ['OMP_NUM_THREADS']='1'
_out=sys.argv[1]; sys.argv=['x']
import numpy as np,pandas as pd,multiprocessing as mp
import run_shared2 as R2
from rescore_shared2 import DF,IE
FAM=R2.FAM; top=lambda x:'Indo-European' if DF.get(x,x) in IE else DF.get(x,x)
def controls(d,ls):
    """a different donor for each language, none related to another donor or to a language in the set; natives only where that is impossible"""
    o=[]; used={FAM[l] for l in ls}
    for l in ls:
        c=[x for x,n in collections.Counter(R2.lang(l)['kind']).most_common() if x not in ('native',d) and n>=20 and top(x) not in used and x not in ls]; o.append(c[0] if c else 'none')
        if c: used.add(top(c[0]))
    return o
def masks(d,ls,kind,nmax,seed):
    ms=[]; own=controls(d,ls)
    for q,l in enumerate(ls):
        K=R2.lang(l)['kind']; m=np.isin(K,['native']+([d] if kind=='shared' else [own[q]] if kind=='different donors' else []))
        if nmax: r=np.random.default_rng([seed,q,811]); i=np.flatnonzero(m&(K!='native')); m[i]=False; m[r.permutation(i)[:nmax]]=True
        ms.append(m)
    return ms
def study(a):
    d,ls,kind,nmax,seed,ho,det=a; R2.LEAVE=list(ls); ms=masks(d,ls,kind,nmax,seed); NP=60 if det else 0
    pr=[R2.Pair(d,x,y,mx,my,seed,NP) for (x,mx),(y,my) in itertools.combinations(list(zip(ls,ms)),2) if FAM[x]!=FAM[y]]; L=[R2.lr(d,p.x,p.bor) for p in pr]; al=np.concatenate; B=al([p.bor for p in pr]); A=al(L); r=dict(donor=d,langs='+'.join(ls),k=len(ls),kind=kind,loans_each=nmax or 0,seed=seed)
    if det: obs=R2.stat(A,B); nul=np.array([R2.stat(al([R2.lr(d,*p.null[q]) for p in pr]),al([p.null[q][1] for p in pr])) for q in range(NP)]); r.update(z=(obs-nul.mean())/max(nul.std(),1.))
    w=np.clip(np.exp(.7*(B-B.mean())),.2,4); g=R2.GRID[np.argmax([np.log1p(np.minimum(q*w,.6)*(np.exp(A)-1)).sum() for q in R2.GRID])]; kd=lambda l,i:R2.lang(l)['kind'][i]; P=collections.defaultdict(float); n=ok=0
    for p,q in zip(pr,L):
        pi=np.minimum(g*np.clip(np.exp(.7*(p.bor-B.mean())),.2,4),.6); po=pi*np.exp(q)/(1-pi+pi*np.exp(q))
        for (i,j),v in zip(p.links,po):
            u,t=(p.a,int(p.ia[i])),(p.b,int(p.ib[j]))
            for x in (u,t): P[x]=max(P[x],v)
            if v>=.7: n+=1; ok+=kd(*u)==d and kd(*t)==d
    r.update(share=g,links=n,right=ok); H=[]
    for h in ho:
        R2.LEAVE=list(ls)+[h]; X=R2.lang(h); mh=np.isin(X['kind'],['native',d]); idx=np.flatnonzero(mh); W=np.full((len(idx),len(ls)),np.nan); Q=np.zeros((len(idx),len(ls)))
        for c,(l,m) in enumerate(zip(ls,ms)):
            p=R2.Pair(d,h,l,mh,m,seed,0); q=R2.lr(d,p.x,p.bor)
            for (i,j),v in zip(p.links,q):
                po=P[l,int(p.ib[j])]
                if not W[i,c]+2.5*Q[i,c]>=v+2.5*po: W[i,c]=v; Q[i,c]=po
        H.append(dict(donor=d,h=h,langs=ls,loans_each=nmax or 0,seed=seed,W=W,Q=Q,bor=R2.rate(X['con'][idx],R2.LEAVE),y=(X['kind'][idx]==d)*1))
    return r,H
if __name__=='__main__':
    for l in {l for v in R2.DONORS.values() for l in v}: R2.lang(l)
    R2.rates()
    with mp.get_context('fork').Pool(2) as p:
        for d,t,m in p.imap(R2.prep,R2.ALLD): R2.TAB[d],R2.LM[d]=t,m
    J=[]
    for d in R2.ALLD:
        Rr=R2.recips(d)
        for a,b in R2.pairs_of(d): R2.raw(d,a,b)
        for n,ss in ((20,5),(40,3),(None,1)):
            for s in range(ss): J.append((d,Rr,'shared',n,s,[],True))
            for s in range(min(ss,3)):
                for h in Rr:
                    ls=[l for l in Rr if FAM[l]!=FAM[h]]
                    if len({FAM[l] for l in ls})>=2: J.append((d,ls,'shared',n,s,[h],False))
        J+=[(d,Rr,'natives only',None,0,[],True),(d,Rr,'different donors',None,0,[],True)]
        for s in range(5):
            r=np.random.default_rng([s,33]); q=sorted(Rr[i] for i in r.permutation(len(Rr))[:max(4,len(Rr)-2)])
            if len(Rr)>4: J+=[(d,q,'natives only',None,s+1,[],True),(d,q,'different donors',None,s+1,[],True)]
    print(len(J),'tests',flush=True)
    with mp.get_context('fork').Pool(2) as p: o=p.map(study,J,chunksize=1)
    R=pd.DataFrame([x for x,_ in o]); R.to_csv(_out+'_sets.csv',index=False); pickle.dump([h for _,v in o for h in v],open(_out+'_held.pkl','wb')); q=R[R.z.notna()]
    print(q.groupby(['donor','k','kind','loans_each']).agg(n=('z','size'),zmin=('z','min'),zmed=('z','median'),zmax=('z','max'),links=('links','sum'),right=('right','sum')).round(1).to_string())
