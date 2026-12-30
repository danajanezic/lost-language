"""Do two word lists share a source? The one thing this project has shown the method can do, as a tool.
Give it a short list A of words that a specialist suspects come from an unknown source, a list B from another language (for instance that language's
words of unknown origin), and a pool of ordinary words of A's language. It reports
  evidence   how much better words of the same meaning in A and B fit each other than with the meanings shuffled (median of five draws of 80 percent)
  chance     the same for 40 random lists of A's size drawn from the pool; A is SUPPORTED only if its evidence is above all 40
  links      the word pairs the model connects with probability .5 or more
What a "supported" means, from REPORT.md sections 35 to 54: the two lists fit each other beyond chance. It does not show that the words come from a
lost language, nor which way they travelled, and the method cannot find such words in a whole vocabulary by itself. With about twenty shared words
in a list of a hundred it is reliable; with five to ten it misses about half the time (section 50).
Input: three CSV files with the columns form and gloss. form is the word in broad phonetic spelling or a scholarly transliteration; gloss is a short
English meaning ("fig tree; fig"). Letters are read as in Indological and Assyriological transliteration: c as in "church", j as in "judge",
y as in "yes", an h after a stop is ignored; IPA symbols are read as IPA. Each word is filed under the first meaning the matcher finds for its gloss.
python check_lists.py <ids cldf folder> <out prefix> <A.csv> <B.csv> <pool of A's language.csv> [seed]"""
import sys; _A,_B,_POOL=sys.argv[3:6]; _seed=int(sys.argv[6]) if len(sys.argv)>6 else 1; sys.argv=sys.argv[:3]+['x']
import run_turner as RT
from run_turner import RS,T,Q,C,R2,R1,S2,SA,M,FA,cd,ok,wide,EXT
import numpy as np,pandas as pd,multiprocessing as mp
N=40
def read(path,Mg,g):
    d=pd.read_csv(path,dtype=str).dropna(subset=['form','gloss']); o={}
    for f,gl in zip(d.form,d.gloss):
        m=wide(Mg,g,gl)[:1]; s=SA.indological(f)
        if m and ok(tuple(cd(s))): o.setdefault(s,m[0])
    return o,len(d)
if __name__=='__main__':
    out=RS._a[1]; Q.TAB=M; R2.TAB[M]=R2.train_table(T.MODEL[M]); R2.rates(); R2.LM[M]=R2.train_links(M,T.MODEL[M]); R2.RAW.clear(); f=R1.F[~R1.F.kind.isin(T.DROP)]; R2.RATE=f.assign(l=(f.kind!='native')*1.).groupby(['con','Language_ID']).l.mean().unstack(); R2.LG.clear(); C.F=T.words(); Mg,g=SA.glosses()
    A,na=read(_A,Mg,g); B,nb=read(_B,Mg,g); P,np_=read(_POOL,Mg,g); P={k:v for k,v in P.items() if k not in A}; print(f'A: {len(A)} of {na} words have a usable meaning | B: {len(B)} of {nb} | pool: {len(P)} of {np_}',flush=True)
    if len(A)<10 or len(P)<3*len(A): sys.exit('too few words: A needs at least 10 with a usable meaning and the pool at least three times as many')
    r=np.random.default_rng(_seed); pool=sorted(P); rows=[('A',)+m+(s,) for s,m in A.items()]+[('B',)+m+(s,) for s,m in B.items()]; NULL=[f'R{i}' for i in range(N)]
    for q in NULL: rows+=[(q,)+P[s]+(s,) for s in r.choice(pool,len(A),replace=False)]
    W=pd.DataFrame(rows,columns=['l','con','mean','Form']); base=W.iloc[np.random.default_rng(2).permutation(len(W))].groupby(['l','con']).head(6); cons=sorted(set(base.con)); add=[base]; need=[]
    for l in set(W.l): FA[l]='B' if l=='B' else 'A'
    for d in range(5):
        keep=set(r.choice(cons,int(.8*len(cons)),replace=False)); x=base[base.con.isin(keep)]; add.append(x.assign(l=x.l+f'@{d}')); need+=[(M,)+tuple(sorted((a+f'@{d}',f'B@{d}'))) for a in ['A']+NULL]
        for l in set(W.l): FA[l+f'@{d}']=FA[l]
    C.F=pd.concat(add,ignore_index=True)[['l','con','mean','Form']]; R2.LG.clear()
    for l in sorted(set(C.F.l)): C.lang(l)
    with mp.get_context('fork').Pool(2) as q: Z=dict(zip(need,q.imap(T.pair,need,chunksize=4)))
    ev=lambda a: float(np.median([Z[(M,)+tuple(sorted((a+f'@{d}',f'B@{d}')))] for d in range(5)])); e=ev('A'); nl=np.array([ev(q) for q in NULL])
    R2.LEAVE=[]; one=lambda l:np.ones(len(C.lang(l)['L']),bool); L=[]
    for p,po in Q.post([R2.Pair(M,'A','B',one('A'),one('B'),7,0)])[0]:
        for (i,j),v in zip(p.links,po):
            if v>=.5: X,Y=C.lang(p.a),C.lang(p.b); x,y=X['Form'][p.ia[i]],Y['Form'][p.ib[j]]; L.append(((x,y) if p.a=='A' else (y,x))+(X['mean'][p.ia[i]],round(float(v),2)))
    L=pd.DataFrame(sorted(set(L),key=lambda x:-x[3]),columns=['word_a','word_b','meaning','probability']); L.to_csv(out+'_links.csv',index=False)
    res=dict(words_a=len(A),words_b=len(B),evidence=round(e,2),random_median=round(float(np.median(nl)),2),random_highest=round(float(nl.max()),2),random_at_or_above=int((nl>=e).sum()),supported=bool(e>nl.max()),links=len(L)); pd.DataFrame([res]).to_csv(out+'_result.csv',index=False); print(res); print(L.head(40).to_string(index=False))
