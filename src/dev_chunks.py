"""DEVELOPMENT look, not a test: a different kind of evidence for layers rebuilt syllable by syllable. No sound similarity at all.
If two languages took the same compound words from one source, the same pieces recur: whenever the witness has syllable Y, the ranked word
of the same meaning tends to hold the stretch of sounds S. Count how often each stretch of 1 to 4 sounds of the ranked language occurs
opposite each syllable of the witness in words of the same meaning; a pair of words fits if the ranked word can be cut, in order, into one
stretch per witness syllable so that each stretch-syllable pair recurs in OTHER word pairs more than its parts' frequencies predict.
Score of a cut = mean over syllables of log((count without this pair + .5) / (expected + .5)), floored at 0; a word's score = its best
same-meaning partner. Options: 'min' scores a cut by its weakest piece instead of the mean; a number sets the least number of witness syllables.
Candidate list cut as in the tool, with the whole count redone under each of 20 shuffles of the meanings.
python dev_chunks.py <ids> <out> x x <ranked> <witness>"""
import sys,os; _av=list(sys.argv)
import find_layer as FL
from find_layer import *
from paths import EXT
import realdata as D
import unicodedata as U, re, math
A_,B_=_av[5],_av[6]; MODE=_av[7] if len(_av)>7 else 'mean'; KMIN=int(_av[8]) if len(_av)>8 else 1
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
def run(con):
    cnt=collections.Counter(); cs=collections.Counter(); cy=collections.Counter(); N=0; pairs=[]
    for n,(i,c0,w,v) in enumerate(RA):
        c=con[n]; S=subs(w)
        for j in ob.get(c,()):
            ys=set(RB[j][2]); N+=1; pairs.append((n,j))
            for s in S: cs[s]+=1
            for y in ys: cy[y]+=1
            for s in S:
                for y in ys: cnt[(s,y)]+=1
    best=np.full(len(RA),np.nan); bj=np.full(len(RA),-1)
    for n,j in pairs:
        w=RA[n][2]; ys=RB[j][2]; k=len(ys); L=len(w)
        if k>L or k>4 or k<KMIN: continue
        S=subs(w); yset=set(ys)
        def a(s,y):
            c=cnt[(s,y)]-1; e=(cs[s]-1)*(cy[y]-1)/max(N-1,1); return max(0.,math.log((c+.5)/(e+.5)))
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
con=np.array([r[1] for r in RA]); sc,bj=run(con); elig=np.nonzero(~np.isnan(sc))[0]; sh=[]
for s in range(20):
    c2=con.copy(); c2[elig]=con[elig][np.random.default_rng(s).permutation(len(elig))]; x,_=run(c2); sh.append(x[~np.isnan(x)])
S=np.sort(np.concatenate(sh)); od=elig[np.argsort(-sc[elig],kind='stable')]; kb=0
for k in range(1,len(od)+1):
    if (len(S)-np.searchsorted(S,sc[od[k-1]],side='left'))/20<=.10*k: kb=k
L=od[:kb]; Ls=set(L); isl=np.array([RA[n][0] in lab for n in range(len(RA))])
print(A_,'with',B_,'| words',len(RA),'with a partner',len(elig),'| Chinese-labelled',int(isl.sum()),'| true pairs (source = partner)',len(true))
print('CANDIDATES',kb,'| Chinese-labelled',int(isl[L].sum()),'| true pairs listed',len(true&Ls),'of',len(true),'| shuffled words scoring as high as the last listed, per shuffle',round((len(S)-np.searchsorted(S,sc[od[kb-1]],side='left'))/20,1) if kb else 0)
for k in (50,100,200,400): print(' top',k,'Chinese-labelled',int(isl[od[:k]].sum()),'true',len(true&set(od[:k])))
print(' examples:',' '.join(f"{Wf.set_index('ID').Value.get(RA[n][0])}~{Wf.set_index('ID').Value.get(RB[bj[n]][0])}" for n in L[:15])); print('DONE')
