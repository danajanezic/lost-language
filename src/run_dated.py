"""The Chinese case again, with old words only. FROZEN before running. Rule, model and stand-ins of run_standins.py; only the word lists change.
Reason: checking the links of run_standins.py by hand showed many modern words built from Chinese parts ('divorce', 'army'), so it was not a clean test of
ancient contact. The World Loanword Database dates its words. Kept, native words and loans alike:
  Japanese: Old, Late Old and Middle Japanese (before about 1600). Vietnamese: everything except 'Modern Era'. White Hmong: only words dated to the Hmong-Mien,
  Hmongic, West Hmongic or Far-West Hmongic stages (before the move to Southeast Asia); undated words are dropped.
The Tai-Kadai lists have no dates, so a newer loan there can still match an old one here; the donor is the same.
GOALS: the 19 sets of three found in 80 percent or more; 40 new sets of two of these languages plus an outsider, 10 percent or fewer; among reported links between
Japanese, Vietnamese or Hmong and another language, 75 percent or more of the dated words carry the specialists' label 'Chinese' (labels used only for checking).
Extra, no goal: six sets of four (Japanese, Vietnamese, Hmong and one Tai-Kadai language), found if at least three languages are supported.
python run_dated.py <ids cldf folder> <out prefix> <sets of run_confirm4> <sets of run_ancient>
RERUN after a loader fix, rules and goals unchanged: the survey writes some sounds as pairs ("ú/u"), and the first runs cut words there
(nearly all Hausa and Kanuri words, 29 percent of White Hmong and 7 percent of Indonesian)."""
import sys; _a=sys.argv[1:]
import run_standins as T, run_ancient as A, run_confirm4 as Q, run_confirm as C, run_shared2 as R2, run_shared as R1, known as K, realdata as D
import itertools,numpy as np,pandas as pd,multiprocessing as mp
from paths import EXT
FA=T.FA; M='nochinese'; KEEP={'Japanese':{'Old Japanese','Late Old Japanese','Middle Japanese'},'Vietnamese':None,'WhiteHmong':{'1-Hmong-Mien','2-Hmongic','3-West Hmongic','4-Far-West Hmongic'}}; TAG={}
def words():
    F=T.words(); F=F[~F.l.isin(KEEP)]; P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str); modern=set(P[P.Semantic_field.str.contains('Modern',na=False)].Concepticon_ID.dropna()); P=P.set_index('ID'); W=pd.read_csv(EXT+'wold/forms.csv',dtype=str); B=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str); B=B[B.Source_relation=='immediate'].drop_duplicates('Target_Form_ID').set_index('Target_Form_ID').Source_languoid; o=[F]
    for l,k in KEEP.items():
        w=W[(W.Language_ID==l)&W.Segments.notna()]; w=w[w.Age.isin(k)] if k else w[w.Age.notna()&(w.Age!='Modern Era')]; d=pd.DataFrame(dict(l=l,con=w.Parameter_ID.map(P.Concepticon_ID),mean=w.Parameter_ID.map(P.Name).str.replace('^the ','',regex=True),Form=[''.join(D.segs(s)) for s in w.Segments],don=w.ID.map(B).replace(D.MERGE),b=w.Borrowed.str[0])).dropna(subset=['con','mean','Form'])
        for r in d.itertuples(): TAG[l,C.clean(r.Form),r.con]=r.don if r.b in '12' and isinstance(r.don,str) else 'loan, source not given' if r.b in '12' else 'not a loan'
        o.append(d[['l','con','mean','Form']])
    F=pd.concat(o,ignore_index=True); return F[~F.con.isin(modern)]
def links(ls):
    R2.LEAVE=list(ls)+['Thai']; one=lambda l:np.ones(len(C.lang(l)['L']),bool); o=[]
    for p,po in Q.post([R2.Pair(M,x,y,one(x),one(y),7,0) for x,y in itertools.combinations(ls,2)])[0]:
        for (i,j),v in zip(p.links,po):
            if v>=.7: X,Y=C.lang(p.a),C.lang(p.b); i,j=p.ia[i],p.ib[j]; o.append(('+'.join(ls),p.a,X['Form'][i],TAG.get((p.a,X['Form'][i],X['con'][i]),''),p.b,Y['Form'][j],TAG.get((p.b,Y['Form'][j],Y['con'][j]),''),X['mean'][i],float(v)))
    R2.RAW.clear(); return o
