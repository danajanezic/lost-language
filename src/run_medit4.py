"""A level that fits short lists. Written after sections 35 to 37; lists, model and pair score unchanged. FROZEN before running.
The level of 8.1 was set on lists of a thousand words. For a list of fifty it is too strict to pass and says nothing about chance. New rule for a short
list X against a partner: draw 40 random lists with as many dictionary words as X from the same dictionary, score each exactly like X (median of the same
five draws of 80 percent of the meanings), and call X supported only if its evidence is above all 40. A list of chance words passes 1 time in 41.
Random Latin lists: nouns that Lewis & Short does not mark as Greek and that are not on Wigman's list. Random Greek lists: any Liddell-Scott words not
tagged as Semitic loans.
GOALS (known answers)
  1 LatSubGrOwn with GreekNon is supported   (Wigman: taken from an unknown source, with a Greek counterpart; not marked as Greek loans by Lewis & Short)
  2 LatSubNo with GreekNon is not            (Wigman: no Greek counterpart)
  3 LatSub with GreekInh is not              (inherited Greek words are not what these Latin words go with)
  4 GreekSem with Ancient Aramaic is supported, and 5 GreekSem with Akkadian is supported (Greek's Semitic loans; the check that failed in section 35)
python run_medit4.py <ids cldf folder> <out prefix> <south asia data folder> <perseus pdllex folder>"""
import sys
import run_medit as MD
from run_medit import RS,T,Q,C,R2,R1,S2,SA,M,FA,cd,ok,wide,EXT,K,G,GR,NO,tagged,_p
import numpy as np,pandas as pd,multiprocessing as mp
N=40; TESTS=[('LatSubGrOwn','GreekNon',True),('LatSubNo','GreekNon',False),('LatSub','GreekInh',False),('GreekSem','Ancient Aramaic',True),('GreekSem','Akkadian',True)]
if __name__=='__main__':
    _a=RS._a; out=_a[1]; Q.TAB=M; R2.TAB[M]=R2.train_table(T.MODEL[M]); R2.rates(); R2.LM[M]=R2.train_links(M,T.MODEL[M]); R2.RAW.clear(); f=R1.F[~R1.F.kind.isin(T.DROP)]; R2.RATE=f.assign(l=(f.kind!='native')*1.).groupby(['con','Language_ID']).l.mean().unstack(); R2.LG.clear()
    P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str); modern=set(P[P.Semantic_field.str.contains('Modern',na=False)].Concepticon_ID.dropna()); F=T.words(); C.F=F; SA.concepts=wide
    W,_=SA.load(_a[2],modern); W=W[W.l=='Akkadian']; Mg,g=SA.glosses(); rows=[]; non,inh,sem=tagged(); r=np.random.default_rng(38)
    Gk={}
    for let,s,gl in K.greek(_p,lambda w:G.sounds(w,stem=True)):
        m=wide(Mg,g,gl)
        if m: Gk.setdefault(let,[]).extend((c,n,s) for c,n in m)
    for name,st in (('GreekNon',non),('GreekInh',inh),('GreekSem',sem)): rows+=[(name,c,n,s) for k in sorted(st&set(Gk)) for c,n,s in Gk[k]]
    La={}; loan=set(); pool=set()
    for k,t,noun,s,gl in K.latin(_p):
        m=wide(Mg,g,gl); loan|={k} if t=='greek' else set()
        if m: La.setdefault(k,[]).extend((c,n,s) for c,n in m); pool|={k} if t=='main' and noun else set()
    own=sorted(k for k in GR if k in La and k not in loan); no=sorted(k for k in NO if k in La); sub=sorted(k for k in GR+NO if k in La); pool=sorted(pool-loan-set(GR+NO)); gsem=sorted(sem&set(Gk)); gpool=sorted(set(Gk)-sem)
    for name,ks in (('LatSubGrOwn',own),('LatSubNo',no),('LatSub',sub)): rows+=[(name,c,n,s) for k in ks for c,n,s in La[k]]
    NULL={}
    for name,ks,src,pl in (('LatSubGrOwn',own,La,pool),('LatSubNo',no,La,pool),('LatSub',sub,La,pool),('GreekSem',gsem,Gk,gpool)):
        NULL[name]=[f'{name}#{i}' for i in range(N)]
        for q in NULL[name]: rows+=[(q,c,n,s) for k in r.choice(pl,len(ks),replace=False) for c,n,s in src[k]]
    print('dictionary words per list:',{'LatSubGrOwn':len(own),'LatSubNo':len(no),'LatSub':len(sub),'GreekSem':len(gsem)},flush=True)
    H=F[F.l=='Ancient Aramaic'][['l','con','mean','Form']]; W=pd.concat([W,H,pd.DataFrame(rows,columns=['l','con','mean','Form'])],ignore_index=True); W=W[~W.con.isin(modern)]; W['c']=[tuple(cd(x)) for x in W.Form]; W=W[[ok(c) for c in W.c]].drop_duplicates(['l','con','c']).reset_index(drop=True)
    LISTS=sorted(set(W.l)); FA.update({l:('Latin' if l.startswith('Lat') else 'Greek' if l.startswith('Greek') else l) for l in LISTS})
    rr=np.random.default_rng(2); base=W.iloc[rr.permutation(len(W))].groupby(['l','con']).head(6)[['l','con','mean','Form']]
    nf=base.assign(f=base.l.map(FA)).groupby('con').f.nunique(); base=base[base.con.isin(nf[nf>=2].index)]; print(base[~base.l.str.contains('#')].groupby('l').agg(words=('Form','nunique'),meanings=('con','nunique')).to_string(),flush=True)
    PR=[(x,b) for a,b,_ in TESTS for x in [a]+NULL[a]]; r=np.random.default_rng(39); cons=sorted(set(base.con)); add=[]; need=[]
    for d in range(5):
        keep=set(r.choice(cons,int(.8*len(cons)),replace=False)); x=base[base.con.isin(keep)]; add.append(x.assign(l=x.l+f'@{d}')); need+=[(M,)+tuple(sorted((a+f'@{d}',b+f'@{d}'))) for a,b in PR]
        for l in LISTS: FA[l+f'@{d}']=FA[l]
    C.F=pd.concat(add,ignore_index=True); R2.LG.clear()
    for l in sorted(set(C.F.l)): C.lang(l)
    print(len(need),'pair scores',flush=True)
    with mp.get_context('fork').Pool(2) as q: Z=dict(zip(need,q.imap(T.pair,need,chunksize=4)))
    ev=lambda a,b: float(np.median([Z[(M,)+tuple(sorted((a+f'@{d}',b+f'@{d}')))] for d in range(5)])); rows=[]; al=[]
    for a,b,exp in TESTS:
        e=ev(a,b); nl=np.array([ev(q,b) for q in NULL[a]]); al+=[dict(list=a,partner=b,random_list=i,evidence=round(v,3)) for i,v in enumerate(nl)]
        rows.append(dict(list=a,partner=b,evidence=round(e,2),random_median=round(float(np.median(nl)),2),random_max=round(float(nl.max()),2),random_at_or_above=int((nl>=e).sum()),supported=bool(e>nl.max()),expected=exp,met=bool(e>nl.max())==exp))
    R=pd.DataFrame(rows); R.to_csv(out+'_tests.csv',index=False); pd.DataFrame(al).to_csv(out+'_random.csv',index=False); print(R.to_string())
