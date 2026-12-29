"""Does a model learned from older contact see further back? FROZEN before running. Rule of run_robust3.py (mixed stand-ins, four random outsiders, five draws).
The sound table and link model of every earlier test were learned from English, French and Chinese loans, most of them recent ('free').
Here a second model, 'old', is learned only from the two older-contact donors that have labels: Arabic and Chinese loans in the World Loanword Database.
Both models score the same draws, stand-ins and outsiders, on the two cases that neither model was trained on:
 Akkadian (Sumerian, Elamite, Hittite, Ancient Aramaic) and Sanskrit with Pali (Central Thai, Shan, Surin Khmer, Nyakur, Indonesian).
GOALS for the 'old' model  1 Akkadian: all four supported (missed by 'free' in run_robust3.py)  2 Sanskrit: Indonesian, and at least four of five  3 outsiders: at most 1 of 8
The 'free' columns are for comparison on identical draws. Known limit: both cases were seen before; only the model is new.
python run_robust5.py <ids cldf folder> <out prefix> <sets of run_confirm4> <sets of run_ancient>"""
import sys
import run_standins as T
from run_standins import Q,C,R2,R1,A
import itertools,numpy as np,pandas as pd,multiprocessing as mp
FA=T.FA; ar=lambda *a:[l for l in sorted(T.AREA) if T.AREA[l] in a]; FAR=ar('N America','S America','Oceania'); MODELS={'free':T.MODEL['free'],'old':['Arabic','Chinese']}
CASES={'Akkadian':(list(A.NE),ar('Siberia','SE Asia')),'Sanskrit':(['Central Thai','Shan','Surin Khmer','Nyakur','Indonesian'],ar('Caucasus','Siberia'))}
if __name__=='__main__':
    out=T._out
    for m,tr in MODELS.items(): R2.TAB[m]=R2.train_table(tr); R2.rates(); R2.LM[m]=R2.train_links(m,tr); R2.RAW.clear()
    f=R1.F[~R1.F.kind.isin(T.DROP)]; R2.RATE=f.assign(l=(f.kind!='native')*1.).groupby(['con','Language_ID']).l.mean().unstack(); R2.LG.clear(); F=T.words()[['l','con','mean','Form']]
    r=np.random.default_rng(1515); cons=sorted(set(F.con)); add=[]; need=[]; J=[]
    for case,(g,near) in CASES.items():
        fam={FA[x] for x in g}; okl=lambda v:[s for s in v if FA[s] not in fam and s not in g and s in set(F.l)]; n1=[str(x) for x in r.permutation(okl(near))]; n2=[str(x) for x in r.permutation(okl(FAR))]; o=n1[:2]+n2[:2]; st=n1[2:17]+n2[2:17]; print(case,'stand-ins',len(st),'outsiders',o,flush=True)
        for d in range(5):
            keep=set(r.choice(cons,int(.8*len(cons)),replace=False)); n=lambda l:f'{l}@{case}{d}'; x=F[F.l.isin(g+st+o)&F.con.isin(keep)]; add.append(x.assign(l=x.l.map(n)))
            for l in g+st+o: FA[n(l)]=FA[l]
            mem=g+o; pr=[tuple(sorted((n(p),n(q)))) for p,q in itertools.combinations(mem,2) if FA[p]!=FA[q]]+[tuple(sorted((n(s),n(y)))) for s in st for y in mem]; need+=[(m,)+p for m in MODELS for p in pr]; J.append((case,d,[n(l) for l in g],[n(l) for l in o],[n(s) for s in st]))
    C.F=pd.concat(add,ignore_index=True); need=sorted(set(need))
    for l in sorted(set(C.F.l)): C.lang(l)
    print(len(need),'pairs',flush=True); Z={}
    with mp.get_context('fork').Pool(2) as q:
        for i,(k,z) in enumerate(zip(need,q.imap(T.pair,need,chunksize=8))):
            Z[k]=z
            if i%500==499: print(i+1,flush=True)
    rows=[]
    for m in MODELS:
        for case,d,g,o,st in J:
            z=lambda x,y:Z.get((m,)+tuple(sorted((x,y))),0.)
            for x in g+o: oth=[y for y in g if y!=x and FA[y]!=FA[x]]; me=sum(z(x,y) for y in oth); s=np.array([sum(z(v,y) for y in oth) for v in st]); rows.append(dict(model=m,case=case,draw=d,language=x.split('@')[0],outsider=x in o,evidence=round(me,2),best_standin=round(s.max(),2),supported=bool(me>s.max())))
    R=pd.DataFrame(rows); R.to_csv(out+'_draws.csv',index=False); S=R.groupby(['model','case','outsider','language'],sort=False).agg(draws_supported=('supported','sum'),evidence=('evidence','median'),best_standin=('best_standin','median')).reset_index(); S['supported']=S.draws_supported>=4; S.to_csv(out+'_summary.csv',index=False); print(S.to_string())
