"""Step 2: loans are a small part of a 600-word list. Trusted native words are still available for training.
python run_step2.py <runs> <out.csv>"""
import os,sys; os.environ['OMP_NUM_THREADS']='1'
import wordlists as WL, lostlang2 as L, lostlang3 as M, numpy as np, pandas as pd, multiprocessing as mp
from sklearn.metrics import roc_auc_score as AUC
NR,OUT=int(sys.argv[1]),sys.argv[2]; N=600
from run_step1_data import hungarian_sets
SETS={'invented':None,'Russian: Turkic':('ru','Turkic'),'Russian: German':('ru','German'),'Estonian: Middle Low German':('et','Middle Low German'),'Hungarian: Slavic':('hu','Slavic'),'Hungarian: Latin':('hu','Latin')}
X=dict(ru=WL.csvlist('russian',WL.russian),et=WL.csvlist('estonian',WL.estonian),hu=hungarian_sets())
def top(y,s,n): o=np.argsort(-s)[:n]; return (y[o]>0).mean()
def job(a):
    t,sh,sd=a
    if t=='invented': nat,W,y=M.make_case(np.random.default_rng([sd,int(sh*100),602]),[0] if sh else [],N,share=sh); nc,nv=L.NC,L.NV; wd=None
    else: l,d=SETS[t]; nat,W,y,wd,nc,nv=WL.build(X[l],[d] if sh else [],sd,share=sh,total=N,ntrain=1000)
    k,z,s=M.decide(nat,W,nc,nv,19,sd,Kmax=3); o=dict(test=t,share=sh,seed=sd,words=len(W),loans=int((y>0).sum()),train=len(nat),found=k)
    # ranking of all words, whether or not a donor was declared: one donor is assumed
    sp=L.Space(nc,nv); Tn,Gn=sp.enc(nat); T,G=sp.enc(W); sc,zs=M.search(sp,Tn,Gn,T,G,True,sd,1); od,on=M.odds(nat,W,M.donors(zs[1]),zs[1],nc,nv,sd) if zs[1].max() else (np.zeros((len(W),1)),np.zeros((len(nat),1))); od,on=od.max(1),on.max(1)
    base=-L.score(L.native_model(sp,Tn,Gn,True,sd)[0],T)/(T>=0).sum(1)       # simple rival: words least like the native vocabulary, per sound
    for lim in (.10,.02): f=od>np.quantile(on,1-lim); q=f'{int(lim*100)}'; o.update({'flag'+q:int(f.sum()),'right'+q:int((f&(y>0)).sum())})
    if sh: o.update(auc=AUC(y>0,od),auc_simple=AUC(y>0,base),top20=top(y,od,20),top20_simple=top(y,base,20))
    o.update(y=' '.join(map(str,y)),odds=' '.join(f'{v:.2f}' for v in od),w=' '.join(wd) if wd else ''); return o
if __name__=='__main__':
    jobs=[(t,sh,s) for s in range(NR) for t in SETS for sh in (0,.05,.1,.2,.4)]; jobs=[j for j in jobs if j[0]=='invented' or round(j[1]*N)<=len(X[SETS[j[0]][0]][SETS[j[0]][1]])]
    job(('invented',.05,999))
    with mp.get_context('fork').Pool(2) as p: R=pd.DataFrame(p.imap(job,jobs,chunksize=1))
    R.to_csv(OUT,index=False); g=R.groupby(['test','share'],sort=False)
    t=g.agg(loans=('loans','median'),detected=('found',lambda x:f'{(x>0).sum()}/{len(x)}'),flag10=('flag10','sum'),r10=('right10','sum'),flag2=('flag2','sum'),r2=('right2','sum'),nl=('loans','sum'),auc=('auc','mean'),auc_simple=('auc_simple','mean'),top20=('top20','mean'),top20_simple=('top20_simple','mean'))
    for q in ('10','2'): t['precision'+q]=t['r'+q]/t['flag'+q]; t['recall'+q]=t['r'+q]/t['nl']
    print(t.drop(columns=['flag10','r10','flag2','r2','nl']).round(2).to_string())