if __name__=='__main__':
    out=_a[1]; Q.TAB=M; R2.TAB[M]=R2.train_table(T.MODEL[M]); R2.rates(); R2.LM[M]=R2.train_links(M,T.MODEL[M]); R2.RAW.clear(); f=R1.F[~R1.F.kind.isin(T.DROP)]; R2.RATE=f.assign(l=(f.kind!='native')*1.).groupby(['con','Language_ID']).l.mean().unstack(); R2.LG.clear(); C.F=words(); ar=T.CASE_AREA['China']
    S=[('Japanese','Vietnamese',t) for t in T.TK]+[('Japanese','WhiteHmong',t) for t in T.TK]+[('Vietnamese','WhiteHmong',t) for t in T.TK]+[('Japanese','Vietnamese','WhiteHmong')]; J=[('Chinese',s) for s in S]+[('Chinese, four languages',('Japanese','Vietnamese','WhiteHmong',t)) for t in T.TK]
    r=np.random.default_rng(505); s=set(); pool=['Japanese','Vietnamese','WhiteHmong']+T.TK; ends=[l for l in sorted(T.AREA) if T.AREA[l] in ('N America','S America','Caucasus')]
    while len(s)<40:
        x,y=sorted(str(v) for v in r.choice(pool,2,replace=False))
        if FA[x]!=FA[y] and {x,y}&set(KEEP): s.add((x,y,str(r.choice(ends))))
    J+=[('two plus outsider',c) for c in sorted(s)]; J=[(k,ls,T.standins(ls,1000+i,ar)) for i,(k,ls) in enumerate(J)]; need={(M,)+tuple(sorted(p)) for _,ls,st in J for p in [(x,y) for x,y in itertools.combinations(ls,2) if FA[x]!=FA[y]]+[(x,y) for x in st for y in ls]}; need=sorted(need)
    for l in {l for n in need for l in n[1:]}: C.lang(l)
    print({l:len(C.lang(l)['L']) for l in KEEP},len(J),'sets',len(need),'pairs',flush=True)
    with mp.get_context('fork').Pool(2) as q:
        Z={k:z for k,z in zip(need,q.imap(T.pair,need,chunksize=8))}; pd.DataFrame([k+(z,) for k,z in Z.items()],columns=['model','a','b','z']).to_csv(out+'_pairs.csv',index=False); L=[x for v in q.map(links,S,chunksize=1) for x in v]
    L=pd.DataFrame(L,columns=['langs','a','word_a','label_a','b','word_b','label_b','meaning','prob']); L.to_csv(out+'_links.csv',index=False); rows=[]
    for kind,ls,st in J:
        z=lambda x,y: Z.get((M,)+tuple(sorted((x,y))),0.); pv={}
        for x in ls: o=[y for y in ls if y!=x and FA[y]!=FA[x]]; me=sum(z(x,y) for y in o); pv[x]=(1+sum(sum(z(q,y) for y in o)>=me for q in st))/(1+len(st))
        n=sum(v<=.05 for v in pv.values()); k=len(ls); rows.append(dict(kind=kind,langs='+'.join(ls),standins=len(st),supported=n,found=n==k if k==3 else n>=3,p=' '.join(f'{l}:{v:.3f}' for l,v in pv.items()),pairs=' '.join(f'{x}~{y}:{z(x,y):.1f}' for x,y in itertools.combinations(ls,2) if FA[x]!=FA[y])))
    R=pd.DataFrame(rows); R.to_csv(out+'_sets.csv',index=False); print(R.groupby('kind',sort=False).agg(sets=('found','size'),found=('found','sum')).to_string()); print(R[R.kind!='two plus outsider'][['found','p','pairs']].to_string()); print(R[(R.kind=='two plus outsider')&R.found][['p','pairs']].to_string())
    d=L.drop_duplicates(['a','word_a','b','word_b','meaning']); t=pd.concat([d.label_a[d.label_a!=''],d.label_b[d.label_b!='']]); print(len(d),'different links; labels of the dated words in them:',t.value_counts().to_dict()); print('; '.join(f'{x}~{y}={m}' for x,y,m in d[['word_a','word_b','meaning']].itertuples(index=False)))
