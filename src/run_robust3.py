"""All four known cases under a mixed stand-in rule. FROZEN before running. Model and pair score of run_standins.py; lists of run_dated.py and run_premodern.py.
Why: with same-continent stand-ins only (run_robust2.py) an outsider of a very different sound type, Maori, counted as supported in the Near East group.
With far-away stand-ins only (run_power.py) unrelated Eurasian lists counted as supported. So neither kind alone is safe.
RULE stand-ins are 30 languages: 15 from the same continent outside the contact area and 15 from the Americas and Oceania, of other families than every
 member, drawn at random. Four more languages drawn the same way (two of each kind) are OUTSIDERS: they join the group as members and must not be supported.
 Five draws of 80 percent of the meanings. Supported in a draw: no stand-in fits the rest of the group as well. Counts if so in at least four draws.
CASES Arabic before 1800 (5 languages), old Chinese (9), Akkadian (Sumerian, Elamite, Hittite, Ancient Aramaic), Sanskrit and Pali (Central Thai, Shan, Surin Khmer, Nyakur, Indonesian)
GOALS 1 Arabic: all 5   2 Chinese: at least 7 of 9   3 Akkadian: all 4   4 Sanskrit: Indonesian, and at least 4 of 5   5 outsiders: at most 1 of 16
python run_robust3.py <ids cldf folder> <out prefix> <sets of run_confirm4> <sets of run_ancient> <pairs of run_dated>"""
import sys; _a=sys.argv[1:]
import run_premodern as PM
sys.argv=['x']+_a
import run_dated as DT
from run_premodern import T,Q,C,R2,R1
import run_ancient as A
import itertools,numpy as np,pandas as pd,multiprocessing as mp
FA=T.FA; ar=lambda *a:[l for l in sorted(T.AREA) if T.AREA[l] in a]; FAR=ar('N America','S America','Oceania')
CASES={'Arabic':('free',PM.G,ar('Siberia','SE Asia')),'Chinese':('nochinese',['Japanese','Vietnamese','WhiteHmong']+T.TK,ar('Caucasus','Siberia')),
       'Akkadian':('free',list(A.NE),ar('Siberia','SE Asia')),'Sanskrit':('free',['Central Thai','Shan','Surin Khmer','Nyakur','Indonesian'],ar('Caucasus','Siberia'))}
if __name__=='__main__':
    out=_a[1]
    for m,tr in T.MODEL.items(): R2.TAB[m]=R2.train_table(tr); R2.rates(); R2.LM[m]=R2.train_links(m,tr); R2.RAW.clear()
    f=R1.F[~R1.F.kind.isin(T.DROP)]; R2.RATE=f.assign(l=(f.kind!='native')*1.).groupby(['con','Language_ID']).l.mean().unstack(); R2.LG.clear(); a=PM.words(); b=DT.words(); c=T.words()
    r=np.random.default_rng(1313); add=[]; need=[]; J=[]
    for case,(m,g,near) in CASES.items():
        F=(pd.concat([b[~b.l.isin(PM.G)],a[a.l.isin(PM.G)]]) if case in('Arabic','Chinese') else c)[['l','con','mean','Form']]; cons=sorted(set(F.con)); fam={FA[x] for x in g}; okl=lambda v:[s for s in v if FA[s] not in fam and s not in g and s in set(F.l)]
        n1=[str(x) for x in r.permutation(okl(near))]; n2=[str(x) for x in r.permutation(okl(FAR))]; o=n1[:2]+n2[:2]; st=n1[2:17]+n2[2:17]; print(case,'stand-ins',len(st),'outsiders',o,flush=True)
        for d in range(5):
            keep=set(r.choice(cons,int(.8*len(cons)),replace=False)); n=lambda l:f'{l}@{case}{d}'; x=F[F.l.isin(g+st+o)&F.con.isin(keep)]; add.append(x.assign(l=x.l.map(n)))
            for l in g+st+o: FA[n(l)]=FA[l]
            mem=g+o; need+=[(m,)+tuple(sorted((n(p),n(q)))) for p,q in itertools.combinations(mem,2) if FA[p]!=FA[q]]+[(m,)+tuple(sorted((n(s),n(y)))) for s in st for y in mem]; J.append((case,d,m,[n(l) for l in g],[n(l) for l in o],[n(s) for s in st]))
    C.F=pd.concat(add,ignore_index=True); need=sorted(set(need))
    for l in sorted(set(C.F.l)): C.lang(l)
    print(len(need),'pairs',flush=True); Z={}
    with mp.get_context('fork').Pool(2) as q:
        for i,(k,z) in enumerate(zip(need,q.imap(T.pair,need,chunksize=8))):
            Z[k]=z
            if i%500==499: print(i+1,flush=True); pd.DataFrame([k+(z,) for k,z in Z.items()],columns=['model','a','b','z']).to_csv(out+'_pairs.csv',index=False)
    pd.DataFrame([k+(z,) for k,z in Z.items()],columns=['model','a','b','z']).to_csv(out+'_pairs.csv',index=False); rows=[]
    for case,d,m,g,o,st in J:
        z=lambda x,y:Z.get((m,)+tuple(sorted((x,y))),0.)
        for x in g+o: oth=[y for y in g if y!=x and FA[y]!=FA[x]]; me=sum(z(x,y) for y in oth); s=np.array([sum(z(v,y) for y in oth) for v in st]); rows.append(dict(case=case,draw=d,language=x.split('@')[0],outsider=x in o,evidence=round(me,2),best_standin=round(s.max(),2),supported=bool(me>s.max())))
    R=pd.DataFrame(rows); R.to_csv(out+'_draws.csv',index=False); S=R.groupby(['case','outsider','language'],sort=False).agg(draws_supported=('supported','sum'),evidence=('evidence','median'),best_standin=('best_standin','median')).reset_index(); S['supported']=S.draws_supported>=4; S.to_csv(out+'_summary.csv',index=False); print(S.to_string()); print(S.groupby(['case','outsider']).supported.agg(['size','sum']).to_string())
