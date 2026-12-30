"""DEVELOPMENT copy with the option "tone": a syllable is told apart by its tone as well as its sounds (review issue #39).
Recurring pieces: evidence for compounds borrowed whole and since rebuilt sound by sound (sections 119 to 121), with every repair fixed in.
One side must mark its syllables (a "+" between them in the segments). A word of the other side fits a syllable-marked word of the same meaning
if it can be cut, in order, into one stretch of 1 to 4 sounds per syllable so that every stretch-syllable pair recurs in other word pairs more
than chance; the weakest piece counts; words of two syllables or more only; a recurrence counts only from a different word on the cut side that
shares no longer run of sounds than the stretch; a stretch that is a whole word translated by that one syllable counts for nothing; and in the
combined list the pieces count only for words whose sound chance value is .02 or less. Lists are cut as in find_layer.py (20 shuffles).
  python find_pieces.py <ids> <out> x x <ranked> <witness> [swap]
Without "swap" the WITNESS is the syllable-marked side (as in sections 119 to 121); with "swap" the RANKED language is, and the witness's words are cut.
Languages are those of the loanword database (this script reads its segments); prints three lists' sizes with the Chinese-labelled counts."""
import sys,os; _av=list(sys.argv)
import find_layer as FL
from find_layer import *
from paths import EXT
import realdata as D
import unicodedata as U, re, math
A_,B_=_av[5],_av[6]; SWAP='swap' in _av[7:]; TONE='tone' in _av[7:]; GATE=.02
Wf=pd.read_csv(EXT+'wold/forms.csv',dtype=str); P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Bw=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
tone=re.compile(r'[⁰¹²³⁴⁵⁶⁷⁸⁹˥˦˧˨˩0-9]'); code=lambda s: tuple(cd(''.join(D.segs(s))))
def lang(l):
    w=Wf[(Wf.Language_ID==l)&Wf.Segments.notna()].copy(); w['con']=w.Parameter_ID.map(P.Concepticon_ID); w=w.dropna(subset=['con']); rows=[]
    for i,c,s in zip(w.ID,w.con,w.Segments):
        raw=[x for x in s.split('+')]; parts=[x for x in (code(tone.sub('',x)) for x in raw) if x]; tn=[''.join(tone.findall(x)) for x in raw if code(tone.sub('',x))]
        if parts and sum(len(x) for x in parts)>=2: rows.append((i,c,sum(parts,()),[(p_,t_) for p_,t_ in zip(parts,tn)] if TONE else parts))
    return rows
RA=lang(A_); RB=lang(B_); ob=collections.defaultdict(list)
for j,r in enumerate(RB): ob[r[1]].append(j)
lab=set(Bw[Bw.Source_languoid.str.contains('Chinese',na=False)].Target_Form_ID); subs=lambda w: {w[a:b] for a in range(len(w)) for b in range(a+1,min(a+4,len(w))+1)}; _lc={}
def lcs(u,v):
    k=(u,v) if u<=v else (v,u)
    if k not in _lc:
        best=0; prev=[0]*(len(v)+1)
        for x in u:
            cur=[0]*(len(v)+1)
            for t,yv in enumerate(v):
                if x==yv:
                    cur[t+1]=prev[t]+1
                    if cur[t+1]>best: best=cur[t+1]
            prev=cur
        _lc[k]=best
    return _lc[k]
