"""lostlang4: known neighbours are explained away first.
Every word is native, or a loan from a known neighbour (sound pattern + likeness to that neighbour's dictionary), or from an unknown language
(sound pattern only). The number of unknown languages is judged by how much evidence an extra, unknown group adds."""
import math,numpy as np
from numba import njit
import lostlang2 as L, lostlang3 as M
from lostlang2 import AL,Space,native_model,score
from lostlang3 import _pred2,_add2

@njit(cache=False)
def run(T,G,bg,base,al,E,V,seed,sweeps):
    """E[i,k-1]: extra log evidence that word i belongs to donor k (dictionary likeness for known donors, 0 for unknown ones)"""
    np.random.seed(seed); N=T.shape[0]; K=E.shape[1]; S=K*V; vt=base.size; ng=al.size
    cn=np.zeros((K+1,vt)); tn=np.zeros((K+1,ng)); cv=np.zeros((S+1,vt)); tv=np.zeros((S+1,ng)); nk=np.zeros(K+1); ns=np.zeros(S+1); z=np.zeros(N,np.int64)
    for i in range(N):
        k=np.random.randint(0,K+1); j=int(np.argmax(E[i])) if K>0 else 0
        if K>0 and E[i,j]>1.5: k=j+1                                             # start clear dictionary matches in their own group
        s=0 if k==0 else (k-1)*V+np.random.randint(0,V)+1; z[i]=s; nk[k]+=1; ns[s]+=1
        if s>0: _add2(T,G,i,cn[k],tn[k],cv[s],tv[s],1.)
    lp=np.zeros(S+1)
    for sw in range(sweeps+15):
        temp=max(0.,2.*(1-sw/(sweeps*.8))) if sw<sweeps else 0.
        ch=0
        for i in np.random.permutation(N):
            o=z[i]; ko=0 if o==0 else (o-1)//V+1; nk[ko]-=1; ns[o]-=1
            if o>0: _add2(T,G,i,cn[ko],tn[ko],cv[o],tv[o],-1.)
            lp[0]=np.log(nk[0]+1.)+bg[i]
            for s in range(1,S+1):
                k=(s-1)//V+1; lp[s]=np.log(nk[k]+1.)+np.log((ns[s]+1.)/(nk[k]+V))+_pred2(T,G,i,cn[k],tn[k],cv[s],tv[s],base,al)+E[i,k-1]
            if temp>.05:
                q=lp/temp; q=np.exp(q-q.max()); r=np.random.random()*q.sum(); s=0
                while s<S and r>q[s]: r-=q[s]; s+=1
            else: s=int(np.argmax(lp))
            if s!=o: ch+=1
            k=0 if s==0 else (s-1)//V+1; z[i]=s; nk[k]+=1; ns[s]+=1
            if s>0: _add2(T,G,i,cn[k],tn[k],cv[s],tv[s],1.)
        if sw>=sweeps and ch==0: break
    e=math.lgamma(K+1.)-math.lgamma(N+K+1.)
    for k in range(K+1): e+=math.lgamma(nk[k]+1.)
    for k in range(1,K+1):
        e+=math.lgamma(float(V))-math.lgamma(nk[k]+V)
        for c in range(V): e+=math.lgamma(ns[(k-1)*V+c+1]+1.)
    cn[:]=0; tn[:]=0; cv[:]=0; tv[:]=0
    for i in range(N):
        s=z[i]
        if s==0: e+=bg[i]
        else: k=(s-1)//V+1; e+=_pred2(T,G,i,cn[k],tn[k],cv[s],tv[s],base,al)+E[i,k-1]; _add2(T,G,i,cn[k],tn[k],cv[s],tv[s],1.)
    return e,z

def fit(nat,W,E,nc,nv,mmax=2,seed=0,V=2,starts=4,sweeps=25,multi=True):
    """E: words x known donors. Returns evidence for 0..mmax unknown languages and the donor of every word (1..k known, then unknown)"""
    sp=Space(nc,nv); Tn,Gn=sp.enc(nat); T,G=sp.enc(W); comps,base=native_model(sp,Tn,Gn,multi,seed); bg=score(comps,T); kn=E.shape[1]; ev=[];zs=[]
    for m in range(mmax+1):
        X=np.hstack([E,np.zeros((len(W),m))]).astype(float)
        if X.shape[1]==0: ev.append(bg.sum()); zs.append(np.zeros(len(W),int)); continue
        b=(-np.inf,None)
        for s in range(starts):
            v,z=run(T,G,bg,base,AL,X,V,(seed*1000+m*50+s)%2**31,sweeps)
            if v>b[0]: b=(v,z)
        ev.append(b[0]); zs.append(M.donors(b[1],V))
    return np.array(ev),zs
