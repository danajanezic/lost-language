"""The Arabic case with dated words only. FROZEN before running. Rule of run_robust3.py (mixed stand-ins, four random outsiders, five draws).
Why: issue #16 pointed out that "before 1800" claimed more than the filters did. Archi kept 926 words with no date, and Tarifiyt Berber only dropped "after 1900".
Here every one of the five lists keeps only words that the World Loanword Database dates, and drops the periods listed in run_premodern.py as modern.
So the upper bounds are: Hausa and Kanuri before the period labelled Modern, Swahili before 1800, Berber before 1900, Archi older than 100 years.
The claim tested is therefore "words dated before about 1900", not "before 1800".
GOALS 1 at least four of the five languages supported  2 at most one of four outsiders supported
python run_robust4.py <ids cldf folder> <out prefix> <sets of run_confirm4> <sets of run_ancient> <pairs of run_dated>"""
import sys; _a=sys.argv[1:]
import run_premodern as PM
from run_premodern import T,Q,C,R2,R1,D
import itertools,numpy as np,pandas as pd,multiprocessing as mp
from paths import EXT
FA=T.FA; M='free'; G=PM.G; ar=lambda *a:[l for l in sorted(T.AREA) if T.AREA[l] in a]
if __name__=='__main__':
    out=_a[1]; R2.TAB[M]=R2.train_table(T.MODEL[M]); R2.rates(); R2.LM[M]=R2.train_links(M,T.MODEL[M]); R2.RAW.clear()
    f=R1.F[~R1.F.kind.isin(T.DROP)]; R2.RATE=f.assign(l=(f.kind!='native')*1.).groupby(['con','Language_ID']).l.mean().unstack(); R2.LG.clear(); F=PM.words(); F=F[~F.l.isin(G)]
    P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str); modern=set(P[P.Semantic_field.str.contains('Modern',na=False)].Concepticon_ID.dropna()); P=P.set_index('ID'); W=pd.read_csv(EXT+'wold/forms.csv',dtype=str); o=[F[['l','con','mean','Form']]]
    for l,k in PM.DROPAGE.items():
        w=W[(W.Language_ID==l)&W.Segments.notna()&W.Age.notna()]; w=w[~w.Age.isin(k)]; d=pd.DataFrame(dict(l=l,con=w.Parameter_ID.map(P.Concepticon_ID),mean=w.Parameter_ID.map(P.Name).str.replace('^the ','',regex=True),Form=[''.join(D.segs(s)) for s in w.Segments])).dropna(); o.append(d[~d.con.isin(modern)]); print(l,'dated words kept',len(o[-1]),flush=True)
    F=pd.concat(o,ignore_index=True); r=np.random.default_rng(1414); cons=sorted(set(F.con)); fam={FA[x] for x in G}; okl=lambda v:[s for s in v if FA[s] not in fam and s not in G and s in set(F.l)]
    n1=[str(x) for x in r.permutation(okl(ar('Siberia','SE Asia')))]; n2=[str(x) for x in r.permutation(okl(ar('N America','S America','Oceania')))]; O=n1[:2]+n2[:2]; st=n1[2:17]+n2[2:17]; print('stand-ins',len(st),'outsiders',O,flush=True); add=[]; need=[]; J=[]
    for d in range(5):
        keep=set(r.choice(cons,int(.8*len(cons)),replace=False)); n=lambda l:f'{l}@{d}'; x=F[F.l.isin(G+st+O)&F.con.isin(keep)]; add.append(x.assign(l=x.l.map(n)))
        for l in G+st+O: FA[n(l)]=FA[l]
        mem=G+O; need+=[(M,)+tuple(sorted((n(p),n(q)))) for p,q in itertools.combinations(mem,2) if FA[p]!=FA[q]]+[(M,)+tuple(sorted((n(s),n(y)))) for s in st for y in mem]; J.append((d,[n(l) for l in G],[n(l) for l in O],[n(s) for s in st]))
    C.F=pd.concat(add,ignore_index=True); need=sorted(set(need))
    for l in sorted(set(C.F.l)): C.lang(l)
    print(len(need),'pairs',flush=True)
    with mp.get_context('fork').Pool(2) as q: Z=dict(zip(need,q.imap(T.pair,need,chunksize=8)))
    rows=[]
    for d,g,o_,s_ in J:
        z=lambda x,y:Z.get((M,)+tuple(sorted((x,y))),0.)
        for x in g+o_: oth=[y for y in g if y!=x and FA[y]!=FA[x]]; me=sum(z(x,y) for y in oth); s=np.array([sum(z(v,y) for y in oth) for v in s_]); rows.append(dict(draw=d,language=x.split('@')[0],outsider=x in o_,evidence=round(me,2),best_standin=round(s.max(),2),supported=bool(me>s.max())))
    R=pd.DataFrame(rows); R.to_csv(out+'_draws.csv',index=False); S=R.groupby(['outsider','language'],sort=False).agg(draws_supported=('supported','sum'),evidence=('evidence','median'),best_standin=('best_standin','median')).reset_index(); S['supported']=S.draws_supported>=4; S.to_csv(out+'_summary.csv',index=False); print(S.to_string())
