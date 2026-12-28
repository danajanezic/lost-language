"""Invented-language test: how many lost donor languages are in a list of borrowed words?
simulate -> adapt donor words to the borrowing language -> delete donors -> infer number of donors + groups."""
import numpy as np, math
from numba import njit
# consonants: (voiced, place 0 lips..1 glottis, manner)   manner: 0 plosive 1 affricate 2 fricative 3 nasal 4 lateral 5 tap 6 approximant
CONS = dict(p=(0,0,0),b=(1,0,0),t=(0,.25,0),d=(1,.25,0),ʈ=(0,.4,0),ɖ=(1,.4,0),k=(0,.7,0),g=(1,.7,0),q=(0,.8,0),ʔ=(0,1,0),
 m=(1,0,3),n=(1,.25,3),ɲ=(1,.55,3),ŋ=(1,.7,3),f=(0,.05,2),v=(1,.05,2),s=(0,.25,2),z=(1,.25,2),ʃ=(0,.35,2),ʒ=(1,.35,2),
 x=(0,.7,2),h=(0,1,2),ʦ=(0,.25,1),ʧ=(0,.35,1),ʤ=(1,.35,1),l=(1,.25,4),r=(1,.25,5),j=(1,.55,6),w=(1,.35,6))
VOW = dict(i=(1,0,0),e=(.6,0,0),a=(0,.5,0),o=(.6,1,1),u=(1,1,1),ɨ=(1,.5,0),ə=(.5,.5,0),y=(1,0,1))
CN,VN=list(CONS),list(VOW); NC,NV=len(CN),len(VN); P=NC+NV; NAMES=CN+VN
_c=np.array([CONS[c] for c in CN]); _v=np.array([VOW[v] for v in VN],float)
_open=np.array([0,1,2,0.5,3,3,3.5])
DC=np.array([[0.6*(a[0]!=b[0])+2.0*abs(a[1]-b[1])+(0 if a[2]==b[2] else 0.7+0.25*abs(_open[int(a[2])]-_open[int(b[2])])) for b in _c] for a in _c])
DV=np.array([[1.2*abs(a[0]-b[0])+1.0*abs(a[1]-b[1])+0.5*abs(a[2]-b[2]) for b in _v] for a in _v])
CORE=[CN.index(c) for c in 'ptkmns']; CV=[VN.index(v) for v in 'aiu']

def make_lang(rng, conc=1.5):
    pc=np.where(np.isin(np.arange(NC),CORE),.92,.38); inv=np.flatnonzero(rng.random(NC)<pc)
    pv=np.where(np.isin(np.arange(NV),CV),.97,.4);   vin=np.flatnonzero(rng.random(NV)<pv)
    if len(vin)<3: vin=np.array(sorted(CV))
    on=np.zeros(NC); on[inv]=rng.dirichlet(np.full(len(inv),conc))
    vo=np.zeros(NV); vo[vin]=rng.dirichlet(np.full(len(vin),conc*1.5))
    cod=rng.choice(inv,size=min(len(inv),rng.integers(3,9)),replace=False); co=np.zeros(NC); co[cod]=rng.dirichlet(np.full(len(cod),conc))
    syl=rng.dirichlet([3,6,3]); L=dict(on=on,vo=vo,co=co,pon=rng.uniform(.75,1),pco=rng.uniform(.05,.6),syl=syl,ppre=rng.uniform(.1,.35),psuf=rng.uniform(.15,.5))
    def aff(pre):
        c,v=rng.choice(NC,p=on),NC+rng.choice(NV,p=vo)
        return [c,v] if pre or rng.random()<.5 else [v,rng.choice(NC,p=co)]
    L['pre']=[aff(1) for _ in range(2)]; L['suf']=[aff(0) for _ in range(2)]
    return L
def blend(A,B,s):
    """s=0: B as is; s=1: B has A's sound pattern (its affixes stay its own)."""
    o=dict(B)
    for k in ('on','vo','co','syl','pon','pco'): o[k]=s*np.asarray(A[k])+(1-s)*np.asarray(B[k])
    return o
def word(L,rng,affix=True):
    w=[]
    for i in range(1+rng.choice(3,p=L['syl']/L['syl'].sum())):
        if rng.random()<L['pon'] or i>0: w.append(int(rng.choice(NC,p=L['on']/L['on'].sum())))
        w.append(NC+int(rng.choice(NV,p=L['vo']/L['vo'].sum())))
        if rng.random()<L['pco']: w.append(int(rng.choice(NC,p=L['co']/L['co'].sum())))
    if affix:
        if rng.random()<L['ppre']: w=list(L['pre'][rng.integers(2)])+w
        if rng.random()<L['psuf']: w=w+list(L['suf'][rng.integers(2)])
    return [int(x) for x in w]
