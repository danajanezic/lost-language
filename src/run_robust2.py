"""The two oldest known cases under the stricter rules of run_robust.py. FROZEN before running. Nothing tuned; model 'free' of run_standins.py.
 Near East, hidden donor Akkadian (about 2500 to 500 BCE): Sumerian, Elamite, Hittite, Ancient Aramaic. Stand-ins: Siberia and Southeast Asia.
 Southeast Asia, hidden donors Sanskrit and Pali (about 2,000 to 600 years ago): Central Thai, Shan, Surin Khmer, Nyakur, Indonesian. Stand-ins: Caucasus and Siberia.
Stand-ins are of other families than every member. Five draws of 80 percent of the meanings; a language is supported in a draw if no stand-in fits the rest
of the group as well; it counts if that holds in at least four draws. Three outsiders (Zuni, Yagua, Maori) join each group and must not be supported.
Both cases were seen before with far-away stand-ins (section 11), so this is a check of robustness, not a new case.
GOALS 1 Near East: all four supported  2 Southeast Asia: Indonesian supported, and at least four of the five  3 outsiders: none of six
Known complications: Aramaic is related to Akkadian; Thai, Khmer and Nyakur also trade words directly, so only Indonesian's support speaks for Sanskrit.
python run_robust2.py <ids cldf folder> <out prefix> <sets of run_confirm4> <sets of run_ancient>"""
import sys
import run_standins as T
from run_standins import Q,C,R2,R1,A
import itertools,numpy as np,pandas as pd,multiprocessing as mp
FA=T.FA; OUT=['Zuni','Yagua','Maori']; ar=lambda *a:[l for l in sorted(T.AREA) if T.AREA[l] in a]; M='free'
CASES={'Near East':(list(A.NE),ar('Siberia','SE Asia')),'Southeast Asia':(['Central Thai','Shan','Surin Khmer','Nyakur','Indonesian'],ar('Caucasus','Siberia'))}
if __name__=='__main__':
    out=T._out; R2.TAB[M]=R2.train_table(T.MODEL[M]); R2.rates(); R2.LM[M]=R2.train_links(M,T.MODEL[M]); R2.RAW.clear()
    f=R1.F[~R1.F.kind.isin(T.DROP)]; R2.RATE=f.assign(l=(f.kind!='native')*1.).groupby(['con','Language_ID']).l.mean().unstack(); R2.LG.clear(); F=T.words()[['l','con','mean','Form']]
    r=np.random.default_rng(1212); cons=sorted(set(F.con)); add=[]; need=[]; J=[]
    for case,(g,st) in CASES.items():
        st=[s for s in st if FA[s] not in {FA[x] for x in g} and s not in g]; print(case,'stand-ins',len(st),flush=True); assert set(g+st+OUT)<=set(F.l),set(g+st+OUT)-set(F.l)
        for d in range(5):
            keep=set(r.choice(cons,int(.8*len(cons)),replace=False)); n=lambda l:f'{l}@{case}{d}'; x=F[F.l.isin(g+st+OUT)&F.con.isin(keep)]; add.append(x.assign(l=x.l.map(n)))
            for l in g+st+OUT: FA[n(l)]=FA[l]
            mem=g+OUT; need+=[(M,)+tuple(sorted((n(p),n(q)))) for p,q in itertools.combinations(mem,2) if FA[p]!=FA[q]]+[(M,)+tuple(sorted((n(s),n(y)))) for s in st for y in mem]; J.append((case,d,[n(l) for l in g],[n(l) for l in OUT],[n(s) for s in st]))
    C.F=pd.concat(add,ignore_index=True); need=sorted(set(need))
    for l in sorted(set(C.F.l)): C.lang(l)
    print(len(need),'pairs',flush=True); Z={}
    with mp.get_context('fork').Pool(2) as q:
        for i,(k,z) in enumerate(zip(need,q.imap(T.pair,need,chunksize=8))):
            Z[k]=z
            if i%300==299: print(i+1,flush=True)
    pd.DataFrame([k[1:]+(z,) for k,z in Z.items()],columns=['a','b','z']).to_csv(out+'_pairs.csv',index=False); rows=[]
    for case,d,g,o,st in J:
        z=lambda x,y:Z.get((M,)+tuple(sorted((x,y))),0.)
        for x in g+o: oth=[y for y in g if y!=x and FA[y]!=FA[x]]; me=sum(z(x,y) for y in oth); s=np.array([sum(z(v,y) for y in oth) for v in st]); rows.append(dict(case=case,draw=d,language=x.split('@')[0],outsider=x in o,evidence=round(me,2),best_standin=round(s.max(),2),supported=bool(me>s.max())))
    R=pd.DataFrame(rows); R.to_csv(out+'_draws.csv',index=False); S=R.groupby(['case','outsider','language'],sort=False).agg(draws_supported=('supported','sum'),evidence=('evidence','median'),best_standin=('best_standin','median')).reset_index(); S['supported']=S.draws_supported>=4; S.to_csv(out+'_summary.csv',index=False); print(S.to_string())
