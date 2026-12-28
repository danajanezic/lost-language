"""Did several unrelated languages borrow from the same unknown source?
Input: words with meanings from several languages. No native lists, no dictionaries, no donor names.
Idea: words for the SAME meaning in unrelated languages should not sound alike more often than words for different meanings.
Where they do, the languages probably took the word from one source. Everything is judged against the same words with meanings shuffled."""
import collections,itertools,numpy as np
from numba import njit
from known import norm
SY='PTSKHMNLRWJIUA'; ID={c:i+1 for i,c in enumerate(SY)}; NS=len(SY)+1; VO=[ID[c] for c in 'IUA']
WT=np.array([0.]+[.4 if c in 'IUA' else 1. for c in SY])
def base_sub():
    S=np.full((NS,NS),-.6); near={('K','H'),('W','P'),('J','I'),('W','U'),('S','T'),('L','R'),('M','N'),('K','S'),('N','L')}
    for a in SY:
        for b in SY:
            i,j=ID[a],ID[b]
            if a==b: S[i,j]=WT[i]
            elif a in 'IUA' and b in 'IUA': S[i,j]=.1
            elif (a,b) in near or (b,a) in near: S[i,j]=.2
    return S
@njit(cache=False)
def _sim(a,b,S,WT):
    n=len(a); m=len(b); D=np.zeros((n+1,m+1)); ta=0.; tb=0.
    for i in range(n): ta+=WT[a[i]]
    for j in range(m): tb+=WT[b[j]]
    for i in range(1,n+1): D[i,0]=D[i-1,0]-.35*WT[a[i-1]]
    for j in range(1,m+1): D[0,j]=D[0,j-1]-.35*WT[b[j-1]]
    for i in range(1,n+1):
        for j in range(1,m+1):
            x=D[i-1,j-1]+S[a[i-1],b[j-1]]; y=D[i-1,j]-(.2 if j==m else .5)*WT[a[i-1]]; z=D[i,j-1]-(.2 if i==n else .5)*WT[b[j-1]]; D[i,j]=max(x,y,z)
    return max(0.,D[n,m])/((ta+tb)/2)
@njit(cache=False)
def simmat(A,la,B,lb,S,WT):
    M=np.zeros((len(la),len(lb)),np.float32)
    for i in range(len(la)):
        for j in range(len(lb)): M[i,j]=_sim(A[i,:la[i]],B[j,:lb[j]],S,WT)
    return M
def pack(words):
    w=[[ID[c] for c in norm(''.join(x))][:14] for x in words]; L=np.array([len(x) for x in w]); P=np.zeros((len(w),14),np.int64)
    for i,x in enumerate(w): P[i,:len(x)]=x
    return P,L
def prepare(lang,words,cons):
    """one language: keep words with a meaning and at least two consonant-or-vowel classes, one row per word and meaning"""
    P,L=pack(words); ok=[i for i in range(len(words)) if isinstance(cons[i],str) and L[i]>=2 and sum(P[i,j] not in VO for j in range(L[i]))>=1]; return dict(lang=lang,P=P[ok],L=L[ok],con=np.array([cons[i] for i in ok]),row=np.array(ok))
def surprise(M):
    """for each pair of words: how high is this likeness among all likenesses of the first word, and of the second? log10 of the mean rank (the worse of the two)"""
    n,m=M.shape; r=(-M).argsort(1).argsort(1)+1.;
    # ties share their average rank
    def rk(X):
        o=np.sort(X,1); out=np.empty_like(X,dtype=float)
        for i in range(X.shape[0]): hi=X.shape[1]-np.searchsorted(o[i],X[i],'left'); lo=X.shape[1]-np.searchsorted(o[i],X[i],'right'); out[i]=(hi+lo+1)/2
        return out/X.shape[1]
    a=rk(M); b=rk(M.T).T; return -np.log10(np.sqrt(a*b))
class Pair:
    def __init__(s,X,Y,S=None,seed=0,nperm=200):
        s.X,s.Y=X,Y; s.S=base_sub() if S is None else S; s.M=simmat(X['P'],X['L'],Y['P'],Y['L'],s.S,WT); s.Z=surprise(s.M); cy=collections.defaultdict(list)
        for j,c in enumerate(Y['con']): cy[c].append(j)
        s.links=[(i,j) for i,c in enumerate(X['con']) for j in cy.get(c,())]; s.shared=sorted(set(X['con'])&set(Y['con'])); s.z=np.array([s.Z[i,j] for i,j in s.links]) if s.links else np.zeros(0)
        r=np.random.default_rng(seed); cx=collections.defaultdict(list)
        for i,c in enumerate(X['con']): cx[c].append(i)
        ks=s.shared; s.null=[]
        for _ in range(nperm):          # shuffle which meaning goes with which, keeping every language's own words together
            p=r.permutation(len(ks)); s.null.append(np.array([s.Z[i,j] for a,b in enumerate(p) if a!=b for i in cx[ks[a]] for j in cy[ks[b]]]))
        s.pool=np.concatenate(s.null) if s.null else np.zeros(0)
    def excess(s,t): o=(s.z>=t).sum(); n=np.array([(q>=t).sum()*len(s.z)/max(len(q),1) for q in s.null]); return o,n
    def llr(s,grid=(0,.5,1,1.5,2,2.5,3,3.5)):
        """log odds that a same-meaning pair is a true link, by how much more often its level occurs than with shuffled meanings"""
        e=np.array(list(grid)+[99]); o=np.histogram(s.z,e)[0]+0.; n=np.histogram(s.pool,e)[0]*len(s.z)/max(len(s.pool),1); r=(o+1)/(n+1); r=np.maximum.accumulate(r); return np.log(r)[np.clip(np.digitize(s.z,e)-1,0,len(grid)-1)]
def evidence(pairs,t=1.5):
    """total excess of alike same-meaning pairs over all language pairs, with a p-value from shuffled meanings"""
    o=sum((p.z>=t).sum() for p in pairs); k=len(pairs[0].null); n=np.array([sum((p.null[q]>=t).sum()*len(p.z)/max(len(p.null[q]),1) for p in pairs) for q in range(k)]); return o,n.mean(),(1+(n>=o).sum())/(1+k),(o-n.mean())/max(n.std(),.5)
