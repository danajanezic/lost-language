"""lostlang3: lostlang2 plus one change. A single donor language may have TWO vowel classes (vowel harmony).
Its consonants, syllable counts and codas are shared by both classes; only the vowels differ. Two groups therefore count as
two donors only if something other than their vowels tells them apart."""
import os,sys,math,numpy as np
from numba import njit
import lostlang2 as L
from lostlang2 import AL,Space,native_model,score,pick,_add

@njit(cache=False)
def _pred2(T,G,i,cn,tn,cv,tv,base,al):
    """log probability of word i given a donor's shared counts (cn,tn) and one vowel class's counts (cv,tv)"""
    s=0.
    for j in range(T.shape[1]):
        t=T[i,j]
        if t<0: break
        g=G[i,j]
        if g==3: s+=np.log((cv[t]+al[g]*base[t])/(tv[g]+al[g])); cv[t]+=1; tv[g]+=1
        else: s+=np.log((cn[t]+al[g]*base[t])/(tn[g]+al[g])); cn[t]+=1; tn[g]+=1
    for j in range(T.shape[1]):
        t=T[i,j]
        if t<0: break
        g=G[i,j]
        if g==3: cv[t]-=1; tv[g]-=1
        else: cn[t]-=1; tn[g]-=1
    return s
@njit(cache=False)
def _add2(T,G,i,cn,tn,cv,tv,d):
    for j in range(T.shape[1]):
        t=T[i,j]
        if t<0: break
        g=G[i,j]
        if g==3: cv[t]+=d; tv[g]+=d
        else: cn[t]+=d; tn[g]+=d
@njit(cache=False)
def run_two(T,G,bg,base,al,K,V,seed,sweeps):
    """annealed search over donor k (0 = native) and vowel class c. State number: 0 or (k-1)*V+c+1. Returns evidence, states."""
    np.random.seed(seed); N=T.shape[0]; S=K*V; vt=base.size; ng=al.size
    cn=np.zeros((K+1,vt)); tn=np.zeros((K+1,ng)); cv=np.zeros((S+1,vt)); tv=np.zeros((S+1,ng)); nk=np.zeros(K+1); ns=np.zeros(S+1); z=np.zeros(N,np.int64)
    for i in range(N):
        k=np.random.randint(0,K+1); s=0 if k==0 else (k-1)*V+np.random.randint(0,V)+1; z[i]=s; nk[k]+=1; ns[s]+=1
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
                k=(s-1)//V+1; lp[s]=np.log(nk[k]+1.)+np.log((ns[s]+1.)/(nk[k]+V))+_pred2(T,G,i,cn[k],tn[k],cv[s],tv[s],base,al)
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
    for i in range(N):
        if z[i]==0: e+=bg[i]
    cn[:]=0; tn[:]=0; cv[:]=0; tv[:]=0
    for i in range(N):
        s=z[i]
        if s>0: k=(s-1)//V+1; e+=_pred2(T,G,i,cn[k],tn[k],cv[s],tv[s],base,al); _add2(T,G,i,cn[k],tn[k],cv[s],tv[s],1.)
    return e,z
