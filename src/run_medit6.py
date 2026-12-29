"""A fresh Latin list for the rule of run_medit5.py. FROZEN before running; the rule is taken over unchanged.
Sections 35 to 39 all used Wigman's list. Here is a list nobody in this project has looked at: the Latin words whose etymology Lewis & Short (1879)
itself calls doubtful, unknown, uncertain or obscure ("etym. dub." and the like), leaving out Wigman's words and words marked as Greek loans.
Rule (section 39): count the words of the list that link at .5 or more to a Greek non-inherited word by a pair whose fit to the Greek loan pattern is
below the fifth percentile of held-out real loans. Supported if the count is above the counts of all 40 random lists of the same size (seed 41).
GOAL LatDub is supported. If Latin words of doubtful origin hold more words shared with Greek's unknown layer than Latin nouns at large do, this passes.
A miss would mean either that the idea is wrong for this list or that the rule only worked on the list it was shaped on.
python run_medit6.py <ids cldf folder> <out prefix> <south asia data folder> <perseus pdllex folder>"""
import sys; _pp=sys.argv[4]
import run_medit as MD
from run_medit import RS,T,Q,C,R2,R1,S2,SA,M,FA,cd,ok,wide,EXT,K,G,GR,NO,tagged,_p
_sv=sys.argv; sys.argv=['x',_pp,'x']
import run_medit3 as R3
sys.argv=_sv
import numpy as np,pandas as pd,multiprocessing as mp
N=40
if __name__=='__main__':
    L=R3.loans(); ks=sorted(L); r=np.random.default_rng(36); r.shuffle(ks); cut=int(.8*len(ks)); S,gap=R3.learn([L[k] for k in ks[:cut]]); fit=lambda a,b: R3.align(a,b,S,gap)[0]/max(len(a),len(b)); t5=float(np.percentile([fit(a,b) for a,b in (L[k] for k in ks[cut:])],5)); print('fifth percentile of held-out loans',round(t5,2),flush=True)
    _a=RS._a; out=_a[1]; Q.TAB=M; R2.TAB[M]=R2.train_table(T.MODEL[M]); R2.rates(); R2.LM[M]=R2.train_links(M,T.MODEL[M]); R2.RAW.clear(); f=R1.F[~R1.F.kind.isin(T.DROP)]; R2.RATE=f.assign(l=(f.kind!='native')*1.).groupby(['con','Language_ID']).l.mean().unstack(); R2.LG.clear()
    P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str); modern=set(P[P.Semantic_field.str.contains('Modern',na=False)].Concepticon_ID.dropna()); F=T.words(); C.F=F; Mg,g=SA.glosses(); rows=[]; non,inh,sem=tagged(); r=np.random.default_rng(41)
    rows+=[('GreekNon',c,n,s) for let,s,gl in K.greek(_p,lambda w:G.sounds(w,stem=True)) if let in non for c,n in wide(Mg,g,gl)]
    La={}; loan=set(); pool=set()
    for k,t,noun,s,gl in K.latin(_p):
        m=wide(Mg,g,gl); loan|={k} if t=='greek' else set()
        if m: La.setdefault(k,[]).extend((c,n,s) for c,n in m); pool|={k} if t=='main' and noun else set()
    import re,glob; dub=set()
    for f_ in sorted(glob.glob(_p+'lat/ls/*.xml')):
        for e in re.findall(r'<entryFree.*?</entryFree>',open(f_,encoding='utf8').read(),flags=re.S):
            if 'type="main"' not in e[:300]: continue
            t=' '.join(re.sub('<.*?>','',x).lower() for x in re.findall(r'<etym[^>]*>(.*?)</etym>',e[:3000],flags=re.S)); k=re.search(r'key="([^"]*)"',e[:300]).group(1)
            if re.search(r'\bdub\.|unknown|uncertain|obscure',t) and not k[:1].isupper(): dub.add(re.sub('[^a-z]','',k.lower()))
    dubl=sorted(k for k in dub if k in La and k not in loan and k not in GR+NO); pool=sorted(pool-loan-set(GR+NO)-dub); NULL={}; print('LatDub words:',len(dubl),'|',' '.join(dubl),flush=True)
    for name,ks_ in (('LatDub',dubl),):
        rows+=[(name,c,n,s) for k in ks_ for c,n,s in La[k]]; NULL[name]=[f'{name}#{i}' for i in range(N)]
        for q in NULL[name]: rows+=[(q,c,n,s) for k in r.choice(pool,len(ks_),replace=False) for c,n,s in La[k]]
    W=pd.DataFrame(rows,columns=['l','con','mean','Form']); W=W[~W.con.isin(modern)]; W['c']=[tuple(cd(x)) for x in W.Form]; W=W[[ok(c) for c in W.c]].drop_duplicates(['l','con','c']).reset_index(drop=True)
    FA.update({l:('Latin' if l.startswith('Lat') else 'Greek') for l in set(W.l)}); rr=np.random.default_rng(2); base=W.iloc[rr.permutation(len(W))].groupby(['l','con']).head(6)[['l','con','mean','Form']]
    C.F=base; R2.LG.clear()
    for l in sorted(set(C.F.l)): C.lang(l)
    def lk(a):
        R2.LEAVE=[]; one=lambda l:np.ones(len(C.lang(l)['L']),bool); o=[]
        for p,po in Q.post([R2.Pair(M,a,'GreekNon',one(a),one('GreekNon'),7,0)])[0]:
            for (i,j),v in zip(p.links,po):
                X,Y=C.lang(p.a),C.lang(p.b); x,y=X['Form'][p.ia[i]],Y['Form'][p.ib[j]]; la,gr=(x,y) if p.a==a else (y,x)
                if v>=.5: o.append((la,gr,X['mean'][p.ia[i]],float(v),fit(la,gr)))
        return a,o
    every=[x for n in NULL for x in [n]+NULL[n]]
    with mp.get_context('fork').Pool(2) as q: D=dict(q.map(lk,every,chunksize=2))
    cnt=lambda a: len({la for la,gr,m,v,f_ in D[a] if f_<t5}); allc=lambda a: len({la for la,gr,m,v,f_ in D[a]}); rows=[]
    for name,exp in (('LatDub',True),):
        c=cnt(name); nl=np.array([cnt(q) for q in NULL[name]]); na=np.array([allc(q) for q in NULL[name]])
        rows.append(dict(list=name,words_linked=allc(name),of_them_not_plain_loans=c,random_linked_median=float(np.median(na)),random_linked_max=int(na.max()),random_not_plain_median=float(np.median(nl)),random_not_plain_max=int(nl.max()),random_at_or_above=int((nl>=c).sum()),supported=bool(c>nl.max()),expected=exp,met=bool(c>nl.max())==exp))
        print(name,'|','; '.join(f'{la}~{gr}={m} {v:.2f} fit {f_:.2f}' for la,gr,m,v,f_ in sorted(D[name],key=lambda x:-x[3])))
    R=pd.DataFrame(rows); R.to_csv(out+'_tests.csv',index=False); print(R.T.to_string())