def adapt(w,R,rng,tau=.12):
    """Each donor sound -> close sound the borrower has (some noise); illegal syllable ends repaired."""
    inC=np.flatnonzero(R['on']>0); inV=np.flatnonzero(R['vo']>0); ep=NC+int(np.argmax(R['vo'])); out=[]
    for i,s in enumerate(w):
        if s<NC:
            t=int(inC[np.argmin(DC[s,inC]+tau*rng.gumbel(size=len(inC))*-1)]); out.append(t)
            nxt=w[i+1] if i+1<len(w) else -1
            if (nxt==-1 or nxt<NC) and R['co'][t]==0:
                if rng.random()<.7: out.append(ep)
                else: out.pop()
        else: out.append(NC+int(inV[np.argmin(DV[s-NC,inV]-tau*rng.gumbel(size=len(inV)))]))
    return out if any(x>=NC for x in out) else out+[ep]
def odd_native(R,rng):
    """Native word that changed irregularly: about half its sounds swapped at random for others the language has."""
    w=word(R,rng); inC=np.flatnonzero(R['on']>0); inV=np.flatnonzero(R['vo']>0)
    return [ (int(rng.choice(inC)) if s<NC else NC+int(rng.choice(inV))) if rng.random()<.5 else s for s in w]
def expressive(R,rng,fav):
    """Sound-imitating words: doubled syllable drawn from a small favoured set of sounds."""
    c,v=fav; s=[int(rng.choice(c)),NC+int(rng.choice(v))]
    if rng.random()<.4: s.append(int(rng.choice(np.flatnonzero(R['co']>0))))
    return s+s
def make_case(rng,K,nloan,contam=.2,sim=0.,kind='odd',n_native=1000):
    """contam = share of the list that is really native (half ordinary, half odd). nloan = list size."""
    R=make_lang(rng); D=[make_lang(rng) for _ in range(K)]
    D=[D[0]]+[blend(D[0],d,sim) for d in D[1:]] if K else []
    nat=[word(R,rng) for _ in range(n_native)]; W=[];y=[]
    nb=nloan if K==0 else int(round(contam*nloan)); nl=nloan-nb
    if K:
        sh=rng.dirichlet(np.full(K,20.)); lab=rng.choice(K,size=nl,p=sh)
        for k in lab: W.append(adapt(word(D[k],rng),R,rng)); y.append(k+1)
    fav=(rng.choice(np.flatnonzero(R['on']>0),4,replace=False),rng.choice(np.flatnonzero(R['vo']>0),2,replace=False))
    for i in range(nb):
        W.append(expressive(R,rng,fav) if kind=='expressive' and i%2==0 else odd_native(R,rng) if (kind=='odd' and (i%2==0 or K==0)) else word(R,rng)); y.append(0)
    return nat,W,np.array(y)

# ---- representation: each word -> categorical tokens in groups
G_SYL,G_CC,G_INI,G_FIN,G_C,G_V,G_COD=range(7)
Q=P+1
SIZE=[7,5,Q*Q,Q*Q,NC,NV,NC]; OFF=np.cumsum([0]+SIZE); VT=OFF[-1]
def tokens(w,mode):
    t=[]; nv=sum(s>=NC for s in w); cc=sum(1 for i in range(len(w)) if w[i]<NC and (i+1==len(w) or w[i+1]<NC))
    t.append((G_SYL,min(nv,6))); t.append((G_CC,min(cc,4))); n=len(w); lo,hi=0,n
    if mode=='affix':
        a=w[:2] if n>=2 else w[:1]+[P]; t.append((G_INI,a[0]*Q+a[1])); lo=2
        if n>=4: t.append((G_FIN,w[-2]*Q+w[-1])); hi=n-2
        elif n==3: t.append((G_FIN,P*Q+w[-1])); hi=2
    for i in range(lo,hi):
        s=w[i]
        if s>=NC: t.append((G_V,s-NC))
        elif i+1==n or w[i+1]<NC: t.append((G_COD,s))
        else: t.append((G_C,s))
    return t
def encode(W,mode,M=24):
    T=np.full((len(W),M),-1); G=np.full((len(W),M),-1)
    for i,w in enumerate(W):
        for j,(g,v) in enumerate(tokens(w,mode)[:M]): T[i,j]=OFF[g]+v; G[i,j]=g
    return T,G
