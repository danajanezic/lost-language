"""Premodern contact, a second dated case: Arabic loans of about 700 to 1800 CE. FROZEN before running. Rule and stand-ins of run_standins.py, nothing tuned.
Languages: those of the World Loanword Database with at least 30 loans that specialists label Arabic and date before the modern period:
  Hausa, Kanuri, Swahili, Tarifiyt Berber, Archi. Words dated to the modern period are dropped, native words and loans alike:
  Hausa 'Modern'; Kanuri 'Modern'; Swahili '1800-1940' and '1940-2000'; Berber 'after 1900'; Archi '100 years' and '50 years'.
  Undated words are kept, except in Hausa, Kanuri, Swahili and Berber, where nearly everything is dated.
  Modern-world meanings are left out. The learning uses English, French and Chinese loans; Arabic is left out of the learning and of the meaning scores.
Known complications: Hausa and Berber are related to Arabic and to each other (they are never paired). These languages were used in earlier tests of versions 1 and 2,
so the languages are not new; the rule, the dating and the use of whole word lists are. Swahili and Hausa, and Kanuri and Hausa, also share words directly.
GOALS
 1 the 7 sets of three from three families: found in 80 percent or more
 2 40 sets of two of these languages plus an outsider: 10 percent or fewer
 3 of the dated or labelled words in the reported links, 75 percent or more labelled as loans from a form of Arabic
 4 WHOLE GROUP: all five tested together, each against the four (or three) others. Every language supported at p <= .05
 5 whole-group controls: 20 groups of five languages from five parts of the world. At most 10 percent of the 100 languages supported at p <= .05
Not a goal (already seen): the nine languages of the Chinese case as one group, from the scores of run_dated.py.
python run_premodern.py <ids cldf folder> <out prefix> <sets of run_confirm4> <sets of run_ancient> <pairs of run_dated>
RERUN after a loader fix, rules and goals unchanged: the survey writes some sounds as pairs ("ú/u"), and the first runs cut words there
(nearly all Hausa and Kanuri words, 29 percent of White Hmong and 7 percent of Indonesian)."""
import sys; _a=sys.argv[1:]; sys.argv=sys.argv[:5]
import run_standins as T, run_ancient as A, run_confirm4 as Q, run_confirm as C, run_shared2 as R2, run_shared as R1, realdata as D
import itertools,numpy as np,pandas as pd,multiprocessing as mp
from paths import EXT
FA=T.FA; M='free'; DROPAGE={'Hausa':{'Modern'},'Kanuri':{'Modern'},'Swahili':{'1800-1940','1940-2000'},'TarifiytBerber':{'after 1900'},'Archi':{'100 years','50 years'}}; G=list(DROPAGE); TAG={}
FA.update({'Hausa':'Afroasiatic','TarifiytBerber':'Afroasiatic','Kanuri':'Saharan','Swahili':'Niger-Congo','Archi':'Nakh-Daghestanian'}); AREAS=('Caucasus',)
def words():
    F=T.words(); F=F[~F.l.isin(G)]; P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str); modern=set(P[P.Semantic_field.str.contains('Modern',na=False)].Concepticon_ID.dropna()); P=P.set_index('ID'); W=pd.read_csv(EXT+'wold/forms.csv',dtype=str); B=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str); B=B[B.Source_relation=='immediate'].drop_duplicates('Target_Form_ID').set_index('Target_Form_ID').Source_languoid; o=[F]
    for l,k in DROPAGE.items():
        w=W[(W.Language_ID==l)&W.Segments.notna()]; w=w[~w.Age.isin(k)]; w=w if l=='Archi' else w[w.Age.notna()]
        d=pd.DataFrame(dict(l=l,con=w.Parameter_ID.map(P.Concepticon_ID),mean=w.Parameter_ID.map(P.Name).str.replace('^the ','',regex=True),Form=[''.join(D.segs(s)) for s in w.Segments],don=w.ID.map(B),b=w.Borrowed.str[0])).dropna(subset=['con','mean','Form'])
        for r in d.itertuples(): TAG[l,C.clean(r.Form),r.con]=(r.don if isinstance(r.don,str) else 'loan, source not given') if r.b in '12' else 'not a loan'
        o.append(d[['l','con','mean','Form']])
    F=pd.concat(o,ignore_index=True); return F[~F.con.isin(modern)]
def links(ls):
    R2.LEAVE=list(ls); one=lambda l:np.ones(len(C.lang(l)['L']),bool); o=[]
    for p,po in Q.post([R2.Pair(M,x,y,one(x),one(y),7,0) for x,y in itertools.combinations(ls,2)])[0]:
        for (i,j),v in zip(p.links,po):
            if v>=.7: X,Y=C.lang(p.a),C.lang(p.b); i,j=p.ia[i],p.ib[j]; o.append(('+'.join(ls),p.a,X['Form'][i],TAG.get((p.a,X['Form'][i],X['con'][i]),''),p.b,Y['Form'][j],TAG.get((p.b,Y['Form'][j],Y['con'][j]),''),X['mean'][i],float(v)))
    R2.RAW.clear(); return o
