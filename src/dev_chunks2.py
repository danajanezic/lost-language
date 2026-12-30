"""DEVELOPMENT look, not a test (second version: recurring pieces COMBINED with the sound evidence, summing the two logs): a different kind of evidence for layers rebuilt syllable by syllable. No sound similarity at all.
If two languages took the same compound words from one source, the same pieces recur: whenever the witness has syllable Y, the ranked word
of the same meaning tends to hold the stretch of sounds S. Count how often each stretch of 1 to 4 sounds of the ranked language occurs
opposite each syllable of the witness in words of the same meaning; a pair of words fits if the ranked word can be cut, in order, into one
stretch per witness syllable so that each stretch-syllable pair recurs in OTHER word pairs more than its parts' frequencies predict.
Score of a cut = mean over syllables of log((count without this pair + .5) / (expected + .5)), floored at 0; a word's score = its best
same-meaning partner. Option 'gateX' (sixth version): in the both-together list the pieces count only for words whose sound chance value is X or less, so that
pieces need at least a faint resemblance behind them (pronoun sets and verb endings that merely line up have none).
Option 'stem' (fifth version): a recurrence counts only if it comes from a DIFFERENT word of the ranked language, one that shares with
the word in hand no longer run of sounds than the stretch itself (so 'son-in-law' and 'daughter-in-law' built on one stem do not support each other).
Option 'field' (fourth version): the shuffles move meanings only within their semantic field (kinship, food, the body, ...), so that
pieces which recur because a field's words are built alike (in-law terms, meals) recur in the shuffles too and stop counting as evidence.
Option 'excl' (third version): a stretch-syllable pair counts for nothing if the stretch is a whole word of the ranked language whose
meaning the witness expresses by that one syllable alone, that is, if the two are simply each other's translations.
Options: 'min' scores a cut by its weakest piece instead of the mean; a number sets the least number of witness syllables.
Candidate list cut as in the tool, with the whole count redone under each of 20 shuffles of the meanings.
python dev_chunks.py <ids> <out> x x <ranked> <witness>"""
import sys,os; _av=list(sys.argv)
import find_layer as FL
from find_layer import *
from paths import EXT
import realdata as D
import unicodedata as U, re, math
A_,B_=_av[5],_av[6]; MODE=_av[7] if len(_av)>7 else 'mean'; KMIN=int(_av[8]) if len(_av)>8 else 1; EXCL='excl' in _av[9:]; FIELD='field' in _av[9:]; STEM='stem' in _av[9:]; GATE=float([x[4:] for x in _av[9:] if x.startswith('gate')][0]) if any(x.startswith('gate') for x in _av[9:]) else 1.
Wf=pd.read_csv(EXT+'wold/forms.csv',dtype=str); P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Bw=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
pin=lambda w: re.sub(r'[^a-z]','',''.join(c for c in U.normalize('NFD',str(w).lower()) if not U.combining(c)))
tone=re.compile(r'[⁰¹²³⁴⁵⁶⁷⁸⁹˥˦˧˨˩0-9]')
def code(s): return tuple(cd(''.join(D.segs(s))))
def lang(l,syll):
    w=Wf[(Wf.Language_ID==l)&Wf.Segments.notna()].copy(); w['con']=w.Parameter_ID.map(P.Concepticon_ID); w=w.dropna(subset=['con']); rows=[]
    for i,c,s,v in zip(w.ID,w.con,w.Segments,w.Value):
        parts=[code(tone.sub('',x)) for x in s.split('+')] if syll else [code(tone.sub('',s.replace('+',' ')))]
        parts=[x for x in parts if x]
        if parts and sum(len(x) for x in parts)>=2: rows.append((i,c,parts if syll else parts[0],pin(v)))
    return rows