def base_probs(nat,mode):
    """Native profile p0 (smoothed) and a 'flat' profile over what the language allows."""
    T,G=encode(nat,mode); c=np.bincount(T[T>=0],minlength=VT).astype(float); p=np.zeros(VT); flat=np.zeros(VT)
    allS=np.array([s for w in nat for s in w]); u=np.bincount(allS,minlength=Q).astype(float); u=(u>0)*1.0; u[P]=.3; uu=u/u.sum()
    f=np.bincount(allS,minlength=Q).astype(float)+.3*u; f[P]=f.sum()*.01; f/=f.sum()
    for g in range(7):
        a,b=OFF[g],OFF[g+1]
        if g in(G_INI,G_FIN):   # irregular native words keep the language's C/V shape; only the sounds are unpredictable
            cls=np.array([0]*NC+[1]*NV+[2]); cp=np.zeros((3,3)); M_=c[a:b].reshape(Q,Q)
            for i in range(3):
                for j in range(3): cp[i,j]=M_[cls==i][:,cls==j].sum()+.5
            cp/=cp.sum(); cu=np.array([u[cls==k].sum() for k in range(3)]); w1=u/cu[cls]
            fl=(np.outer(w1,w1)*cp[cls][:,cls]).ravel(); bb=np.outer(f,f).ravel()
        else:
            if g in (G_C,G_COD): fl=u[:NC]+1e-6
            elif g==G_V: fl=u[NC:P]+1e-6
            else: fl=c[a:b]+.5
            fl=fl/fl.sum(); bb=fl
        s=30. if g in(G_INI,G_FIN) else 3.
        p[a:b]=(c[a:b]+s*bb+1e-9)/(c[a:b].sum()+s+1e-9*(b-a)); flat[a:b]=fl+1e-9; flat[a:b]/=flat[a:b].sum()
    return p,flat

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
        temp=max(0.,2.0*(1-sw/(sweeps*0.8))) if sw<sweeps else 0.
        ch=0
        for i in np.random.permutation(N):
            o=z[i]; nk[o]-=1
            if o>0: _add(T,G,i,cnt[o],tot[o],-1.)
            for k in range(K+1): lp[k]=np.log(nk[k]+1.)+(bg[i] if k==0 else _pred(T,G,i,cnt[k],tot[k],base,al))
            if temp>0.05:
                q=lp/max(temp,.05); q=np.exp(q-q.max()); r=np.random.random()*q.sum(); k=0
                while k<K and r>q[k]: r-=q[k]; k+=1
            else: k=int(np.argmax(lp))
            if k!=o: ch+=1
            z[i]=k; nk[k]+=1
            if k>0: _add(T,G,i,cnt[k],tot[k],1.)
        if sw>=sweeps and ch==0: break
    # exact joint log p(words, grouping | K)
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
DEF=dict(mode='unigram',al=(3.,3.,8.,8.,6.,3.,4.),mix=.5)
def fit(nat,W,seed=0,Kmax=5,starts=6,sweeps=30,mode='unigram',al=DEF['al'],mix=.5,margin=0.):
    p,flat=base_probs(nat,mode); T,G=encode(W,mode); m=T>=0
    LL=[np.where(m,np.log(((1-l)*p+l*flat)[np.where(m,T,0)]),0).sum(1) for l in (0.,.3,.6,.9)]
    bg=np.logaddexp.reduce(np.array(LL),0)-np.log(4); base=(1-mix)*p+mix*flat; al=np.array(al); sc=[];zs=[]
    for K in range(Kmax+1):
        best=(-np.inf,None)
        for s in range(1 if K==0 else starts):
            v,z=run_one(T,G,bg,base,al,K,seed*1000+K*50+s,sweeps)
            if v>best[0]: best=(v,z)
        sc.append(best[0]); zs.append(best[1])
    b=0
    for K in range(1,Kmax+1):          # each extra donor must earn at least `margin` in log evidence
        if sc[K]-sc[b]>margin*(K-b): b=K
    z=zs[b]; u=[k for k in range(1,b+1) if (z==k).any()]
    zz=np.zeros_like(z)
    for n,k in enumerate(u,1): zz[z==k]=n
    return len(u),zz,np.array(sc)
def baseline(nat,W,seed=0,Kmax=6):
    """Simple comparison: cluster on word length + sound frequencies; clusters that native words share count as native."""
    from sklearn.mixture import GaussianMixture
    from sklearn.decomposition import PCA
    N=len(W); A=W+nat[:N]; X=np.zeros((len(A),P+1))
    for i,w in enumerate(A):
        for s in w: X[i,s]+=1/len(w)
        X[i,P]=len(w)/10
    X=PCA(min(6,len(A)-1),random_state=0).fit_transform((X-X.mean(0))/(X.std(0)+1e-9)); best=None
    for k in range(1,Kmax+1):
        g=GaussianMixture(k,covariance_type='diag',n_init=3,random_state=seed,reg_covar=1e-2).fit(X); b=g.bic(X)
        if best is None or b<best[0]: best=(b,g.predict(X))
    z=best[1]; out=np.zeros(N,int); n=0
    for k in np.unique(z):
        a=(z[:N]==k).sum(); b=(z[N:]==k).sum()
        if a>2*b and a>0: n+=1; out[z[:N]==k]=n
    return n,out
