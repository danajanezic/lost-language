"""Step 4: no trusted native list. The native sound pattern is learned from the same list that may hide loans.
The larger group is taken to be native. Because every language has some inner structure, the strength of a second group is
judged against the same measurement on word lists of real languages known to be free of loans, not against zero."""
import os,sys,numpy as np
import lostlang2 as L, lostlang3 as M
def fit(W,nc,nv,seed=0,K=1,rounds=5,V=2,starts=3):
    """alternate: learn native pattern from the words now called native, then look for K foreign groups. Returns gain per word, odds, groups"""
    sp=L.Space(nc,nv); T,G=sp.enc(W); N=len(W); nat=np.ones(N,bool); best=None
    for it in range(rounds):
        comps,base=L.native_model(sp,T[nat],G[nat],False,seed); bg=L.score(comps,T); b=(-np.inf,None)
        for s in range(starts):
            v,z=M.run_two(T,G,bg,base,L.AL,K,V,(seed*997+it*31+s)%2**31,20)
            if v>b[0]: b=(v,z)
        gain=(b[0]-bg.sum())/N; z=b[1]; new=z==0
        if new.mean()<.5:                                          # the foreign group must stay the smaller one
            if best is None: best=(gain,z,nat.copy())
            break
        best=(gain,z,nat.copy())
        if (new==nat).all(): break
        nat=new
    gain,z,nat=best; Wn=[w for w,q in zip(W,nat) if q]
    if z.max()==0: return 0.,np.zeros(N),z
    comps,base=L.native_model(sp,T[nat],G[nat],False,seed); od=_odds(sp,T,G,comps,base,z,V); return gain,od,z
def _odds(sp,T,G,comps,base,s,V):
    z=M.donors(s,V); K=z.max(); vt=sp.vt; cn=np.zeros((K+1,vt)); tn=np.zeros((K+1,5)); cv=np.zeros((s.max()+1,vt)); tv=np.zeros((s.max()+1,5)); ns=np.bincount(s); st=[x for x in np.unique(s) if x]
    for i in range(len(s)):
        if s[i]: M._add2(T,G,i,cn[z[i]],tn[z[i]],cv[s[i]],tv[s[i]],1.)
    b=L.score(comps,T); o=np.full(len(s),-np.inf); dn={x:(x-1)//V+1 for x in st}
    for i in range(len(s)):
        if s[i]: M._add2(T,G,i,cn[z[i]],tn[z[i]],cv[s[i]],tv[s[i]],-1.)
        for y in st: o[i]=np.logaddexp(o[i],M._pred2(T,G,i,cn[dn[y]],tn[dn[y]],cv[y],tv[y],base,L.AL)+np.log(ns[y])-b[i])
        if s[i]: M._add2(T,G,i,cn[z[i]],tn[z[i]],cv[s[i]],tv[s[i]],1.)
    return o
def fit_sym(W,nc,nv,seed=0,V=1,starts=4,min_share=.02):
    """Two groups on equal terms, both learned from the list; a third, fixed 'irregular' pattern catches odd words. The larger group is called native.
    Returns gain per word of two groups over one, log odds of the smaller group for each word, and the grouping (1 = smaller group)."""
    sp=L.Space(nc,nv); T,G=sp.enc(W); N=len(W); comps,base=L.native_model(sp,T,G,False,seed); irr=[(comps[-1][0],1.)]; bg=L.score(irr,T); r=[]
    for K in (1,2):
        b=(-np.inf,None)
        for s in range(starts):
            v,z=M.run_two(T,G,bg,base,L.AL,K,V,(seed*997+K*31+s)%2**31,30)
            if v>b[0]: b=(v,z)
        r.append(b)
    gain=(r[1][0]-r[0][0])/N; s=r[1][1]; z=M.donors(s,V); n=np.bincount(z,minlength=3); small=1 if n[1]<n[2] else 2; big=3-small
    if n[small]<min_share*N: return gain,atypical(W,nc,nv),np.zeros(N,int)
    o=np.zeros((N,2)); vt=sp.vt; cn=np.zeros((3,vt)); tn=np.zeros((3,5)); cv=np.zeros((2*V+1,vt)); tv=np.zeros((2*V+1,5)); ns=np.bincount(s,minlength=2*V+1)
    for i in range(N):
        if s[i]: M._add2(T,G,i,cn[z[i]],tn[z[i]],cv[s[i]],tv[s[i]],1.)
    for i in range(N):
        if s[i]: M._add2(T,G,i,cn[z[i]],tn[z[i]],cv[s[i]],tv[s[i]],-1.)
        for j,k in enumerate((big,small)): o[i,j]=np.logaddexp.reduce([M._pred2(T,G,i,cn[k],tn[k],cv[y],tv[y],base,L.AL)+np.log(ns[y]+.5) for y in range((k-1)*V+1,k*V+1)])
        if s[i]: M._add2(T,G,i,cn[z[i]],tn[z[i]],cv[s[i]],tv[s[i]],1.)
    return gain,o[:,1]-o[:,0],(z==small).astype(int)
def atypical(W,nc,nv):
    """simple rival: how unlike the whole list each word is, per sound"""
    sp=L.Space(nc,nv); T,G=sp.enc(W); return -L.score(L.native_model(sp,T,G,False,0)[0],T)/(T>=0).sum(1)