def run(con):
    cs=collections.Counter(); cy=collections.Counter(); N=0; pairs=[]; occ=collections.defaultdict(set); TW=set(); word={}
    for n,ra in enumerate(RA):
        for j in ob.get(con[n],()):
            rb=RB[j]; w,ys,wid=(rb[2],ra[3],('b',j)) if SWAP else (ra[2],rb[3],('a',n)); word[wid]=w; N+=1; pairs.append((n,w,ys,wid)); S=subs(w); yset=set(ys)
            if len(ys)==1: TW.add((w,ys[0]))
            for s in S: cs[s]+=1
            for y in yset: cy[y]+=1
            for s in S:
                for y in yset: occ[(s,y)].add(wid)
    best=np.full(len(RA),np.nan)
    for n,w,ys,wid in pairs:
        k=len(ys); L=len(w)
        if k>L or k>4 or k<2: continue
        def a(s,y):
            if (s,y) in TW: return 0.
            c=sum(1 for m in occ[(s,y)] if m!=wid and lcs(w,word[m])<=len(s)); e=(cs[s]-1)*(cy[y]-1)/max(N-1,1); return max(0.,math.log((c+.5)/(e+.5)))
        dp={0:9.}
        for t,y in enumerate(ys):
            nd={}
            for pos,val in dp.items():
                for ln in range(1,5):
                    e=pos+ln
                    if e>L or (L-e)<(k-t-1) or (L-e)>4*(k-t-1): continue
                    x=min(val,a(w[pos:e],y))
                    if x>nd.get(e,-1): nd[e]=x
            dp=nd
        if L in dp and (np.isnan(best[n]) or dp[L]>best[n]): best[n]=dp[L]
    return best
if __name__=='__main__':
    con=np.array([r[1] for r in RA]); R2.TAB[M]=R2.train_table(T.MODEL[M]); P_,g_=R2.TAB[M][0],R2.TAB[M][1]
    def arr(ws):
        X=np.zeros((len(ws),16),np.int64); ln=np.array([min(len(w),16) for w in ws])
        for n,w in enumerate(ws): X[n,:ln[n]]=w[:16]
        return X,ln
    XA,la_=arr([r[2] for r in RA]); XB,lb_=arr([r[2] for r in RB]); selfs=lambda X,lx: np.array([S2.score(X[n,:lx[n]],X[n,:lx[n]],P_,g_,.6) for n in range(len(lx))])
    Z=S2.simmat(XA,la_,XB,lb_,P_,g_,.6).astype(float)/np.maximum(np.minimum(selfs(XA,la_)[:,None],selfs(XB,lb_)[None,:]),1e-6); lg=lambda q: -np.log10(np.clip(q,1e-300,1))
    ps,_=AD.chance(Z,con,ob); elig=np.nonzero(~np.isnan(ps))[0]; sc=run(con); shc=[]; shs=[]
    for s in range(20):
        c2=con.copy(); c2[elig]=con[elig][np.random.default_rng(s).permutation(len(elig))]; shc.append(run(c2)); shs.append(AD.chance(Z,c2,ob)[0])
    pool=np.sort(np.concatenate([x[~np.isnan(x)] for x in shc])); pc=lambda v: np.where(np.isnan(v),1.,(len(pool)-np.searchsorted(pool,np.nan_to_num(v,nan=-1),side='left')+1)/(len(pool)+1)); isl=np.array([r[0] in lab for r in RA]); vals=Wf.set_index('ID').Value
    def cut(real,nulls,name):
        S=np.sort(np.concatenate([x[elig] for x in nulls])); od=elig[np.argsort(-real[elig],kind='stable')]; kb=0
        for k in range(1,len(od)+1):
            if (len(S)-np.searchsorted(S,real[od[k-1]],side='left'))/20<=.10*k: kb=k
        L=od[:kb]; print(name,'| candidates',kb,'| Chinese-labelled',int(isl[L].sum()),flush=True); return L
    gt=lambda v,q: np.where(np.nan_to_num(q,nan=1.)<=GATE,v,np.nan)
    print(A_,'with',B_,'(swap)' if SWAP else '','| words',len(RA),'| Chinese-labelled',int(isl.sum()))
    L1=cut(lg(ps),[lg(x) for x in shs],'sound alone'); L2=cut(lg(pc(sc)),[lg(pc(x)) for x in shc],'recurring pieces alone'); L3=cut(lg(ps)+lg(pc(gt(sc,ps))),[lg(a)+lg(pc(gt(b,a))) for a,b in zip(shs,shc)],'both together')
    pd.DataFrame(dict(word=[vals.get(RA[n][0]) for n in L3],chinese=isl[L3],by_sound_alone=[n in set(L1) for n in L3])).to_csv(_av[2]+f'_pieces_{A_}_{B_}.csv',index=False); print('DONE')
