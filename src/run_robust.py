"""The two dated ancient cases under two stricter rules. FROZEN before running. Pair score and models of run_standins.py; lists of run_dated.py and run_premodern.py.
Why: run_power.py and run_eurasia.py showed that far-away stand-ins (Americas, Oceania) and a single draw of words can make unrelated lists look supported.
RULE 1 stand-ins come from the same continent but outside the contact area, and from other families than every language of the group:
   Chinese case (Japanese, Vietnamese, White Hmong, six Tai-Kadai languages; old words only where dated): the 20 languages of the Caucasus and Siberia
   Arabic case (Hausa, Kanuri, Swahili, Tarifiyt Berber, Archi; words dated before the modern period): the languages of Siberia and Southeast Asia
RULE 2 five draws, each keeping a random 80 percent of the meanings. A language is SUPPORTED in a draw if no stand-in fits the rest of the group as well as it does.
   It counts as supported overall if that holds in at least four of the five draws.
Each group also gets three outsiders as extra members (Zuni, Yagua, Maori), which must not be supported.
GOALS 1 Arabic: all five supported   2 Chinese: at least seven of nine supported   3 outsiders: none of the six supported
python run_robust.py <ids cldf folder> <out prefix> <sets of run_confirm4> <sets of run_ancient> <pairs of run_dated>"""
import sys; _a=sys.argv[1:]
import run_premodern as PM
sys.argv=['x']+_a
import run_dated as DT
from run_premodern import T,Q,C,R2,R1
import itertools,numpy as np,pandas as pd,multiprocessing as mp
FA=T.FA; OUT=['Zuni','Yagua','Maori']; ar=lambda *a:[l for l in sorted(T.AREA) if T.AREA[l] in a]
CASES={'Arabic':('free',PM.G,ar('Siberia','SE Asia')),'Chinese':('nochinese',['Japanese','Vietnamese','WhiteHmong']+T.TK,ar('Caucasus','Siberia'))}
if __name__=='__main__':
    out=_a[1]
    for m,tr in T.MODEL.items(): R2.TAB[m]=R2.train_table(tr); R2.rates(); R2.LM[m]=R2.train_links(m,tr); R2.RAW.clear()
    f=R1.F[~R1.F.kind.isin(T.DROP)]; R2.RATE=f.assign(l=(f.kind!='native')*1.).groupby(['con','Language_ID']).l.mean().unstack(); R2.LG.clear(); a=PM.words(); b=DT.words(); F=pd.concat([b[~b.l.isin(PM.G)],a[a.l.isin(PM.G)]],ignore_index=True)[['l','con','mean','Form']]
    r=np.random.default_rng(909); cons=sorted(set(F.con)); add=[]; need=[]; J=[]
    for case,(m,g,st) in CASES.items():
        st=[s for s in st if FA[s] not in {FA[x] for x in g} and s not in g]; print(case,'stand-ins',len(st),flush=True)
        for d in range(5):
            keep=set(r.choice(cons,int(.8*len(cons)),replace=False)); n=lambda l:f'{l}@{case}{d}'; x=F[F.l.isin(g+st+OUT)&F.con.isin(keep)]; add.append(x.assign(l=x.l.map(n)))
            for l in g+st+OUT: FA[n(l)]=FA[l]
            mem=g+OUT; need+=[(m,)+tuple(sorted((n(p),n(q)))) for p,q in itertools.combinations(mem,2) if FA[p]!=FA[q]]+[(m,)+tuple(sorted((n(s),n(y)))) for s in st for y in mem]; J.append((case,d,m,[n(l) for l in g],[n(l) for l in OUT],[n(s) for s in st]))
    C.F=pd.concat(add,ignore_index=True); need=sorted(set(need))
    for l in sorted(set(C.F.l)): C.lang(l)
    print(len(need),'pairs',flush=True); Z={}
    with mp.get_context('fork').Pool(2) as q:
        for i,(k,z) in enumerate(zip(need,q.imap(T.pair,need,chunksize=8))):
            Z[k]=z
            if i%300==299: print(i+1,flush=True)
    rows=[]
    for case,d,m,g,o,st in J:
        z=lambda x,y:Z.get((m,)+tuple(sorted((x,y))),0.)
        for x in g+o: oth=[y for y in g if y!=x and FA[y]!=FA[x]]; me=sum(z(x,y) for y in oth); s=np.array([sum(z(v,y) for y in oth) for v in st]); rows.append(dict(case=case,draw=d,language=x.split('@')[0],outsider=x in o,evidence=round(me,2),best_standin=round(s.max(),2),supported=bool(me>s.max())))
    R=pd.DataFrame(rows); R.to_csv(out+'_draws.csv',index=False); S=R.groupby(['case','outsider','language'],sort=False).agg(draws_supported=('supported','sum'),evidence=('evidence','median'),best_standin=('best_standin','median')).reset_index(); S['supported']=S.draws_supported>=4; S.to_csv(out+'_summary.csv',index=False); print(S.to_string()); print(S.groupby(['case','outsider']).supported.agg(['size','sum']).to_string())
