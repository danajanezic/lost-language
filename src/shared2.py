"""shared2: like shared.py, but the likeness of two words is learned: which sounds replace which when languages adapt the same foreign word.
The learned table is a log-odds score (how much more often two sounds face each other in true shared loans than by chance)."""
import collections,unicodedata,numpy as np
from numba import njit
S36='p b f v m t d θ ð s z ʃ ʒ ʦ ʧ ʤ n ɲ ŋ l r j w k ɡ x ɣ q h ʔ i e a o u ə ɨ y'.split(); IX={c:i for i,c in enumerate(S36)}; K0=len(S36); VS=set('i e a o u ə ɨ y'.split()); ISV=np.array([c in VS for c in S36])
ALT={}
for k,v in dict(p='ɸ',b='ɓ β',v='ʋ ⱱ',t='ʈ ʇ',d='ɗ ɖ',s='ɕ ʂ ś ɬ',z='ʑ ʐ ɮ',ʃ='š',ʒ='ž',ʦ='c ʣ',ʧ='ʨ č tʂ',ʤ='ʥ ɟ ǯ',n='ɳ ɴ',ɲ='ñ',l='ɭ ʎ ʟ ɫ ł',r='ɾ ɹ ʀ ɽ ɻ ʁ',j='ʝ',w='ɥ ʍ',ɡ='g ɠ',x='χ ç',q='ɢ',h='ħ ɦ',ʔ='ʕ ʡ',i='ɪ ı',e='ɛ ɘ',a='æ ɑ ɐ ʌ ɒ ɶ',o='ɔ ɤ',u='ʊ ɯ ʉ ɵ',ə='ɜ ɞ ɚ',ɨ='ᵻ',y='ø œ ʏ').items():
    for c in v.split(): ALT[c]=k
def code(segs):
    """IPA sounds (list) or a spelled word to the 38 broad sounds"""
    o=[]
    for s in segs:
        s=unicodedata.normalize('NFD',str(s).lower()).replace('t͡s','ʦ').replace('d͡z','ʦ').replace('t͡ʃ','ʧ').replace('d͡ʒ','ʤ').replace('ts','ʦ').replace('dz','ʦ').replace('tʃ','ʧ').replace('dʒ','ʤ').replace('tɕ','ʧ').replace('dʑ','ʤ').replace('tʂ','ʧ').replace('dʐ','ʤ')
        for c in s:
            c=c if c in IX else ALT.get(c)
            if c: o.append(IX[c]);
    return [c for i,c in enumerate(o) if i==0 or c!=o[i-1]][:16]
def prior():
    """starting table: broad likeness of sounds, before learning"""
    P=np.full((K0,K0),-2.5); G=['p b f v m w','t d θ ð','s z ʃ ʒ ʦ ʧ ʤ','n ɲ ŋ m','l r','j ʤ i','w u v','k ɡ x ɣ q h ʔ','i e ɨ y ə','a e o ə','o u ə']
    for g in G:
        for a in g.split():
            for b in g.split(): P[IX[a],IX[b]]=max(P[IX[a],IX[b]],.5)
    for a in range(K0): P[a,a]=2.8 if not ISV[a] else 1.2
    for a in range(K0):
        for b in range(K0):
            if ISV[a]!=ISV[b] and P[a,b]<0: P[a,b]=-3.5
            elif ISV[a] and ISV[b] and P[a,b]<0: P[a,b]=-.6
    gap=np.where(ISV,-.7,-1.8); return P,gap
@njit(cache=False)
def score(a,b,P,g,ends):
    n=len(a); m=len(b); D=np.zeros((n+1,m+1))
    for i in range(1,n+1): D[i,0]=D[i-1,0]+g[a[i-1]]*ends
    for j in range(1,m+1): D[0,j]=D[0,j-1]+g[b[j-1]]*ends
    for i in range(1,n+1):
        for j in range(1,m+1): D[i,j]=max(D[i-1,j-1]+P[a[i-1],b[j-1]],D[i-1,j]+g[a[i-1]]*(ends if j==m else 1.),D[i,j-1]+g[b[j-1]]*(ends if i==n else 1.))
    return D[n,m]
@njit(cache=False)
def simmat(A,la,B,lb,P,g,ends):
    M=np.zeros((len(la),len(lb)),np.float32)
    for i in range(len(la)):
        for j in range(len(lb)): M[i,j]=score(A[i,:la[i]],B[j,:lb[j]],P,g,ends)
    return M
def align(a,b,P,g,ends=.6):
    n,m=len(a),len(b); D=np.zeros((n+1,m+1))
    for i in range(1,n+1): D[i,0]=D[i-1,0]+g[a[i-1]]*ends
    for j in range(1,m+1): D[0,j]=D[0,j-1]+g[b[j-1]]*ends
    for i in range(1,n+1):
        for j in range(1,m+1): D[i,j]=max(D[i-1,j-1]+P[a[i-1],b[j-1]],D[i-1,j]+g[a[i-1]]*(ends if j==m else 1.),D[i,j-1]+g[b[j-1]]*(ends if i==n else 1.))
    i,j,o=n,m,[]
    while i or j:
        if i and j and abs(D[i,j]-D[i-1,j-1]-P[a[i-1],b[j-1]])<1e-9: o.append((a[i-1],b[j-1])); i-=1; j-=1
        elif i and abs(D[i,j]-D[i-1,j]-g[a[i-1]]*(ends if j==m or j==0 else 1.))<1e-9: o.append((a[i-1],-1)); i-=1
        else: o.append((-1,b[j-1])); j-=1
    return o[::-1]
def learn(pairs,back,rounds=4,wprior=12.):
    """pairs: true shared loans (coded words). back: sound frequencies. Re-estimate the table from the alignments, starting from prior()"""
    P0,g0=prior(); P,g=P0.copy(),g0.copy()
    for _ in range(rounds):
        C=np.zeros((K0,K0)); d=np.zeros(K0); seen=np.zeros(K0)
        for a,b in pairs:
            if score(np.array(a),np.array(b),P,g,.6)<=0: continue
            for x,y in align(a,b,P,g):
                if x>=0 and y>=0: C[x,y]+=.5; C[y,x]+=.5
                else: d[max(x,y)]+=1
                for q in (x,y):
                    if q>=0: seen[q]+=1
        E=np.outer(back,back); tot=C.sum(); e0=E*np.exp(P0); e0/=e0.sum(); q=(C+wprior*K0*e0)/(tot+wprior*K0); P=np.clip(np.log(q/E),-4,5); g=np.clip(np.log((d+3*np.exp(g0)+.5)/(seen+3+1)),-3.5,-.25)-.3
    return P,g
