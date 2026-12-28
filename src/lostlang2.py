"""lostlang2: how many lost donor languages are in a word list, with false-alarm control.
Changes from version 1: (a) native vocabulary may have several sound patterns; (b) the evidence needed is set by
running the same search on the language's own known words; (c) fully doubled words can be set aside first."""
import numpy as np, math
from numba import njit
CONS=dict(p=(0,0,0),b=(1,0,0),t=(0,.25,0),d=(1,.25,0),ʈ=(0,.4,0),ɖ=(1,.4,0),k=(0,.7,0),g=(1,.7,0),q=(0,.8,0),ʔ=(0,1,0),m=(1,0,3),n=(1,.25,3),ɲ=(1,.55,3),ŋ=(1,.7,3),f=(0,.05,2),v=(1,.05,2),s=(0,.25,2),z=(1,.25,2),ʃ=(0,.35,2),ʒ=(1,.35,2),x=(0,.7,2),h=(0,1,2),ʦ=(0,.25,1),ʧ=(0,.35,1),ʤ=(1,.35,1),l=(1,.25,4),r=(1,.25,5),j=(1,.55,6),w=(1,.35,6))
VOW=dict(i=(1,0,0),e=(.6,0,0),a=(0,.5,0),o=(.6,1,1),u=(1,1,1),ɨ=(1,.5,0),ə=(.5,.5,0),y=(1,0,1))
CN,VN=list(CONS),list(VOW); NC,NV=len(CN),len(VN)
_c=np.array([CONS[c] for c in CN]); _v=np.array([VOW[v] for v in VN],float); _open=np.array([0,1,2,.5,3,3,3.5])
DC=np.array([[.6*(a[0]!=b[0])+2*abs(a[1]-b[1])+(0 if a[2]==b[2] else .7+.25*abs(_open[int(a[2])]-_open[int(b[2])])) for b in _c] for a in _c])
DV=np.array([[1.2*abs(a[0]-b[0])+abs(a[1]-b[1])+.5*abs(a[2]-b[2]) for b in _v] for a in _v])
CORE=[CN.index(c) for c in 'ptkmns']; CV=[VN.index(v) for v in 'aiu']
def make_lang(rng,conc=1.5):
    pc=np.where(np.isin(np.arange(NC),CORE),.92,.38); inv=np.flatnonzero(rng.random(NC)<pc); pv=np.where(np.isin(np.arange(NV),CV),.97,.4); vin=np.flatnonzero(rng.random(NV)<pv)
    if len(vin)<3: vin=np.array(sorted(CV))
    on=np.zeros(NC); on[inv]=rng.dirichlet(np.full(len(inv),conc)); vo=np.zeros(NV); vo[vin]=rng.dirichlet(np.full(len(vin),conc*1.5))
    cod=rng.choice(inv,size=min(len(inv),rng.integers(3,9)),replace=False); co=np.zeros(NC); co[cod]=rng.dirichlet(np.full(len(cod),conc))
    syl=rng.dirichlet([3,6,3]); L=dict(on=on,vo=vo,co=co,pon=rng.uniform(.75,1),pco=rng.uniform(.05,.6),syl=syl,ppre=rng.uniform(.1,.35),psuf=rng.uniform(.15,.5))
    def aff(pre):
        c,v=rng.choice(NC,p=on),NC+rng.choice(NV,p=vo); return [c,v] if pre or rng.random()<.5 else [v,rng.choice(NC,p=co)]
    L['pre']=[aff(1) for _ in range(2)]; L['suf']=[aff(0) for _ in range(2)]; return L
def word(L,rng):
    w=[]
    for i in range(1+rng.choice(3,p=L['syl'])):
        if rng.random()<L['pon'] or i>0: w.append(rng.choice(NC,p=L['on']))
        w.append(NC+rng.choice(NV,p=L['vo']))
        if rng.random()<L['pco']: w.append(rng.choice(NC,p=L['co']))
    if rng.random()<L['ppre']: w=list(L['pre'][rng.integers(2)])+w
    if rng.random()<L['psuf']: w=w+list(L['suf'][rng.integers(2)])
    return [int(x) for x in w]