RA=lang(A_,False); RB=lang(B_,True); ob=collections.defaultdict(list)
for j,(i,c,sy,v) in enumerate(RB): ob[c].append(j)
src=Bw[Bw.Source_languoid.str.contains('Chinese',na=False)&Bw.Source_word.notna()].groupby('Target_Form_ID').Source_word.apply(lambda s:{pin(x) for x in s}).to_dict(); lab=set(Bw[Bw.Source_languoid.str.contains('Chinese',na=False)].Target_Form_ID)
true={n for n,(i,c,w,v) in enumerate(RA) if any(RB[j][3] and RB[j][3] in src.get(i,set()) for j in ob.get(c,()))}
subs=lambda w: {w[a:b] for a in range(len(w)) for b in range(a+1,min(a+4,len(w))+1)}
_lc={}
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
    cnt=collections.Counter(); cs=collections.Counter(); cy=collections.Counter(); N=0; pairs=[]; occ=collections.defaultdict(list)
    TW=set()
    if EXCL:
        for n,(i,c0,w,v) in enumerate(RA):
            for j in ob.get(con[n],()):
                if len(RB[j][2])==1: TW.add((w,RB[j][2][0]))
    for n,(i,c0,w,v) in enumerate(RA):
        c=con[n]; S=subs(w)
        for j in ob.get(c,()):
            ys=set(RB[j][2]); N+=1; pairs.append((n,j))
            for s in S: cs[s]+=1
            for y in ys: cy[y]+=1
            for s in S:
                for y in ys: cnt[(s,y)]+=1; occ[(s,y)].append(n)
    best=np.full(len(RA),np.nan); bj=np.full(len(RA),-1)
    for n,j in pairs:
        w=RA[n][2]; ys=RB[j][2]; k=len(ys); L=len(w)
        if k>L or k>4 or k<KMIN: continue
        S=subs(w); yset=set(ys)
        def a(s,y):
            if (s,y) in TW: return 0.
            c=(sum(1 for m in set(occ[(s,y)]) if m!=n and lcs(w,RA[m][2])<=len(s)) if STEM else cnt[(s,y)]-1); e=(cs[s]-1)*(cy[y]-1)/max(N-1,1); return max(0.,math.log((c+.5)/(e+.5)))
        # best cut of w into k ordered stretches of 1 to 4 sounds
        dp={0:0. if MODE=='mean' else 9.}
        for t,y in enumerate(ys):
            nd={}
            for pos,val in dp.items():
                for ln in range(1,5):
                    e=pos+ln
                    if e>L or (L-e)<(k-t-1) or (L-e)>4*(k-t-1): continue
                    x=(val+a(w[pos:e],y)) if MODE=='mean' else min(val,a(w[pos:e],y))
                    if x>nd.get(e,-1): nd[e]=x
            dp=nd
        if L in dp:
            sc=dp[L]/k if MODE=='mean' else dp[L]
            if np.isnan(best[n]) or sc>best[n]: best[n]=sc; bj[n]=j
    return best,bj
con=np.array([r[1] for r in RA]); R2.TAB[M]=R2.train_table(T.MODEL[M]); P_,g_=R2.TAB[M][0],R2.TAB[M][1]
def arr(ws):
    X=np.zeros((len(ws),16),np.int64); ln=np.array([min(len(w),16) for w in ws])
    for n,w in enumerate(ws): X[n,:ln[n]]=w[:16]
    return X,ln
XA,la_=arr([r[2] for r in RA]); XB,lb_=arr([sum(r[2],()) for r in RB]); selfs=lambda X,lx: np.array([S2.score(X[n,:lx[n]],X[n,:lx[n]],P_,g_,.6) for n in range(len(lx))])
Z=S2.simmat(XA,la_,XB,lb_,P_,g_,.6).astype(float)/np.maximum(np.minimum(selfs(XA,la_)[:,None],selfs(XB,lb_)[None,:]),1e-6); lg=lambda q: -np.log10(np.clip(q,1e-300,1))
ps,_=AD.chance(Z,con,ob); elig=np.nonzero(~np.isnan(ps))[0]; f2=P.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Semantic_field; fld=np.array([str(f2.get(c,'?')) for c in con]); sc,bj=run(con); shc=[]; shs=[]
for s in range(20):
    c2=con.copy(); rg=np.random.default_rng(s)
    if FIELD:
        for fl in set(fld[elig]):
            ix=elig[fld[elig]==fl]; c2[ix]=con[ix][rg.permutation(len(ix))]
    else: c2[elig]=con[elig][rg.permutation(len(elig))]
    x,_=run(c2); shc.append(x); shs.append(AD.chance(Z,c2,ob)[0])
pool=np.sort(np.concatenate([x[~np.isnan(x)] for x in shc])); pc=lambda v: np.where(np.isnan(v),1.,(len(pool)-np.searchsorted(pool,np.nan_to_num(v,nan=-1),side='left')+1)/(len(pool)+1))
isl=np.array([RA[n][0] in lab for n in range(len(RA))]); vals=Wf.set_index('ID').Value
def cut(real,nulls,name):
    S=np.sort(np.concatenate([x[elig] for x in nulls])); od=elig[np.argsort(-real[elig],kind='stable')]; kb=0
    for k in range(1,len(od)+1):
        if (len(S)-np.searchsorted(S,real[od[k-1]],side='left'))/20<=.10*k: kb=k
    L=od[:kb]; print(name,'| candidates',kb,'| Chinese-labelled',int(isl[L].sum()),'| true pairs listed',len(true&set(L)),'of',len(true),flush=True); return L
print(A_,'with',B_,'| words',len(RA),'| Chinese-labelled',int(isl.sum()),'| true pairs',len(true))
L1=cut(lg(ps),[lg(x) for x in shs],'sound alone'); L2=cut(lg(pc(sc)),[lg(pc(x)) for x in shc],'recurring pieces alone'); gt=(lambda v,q: np.where(np.nan_to_num(q,nan=1.)<=GATE,v,np.nan)) if GATE<1 else (lambda v,q: v)
L3=cut(lg(ps)+lg(pc(gt(sc,ps))),[lg(a)+lg(pc(gt(b,a))) for a,b in zip(shs,shc)],'both together')
print(' in both-together but not in sound alone:',' '.join(f"{vals.get(RA[n][0])}~{vals.get(RB[bj[n]][0]) if bj[n]>=0 else '?'}" for n in L3 if n not in set(L1))[:900]); print(' pieces-alone list:',' '.join(f"{vals.get(RA[n][0])}~{vals.get(RB[bj[n]][0]) if bj[n]>=0 else '?'}" for n in L2[:40])[:1500])  # SHOWALL
print('DONE')