def pvals(ls,st,z):
    o={}
    for x in ls: r=[y for y in ls if y!=x and FA[y]!=FA[x]]; me=sum(z(x,y) for y in r); o[x]=(1+sum(sum(z(s,y) for y in r)>=me for s in st))/(1+len(st))
    return o
if __name__=='__main__':
    out,old=_a[1],_a[4]; Q.TAB=M; R2.TAB[M]=R2.train_table(T.MODEL[M]); R2.rates(); R2.LM[M]=R2.train_links(M,T.MODEL[M]); R2.RAW.clear(); f=R1.F[~R1.F.kind.isin(T.DROP)]; R2.RATE=f.assign(l=(f.kind!='native')*1.).groupby(['con','Language_ID']).l.mean().unstack(); R2.LG.clear(); C.F=words()
    S=[c for c in itertools.combinations(G,3) if len({FA[l] for l in c})==3]; J=[('Arabic',s) for s in S]+[('Arabic, whole group',tuple(G))]; r=np.random.default_rng(606); s=set(); ends=[l for l in sorted(T.AREA) if T.AREA[l]!='Caucasus']
    two=[p for p in itertools.combinations(sorted(G),2) if FA[p[0]]!=FA[p[1]]]
    while len(s)<40: s.add(two[r.integers(len(two))]+(str(r.choice(ends)),))
    J+=[('two plus outsider',c) for c in sorted(s)]; parts=['S America','N America','Oceania','SE Asia','Caucasus','Siberia']; s=set()
    while len(s)<20: s.add(tuple(str(r.choice([l for l in sorted(T.AREA) if T.AREA[l]==a])) for a in sorted(str(x) for x in r.choice(parts,5,replace=False))))
    J+=[('far apart, whole group',c) for c in sorted(s)]
    def pool(i,k,ls):      # for groups that already span five parts of the world, stand-ins come from any other family
        if k!='far apart, whole group': return T.standins(ls,2000+i,AREAS)
        p=[l for l in sorted(T.AREA) if l not in ls and FA[l] not in {FA[x] for x in ls}]; q=np.random.default_rng([2000+i,39]); return [p[j] for j in q.permutation(len(p))[:39]]
    J=[(k,ls,pool(i,k,ls)) for i,(k,ls) in enumerate(J)]; need=sorted({tuple(sorted(p)) for _,ls,st in J for p in [(x,y) for x,y in itertools.combinations(ls,2) if FA[x]!=FA[y]]+[(x,y) for x in st for y in ls]})
    for l in {l for n in need for l in n}: C.lang(l)
    print({l:len(C.lang(l)['L']) for l in G},len(J),'sets',len(need),'pairs','fewest stand-ins',min(len(x[2]) for x in J),flush=True); Z={}
    with mp.get_context('fork').Pool(2) as q:
        for i,(k,z) in enumerate(zip(need,q.imap(T.pair,[(M,)+n for n in need],chunksize=8))):
            Z[k]=z
            if i%300==299: print(i+1,flush=True)
        pd.DataFrame([k+(z,) for k,z in Z.items()],columns=['a','b','z']).to_csv(out+'_pairs.csv',index=False); L=[x for v in q.map(links,S,chunksize=1) for x in v]
    z=lambda x,y: Z.get(tuple(sorted((x,y))),0.); rows=[]
    for kind,ls,st in J: pv=pvals(ls,st,z); n=sum(v<=.05 for v in pv.values()); rows.append(dict(kind=kind,langs='+'.join(ls),standins=len(st),supported=n,size=len(ls),found=n==len(ls),p=' '.join(f'{l}:{v:.3f}' for l,v in pv.items()),pairs=' '.join(f'{x}~{y}:{z(x,y):.1f}' for x,y in itertools.combinations(ls,2) if FA[x]!=FA[y])))
    R=pd.DataFrame(rows); R.to_csv(out+'_sets.csv',index=False); print(R.groupby('kind',sort=False).agg(sets=('found','size'),found=('found','sum'),languages=('size','sum'),supported=('supported','sum')).to_string()); print(R[R.kind.str.startswith('Arabic')][['found','p','pairs']].to_string()); print(R[(R.kind=='two plus outsider')&R.found][['p','pairs']].to_string())
    L=pd.DataFrame(L,columns=['langs','a','word_a','label_a','b','word_b','label_b','meaning','prob']); L.to_csv(out+'_links.csv',index=False); d=L.drop_duplicates(['a','word_a','b','word_b','meaning']); t=pd.concat([d.label_a[d.label_a!=''],d.label_b[d.label_b!='']]); print(len(d),'different links; labels:',t.value_counts().head(12).to_dict(),'Arabic share',round(t.str.contains('Arabic').mean(),3)); print('; '.join(f'{x}~{y}={m}' for x,y,m in d.sample(min(40,len(d)),random_state=1)[['word_a','word_b','meaning']].itertuples(index=False)))
    P=pd.read_csv(old); Y={}
    for a,b,v in P[['a','b','z']].itertuples(index=False): Y[a,b]=Y[b,a]=v
    g=['Japanese','Vietnamese','WhiteHmong']+T.TK; st=sorted({a for a,_ in Y}-set(g)); print('Chinese case as one group (seen), stand-ins',len(st),{k:round(v,3) for k,v in pvals(g,st,lambda x,y:Y.get((x,y),0.)).items()})