def adapt(w,R,rng,tau=.12):
    inC=np.flatnonzero(R['on']>0); inV=np.flatnonzero(R['vo']>0); ep=NC+int(np.argmax(R['vo'])); out=[]
    for i,s in enumerate(w):
        if s<NC:
            t=int(inC[np.argmin(DC[s,inC]-tau*rng.gumbel(size=len(inC)))]); out.append(t); nxt=w[i+1] if i+1<len(w) else -1
            if (nxt==-1 or nxt<NC) and R['co'][t]==0:
                if rng.random()<.7: out.append(ep)
                else: out.pop()
        else: out.append(NC+int(inV[np.argmin(DV[s-NC,inV]-tau*rng.gumbel(size=len(inV)))]))
    return out if any(x>=NC for x in out) else out+[ep]
def odd_native(R,rng):
    w=word(R,rng); inC=np.flatnonzero(R['on']>0); inV=np.flatnonzero(R['vo']>0)
    return [(int(rng.choice(inC)) if s<NC else NC+int(rng.choice(inV))) if rng.random()<.5 else s for s in w]
def make_case(rng,K,n,contam=.2,kind='odd',n_native=1000,known_expr=0.):
    """known_expr: share of the KNOWN native vocabulary that is sound-imitating (real dictionaries contain such words)."""
    R=make_lang(rng); D=[make_lang(rng) for _ in range(K)]
    fav=(rng.choice(np.flatnonzero(R['on']>0),min(4,(R['on']>0).sum()),replace=False),rng.choice(np.flatnonzero(R['vo']>0),2,replace=False))
    def ex():
        s=[int(rng.choice(fav[0])),NC+int(rng.choice(fav[1]))]
        if rng.random()<.4: s.append(int(rng.choice(np.flatnonzero(R['co']>0))))
        return s+s
    nat=[ex() if rng.random()<known_expr else odd_native(R,rng) if rng.random()<.1 and known_expr else word(R,rng) for _ in range(n_native)]
    W=[];y=[]; nb=n if K==0 else int(round(contam*n))
    if K:
        for k in rng.choice(K,size=n-nb,p=rng.dirichlet(np.full(K,20.))): W.append(adapt(word(D[k],rng),R,rng)); y.append(int(k)+1)
    for i in range(nb): W.append(ex() if kind=='expressive' and i%2==0 else odd_native(R,rng) if kind=='odd' and (i%2==0 or K==0) else word(R,rng)); y.append(0)
    return nat,W,np.array(y)
