"""Pair-specific sound correspondences learned from the two vocabularies themselves, with cross-fitting.
The general table knows which sounds replace which in borrowing at large. Old loans are separated by regular changes special to the two languages. Here
the table is adjusted for one pair: words of half the meanings whose same-meaning match is already better than chance (p at most .05) are aligned, the
aligned sound pairs are counted, and the table is moved towards them (shrunk towards the general table by w pseudo-counts). The adjusted table then
scores ONLY the other half of the meanings; the halves are swapped. Chance values and the list rule are those of run_withheld3.py."""
import numpy as np, collections, shared2 as S2
def chance(Z,cons,o,only=None):
    p=np.full(Z.shape[0],np.nan); best=np.full(Z.shape[0],-1)
    for n,c in enumerate(cons):
        js=o.get(c)
        if not js or (only is not None and c not in only): continue
        k=int(np.argmax(Z[n,js])); obs=Z[n,js][k]; rest=np.ones(Z.shape[1],bool); rest[js]=False; z=Z[n,rest]; u=np.quantile(z,.9); ex=z[z>u]-u
        q=.1*np.exp(-(obs-u)/max(ex.mean(),1e-9)) if (obs>u and len(ex)>=20) else ((z>=obs).sum()+1)/(len(z)+1); p[n]=1-(1-min(q,1.))**len(js); best[n]=js[k]
    return p,best
def bh(p,level=.10):
    idx=np.nonzero(~np.isnan(p))[0]; o=idx[np.argsort(p[idx],kind='stable')]; m=len(o); ok=np.nonzero(p[o]<=level*np.arange(1,m+1)/m)[0]; return (o[:ok.max()+1] if len(ok) else o[:0]),m
def adapted(RA,rl,rcon,A,la,acon,P0,g,rounds=3,w=150.,adapt=True):
    """chance value of every recipient word, each scored with a table that never saw its meaning"""
    o=collections.defaultdict(list)
    for n,c in enumerate(acon): o[c].append(n)
    selfs=lambda X,lx: np.array([S2.score(X[n,:lx[n]],X[n,:lx[n]],P0,g,.6) for n in range(len(lx))]); den=np.maximum(np.minimum(selfs(RA,rl)[:,None],selfs(A,la)[None,:]),1e-6)
    zm=lambda P: S2.simmat(RA,rl,A,la,P,g,.6).astype(float)/den
    if not adapt: return chance(zm(P0),rcon,o)[0],None
    fa=np.bincount(np.concatenate([RA[n,:rl[n]] for n in range(len(rl))]),minlength=S2.K0)+1.; fb=np.bincount(np.concatenate([A[n,:la[n]] for n in range(len(la))]),minlength=S2.K0)+1.; E=np.outer(fa/fa.sum(),fb/fb.sum()); e0=E*np.exp(P0); e0/=e0.sum()
    cs=sorted(set(rcon)&set(o)); F=[set(cs[0::2]),set(cs[1::2])]; p=np.full(len(rl),np.nan); used=[]
    for h in (0,1):
        P=P0.copy()
        for _ in range(rounds):
            pt,best=chance(zm(P),rcon,o,only=F[h]); C=np.zeros((S2.K0,S2.K0)); n=0
            for i in np.nonzero(pt<=.05)[0]:
                n+=1
                for x,y in S2.align(RA[i,:rl[i]],A[best[i],:la[best[i]]],P,g):
                    if x>=0 and y>=0: C[x,y]+=1
            q=(C+w*e0)/(C.sum()+w); P=np.clip(P0+np.log(q/e0),-4,5)
        used.append(n); ph,_=chance(zm(P),rcon,o,only=F[1-h]); m=~np.isnan(ph); p[m]=ph[m]
    return p,used