def donors(z,V=2): return np.where(z==0,0,(z-1)//V+1)

def search(sp,Tn,Gn,T,G,multi,seed,Kmax,V=2,starts=3,sweeps=20):
    comps,base=native_model(sp,Tn,Gn,multi,seed); bg=score(comps,T); sc=[bg.sum()]; zs=[np.zeros(len(T),np.int64)]
    for K in range(1,Kmax+1):
        b=(-np.inf,None)
        for s in range(starts):
            v,z=run_two(T,G,bg,base,AL,K,V,(seed*1000+K*50+s)%2**31,sweeps)
            if v>b[0]: b=(v,z)
        sc.append(b[0]); zs.append(b[1])
    return np.array(sc),zs
def analyse(nat,W,nc,nv,multi,nnull,seed,Kmax,V=2):
    sp=Space(nc,nv); Tn,Gn=sp.enc(nat); T,G=sp.enc(W); sc,zs=search(sp,Tn,Gn,T,G,multi,seed,Kmax,V); r=np.random.default_rng(seed+77); N=len(W); m=min(N,len(nat)//3); q=[]
    for b in range(nnull):
        o=r.permutation(len(nat)); h,t=o[:m],o[m:]; s,_=search(sp,Tn[t],Gn[t],Tn[h],Gn[h],multi,seed*31+b+1,Kmax,V,2); g=(s[1:]-s[0])/np.arange(1,Kmax+1); q.append(max(0,g.max())*N/m)
    return sc,zs,np.array(q)
def decide(nat,W,nc,nv,nnull=19,seed=0,Kmax=4,V=2):
    """As lostlang2.decide, but one donor may have V vowel classes. Returns (number of donors, donor of each word, state of each word)."""
    sc,zs,q=analyse(nat,W,nc,nv,True,nnull,seed,Kmax,V); d=[donors(z,V) for z in zs]; k,z=pick(sc,d,q.max())
    if k==0: return 0,z,z
    b=next(i for i in range(len(d)) if len(set(d[i])-{0})==k and np.array_equal(np.unique(d[i],return_inverse=True)[1],np.unique(z,return_inverse=True)[1]))
    s1,z1,q1=analyse(nat,W,nc,nv,False,nnull,seed,Kmax,V)
    if pick(s1,[donors(x,V) for x in z1],q1.max())[0]==0: return 0,np.zeros(len(W),np.int64),np.zeros(len(W),np.int64)
    return k,z,zs[b]
def odds(nat,W,z,s,nc,nv,seed=0):
    """How much better each word fits its best found donor than the native vocabulary (log odds); also for the known native words."""
    sp=Space(nc,nv); Tn,Gn=sp.enc(nat); T,G=sp.enc(W); comps,base=native_model(sp,Tn,Gn,True,seed); st=[x for x in np.unique(s) if x>0]; K=int(z.max()); vt=sp.vt
    dn={x:int(z[s==x][0]) for x in st}; cn=np.zeros((K+1,vt)); tn=np.zeros((K+1,5)); cv=np.zeros((max(st)+1,vt)); tv=np.zeros((max(st)+1,5)); nk=np.bincount(z,minlength=K+1); ns=np.bincount(s)
    for i in range(len(W)):
        if s[i]>0: _add2(T,G,i,cn[z[i]],tn[z[i]],cv[s[i]],tv[s[i]],1.)
    def f(t,g,own):
        b=score(comps,t); o=np.full((len(t),K),-np.inf)
        for i in range(len(t)):
            x=s[i] if own else 0
            if x>0: _add2(t,g,i,cn[z[i]],tn[z[i]],cv[x],tv[x],-1.)
            for y in st: k=dn[y]; o[i,k-1]=np.logaddexp(o[i,k-1],_pred2(t,g,i,cn[k],tn[k],cv[y],tv[y],base,AL)+np.log(ns[y])-b[i])
            if x>0: _add2(t,g,i,cn[z[i]],tn[z[i]],cv[x],tv[x],1.)
        return o
    return f(T,G,True),f(Tn,Gn,False)
def label(nat,W,z,s,nc,nv,seed=0,limit=.10):
    """word-level check: a word is called a loan only if it fits a found donor better than all but `limit` of the known native words"""
    if z.max()==0: return z,np.full(len(W),-np.inf)
    o,on=odds(nat,W,z,s,nc,nv,seed); th=np.quantile(on.max(1),1-limit); return np.where(o.max(1)>th,o.argmax(1)+1,0),o.max(1)

# --- invented languages with vowel harmony, for testing
FRONT=[L.VN.index(v) for v in ('i','e','y')]; BACK=[L.VN.index(v) for v in ('a','o','u','ɨ')]
def make_harmony(rng):
    D=L.make_lang(rng)
    for a in (FRONT,BACK):
        if (D['vo'][a]>0).sum()<2: D['vo'][rng.choice(a,2,replace=False)]=rng.uniform(.1,.3,2)
    D['vo']/=D['vo'].sum(); D['h']=(rng.uniform(.35,.65),rng.uniform(.05,.25)); return D      # share of front words, share of words that ignore harmony
def word(D,rng):
    if 'h' not in D or rng.random()<D['h'][1]: return L.word({k:v for k,v in D.items() if k!='h'},rng)
    v=np.zeros(L.NV); a=FRONT if rng.random()<D['h'][0] else BACK; v[a]=D['vo'][a]; v/=v.sum(); w=L.word({**D,'vo':v},rng)
    return [x if x<L.NC or x-L.NC in a else L.NC+int(rng.choice(L.NV,p=v)) for x in w]                 # affixes agree too
def make_case(rng,harm,n,native_harm=False,share=.8,n_native=1000):
    """harm: one True/False per donor (does it have vowel harmony). share: part of the list that is loans."""
    R=make_harmony(rng) if native_harm else L.make_lang(rng); D=[make_harmony(rng) if h else L.make_lang(rng) for h in harm]; K=len(D)
    odd=lambda: L.odd_native({k:v for k,v in R.items() if k!='h'},rng)
    nat=[odd() if rng.random()<.1 else word(R,rng) for _ in range(n_native)]; nb=n if K==0 else int(round((1-share)*n)); W=[];y=[]
    for k in (rng.choice(K,size=n-nb,p=rng.dirichlet(np.full(K,20.))) if K else []): W.append(L.adapt(word(D[k],rng),R,rng)); y.append(int(k)+1)
    for i in range(nb): W.append(odd() if rng.random()<.1 else word(R,rng)); y.append(0)
    return nat,W,np.array(y)