def doubled(w): n=len(w); return n>=4 and n%2==0 and w[:n//2]==w[n//2:]
# --- method. Words are lists of ints: consonants 0..nc-1, vowels nc..nc+nv-1. Token groups: syllables, closed syllables, onsets, vowels, codas
class Space:
    def __init__(s,nc,nv): s.nc,s.nv=nc,nv; s.size=[7,5,nc,nv,nc]; s.off=np.cumsum([0]+s.size); s.vt=int(s.off[-1])
    def enc(s,W,M=24):
        T=np.full((len(W),M),-1); G=np.full((len(W),M),-1)
        for i,w in enumerate(W):
            n=len(w); cl=[j for j in range(n) if w[j]<s.nc and (j+1==n or w[j+1]<s.nc)]; cs=set(cl); t=[(0,min(sum(x>=s.nc for x in w),6)),(1,min(len(cl),4))]
            t+=[(3,x-s.nc) if x>=s.nc else (4,x) if j in cs else (2,x) for j,x in enumerate(w)]
            for j,(g,v) in enumerate(t[:M]): T[i,j]=s.off[g]+v; G[i,j]=g
        return T,G
@njit(cache=False)
def _pred(T,G,i,cnt,tot,base,al):
    s=0.
    for j in range(T.shape[1]):
        t=T[i,j]
        if t<0: break
        g=G[i,j]; s+=np.log((cnt[t]+al[g]*base[t])/(tot[g]+al[g])); cnt[t]+=1; tot[g]+=1
    for j in range(T.shape[1]):
        t=T[i,j]
        if t<0: break
        cnt[t]-=1; tot[G[i,j]]-=1
    return s
@njit(cache=False)
def _add(T,G,i,cnt,tot,d):
    for j in range(T.shape[1]):
        t=T[i,j]
        if t<0: break
        cnt[t]+=d; tot[G[i,j]]+=d
@njit(cache=False)
def run_one(T,G,bg,base,al,K,seed,sweeps):
    np.random.seed(seed); N=T.shape[0]; cnt=np.zeros((K+1,base.size)); tot=np.zeros((K+1,al.size)); nk=np.zeros(K+1); z=np.zeros(N,np.int64)
    for i in range(N):
        z[i]=np.random.randint(0,K+1); nk[z[i]]+=1
        if z[i]>0: _add(T,G,i,cnt[z[i]],tot[z[i]],1.)
    lp=np.zeros(K+1)
    for sw in range(sweeps+15):
        temp=max(0.,2.*(1-sw/(sweeps*.8))) if sw<sweeps else 0.
        ch=0
        for i in np.random.permutation(N):
            o=z[i]; nk[o]-=1
            if o>0: _add(T,G,i,cnt[o],tot[o],-1.)
            for k in range(K+1): lp[k]=np.log(nk[k]+1.)+(bg[i] if k==0 else _pred(T,G,i,cnt[k],tot[k],base,al))
            if temp>.05:
                q=lp/temp; q=np.exp(q-q.max()); r=np.random.random()*q.sum(); k=0
                while k<K and r>q[k]: r-=q[k]; k+=1
            else: k=int(np.argmax(lp))
            if k!=o: ch+=1
            z[i]=k; nk[k]+=1
            if k>0: _add(T,G,i,cnt[k],tot[k],1.)
        if sw>=sweeps and ch==0: break
    s=math.lgamma(K+1.)-math.lgamma(N+K+1.)
    for k in range(K+1): s+=math.lgamma(nk[k]+1.)
    for i in range(N):
        if z[i]==0: s+=bg[i]
    c2=np.zeros(base.size); t2=np.zeros(al.size)
    for k in range(1,K+1):
        c2[:]=0; t2[:]=0
        for i in range(N):
            if z[i]==k: s+=_pred(T,G,i,c2,t2,base,al); _add(T,G,i,c2,t2,1.)
    return s,z
AL=np.array([3.,3.,6.,3.,4.]); LAM=(0.,.3,.6,.9); RESERVE=.5   # share of native probability always kept for irregular words
def native_model(sp,T,G,multi,seed=0):
    """p0 (one pattern), flat (irregular words) and, if multi, several patterns found inside the known native words."""
    c=np.bincount(T[T>=0],minlength=sp.vt).astype(float); p=np.zeros(sp.vt); f=np.zeros(sp.vt)
    for g in range(5):
        a,b=sp.off[g],sp.off[g+1]; x=c[a:b]; allc=c[sp.off[2]:sp.off[3]]+c[sp.off[4]:sp.off[5]]   # an irregular word may put any consonant of the language in any slot
        u=((allc>0)*1.+1e-6) if g in(2,4) else ((x>0)*1.+1e-6) if g==3 else x+.5; u=u/u.sum(); q=(x+3*u)/(x.sum()+3); e=np.full(b-a,1/(b-a))
        if g>1: q=.98*q+.02*e; u=.98*u+.02*e
        p[a:b]=q; f[a:b]=u
    comps=[((1-l)*p+l*f,.25) for l in LAM]
    if multi and len(T)>=100:
        r=np.random.default_rng(seed); ii=r.permutation(len(T))[:600]; t,h=T[ii],G[ii]; bg=score([(q,w) for q,w in comps],t); base=.5*p+.5*f; best=(bg.sum(),None,0)
        for K in range(1,7):
            for s in range(2):
                v,z=run_one(t,h,bg,base,AL,K,seed*100+K*7+s,15)
                if v>best[0]: best=(v,z,K)
        if best[2]:
            z=best[1]; n=len(z); comps=[(q,w*max(RESERVE/(1-RESERVE)*(1-(z==0).mean())+(z==0).mean(),(z==0).sum()/n,1e-3)) for q,w in comps]
            for k in range(1,best[2]+1):
                m=z==k
                if m.sum()<5: continue
                x=np.bincount(t[m][t[m]>=0],minlength=sp.vt).astype(float); q=np.zeros(sp.vt)
                for g in range(5): a,b=sp.off[g],sp.off[g+1]; q[a:b]=(x[a:b]+AL[g]*base[a:b])/(x[a:b].sum()+AL[g])
                comps.append((q,m.sum()/n))
            s=sum(w for _,w in comps); comps=[(q,w/s) for q,w in comps]
    return comps,.5*p+.5*f
def score(comps,T):
    m=T>=0; t=np.where(m,T,0); return np.logaddexp.reduce([np.where(m,np.log(q)[t],0).sum(1)+np.log(w) for q,w in comps],0)
def search(sp,Tn,Gn,T,G,multi,seed,Kmax=5,starts=3,sweeps=20):
    comps,base=native_model(sp,Tn,Gn,multi,seed); bg=score(comps,T); sc=[];zs=[]
    for K in range(Kmax+1):
        b=(-np.inf,None)
        for s in range(1 if K==0 else starts):
            v,z=run_one(T,G,bg,base,AL,K,(seed*1000+K*50+s)%2**31,sweeps)
            if v>b[0]: b=(v,z)
        sc.append(b[0]); zs.append(b[1])
    return np.array(sc),zs
def pick(sc,zs,margin):
    b=0
    for K in range(1,len(sc)):
        if sc[K]-sc[b]>margin*(K-b): b=K
    z=zs[b]; u=[k for k in range(1,b+1) if (z==k).any()]; o=np.zeros_like(z)
    for n,k in enumerate(u,1): o[z==k]=n
    return len(u),o
def analyse(nat,W,nc,nv,multi=True,nnull=19,seed=0,Kmax=5):
    """Returns gains by K, groupings, and the null statistic from `nnull` samples of the known native words."""
    sp=Space(nc,nv); Tn,Gn=sp.enc(nat); T,G=sp.enc(W); sc,zs=search(sp,Tn,Gn,T,G,multi,seed,Kmax); r=np.random.default_rng(seed+77); N=len(W); m=min(N,len(nat)//3); q=[]
    for b in range(nnull):
        o=r.permutation(len(nat)); h,t=o[:m],o[m:]; s,_=search(sp,Tn[t],Gn[t],Tn[h],Gn[h],multi,seed*31+b+1,Kmax); g=(s[1:]-s[0])/np.arange(1,Kmax+1); q.append(max(0,g.max())*N/m)
    return sc,zs,np.array(q)

def label(nat,W,z,nc,nv,seed=0,limit=.10):
    """Second check, word by word: call a word a loan only if it fits a found donor better than all but `limit` of the known native words do."""
    if z.max()==0: return z
    sp=Space(nc,nv); Tn,Gn=sp.enc(nat); T,G=sp.enc(W); comps,base=native_model(sp,Tn,Gn,True,seed); K=z.max(); cnt=np.zeros((K+1,sp.vt)); tot=np.zeros((K+1,5)); n=np.bincount(z,minlength=K+1)
    for i in range(len(W)):
        if z[i]>0: _add(T,G,i,cnt[z[i]],tot[z[i]],1.)
    def odds(t,g,own):
        b=score(comps,t); o=np.zeros((len(t),K))
        for i in range(len(t)):
            if own is not None and own[i]>0: _add(t,g,i,cnt[own[i]],tot[own[i]],-1.)
            for k in range(1,K+1): o[i,k-1]=_pred(t,g,i,cnt[k],tot[k],base,AL)+np.log(n[k])-b[i]
            if own is not None and own[i]>0: _add(t,g,i,cnt[own[i]],tot[own[i]],1.)
        return o
    th=np.quantile(odds(Tn,Gn,None).max(1),1-limit); o=odds(T,G,z); return np.where(o.max(1)>th,o.argmax(1)+1,0)

def decide(nat,W,nc,nv,nnull=19,seed=0):
    """Full procedure. A lost language is reported only if it stands out under BOTH native models (one sound pattern, several patterns).
    The count and grouping come from the several-pattern model. Returns (donors, group of each word, 0 = native)."""
    sc,zs,q=analyse(nat,W,nc,nv,True,nnull,seed); k,z=pick(sc,zs,q.max())
    if k:
        s1,z1,q1=analyse(nat,W,nc,nv,False,nnull,seed)
        if pick(s1,z1,q1.max())[0]==0: k,z=0,np.zeros(len(W),np.int64)
    return k,z,pick(sc,zs,0.)
