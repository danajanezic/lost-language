"""Run the invented-language tests. Usage: python run_experiment.py   (writes experiment_results.csv)"""
import os, sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); os.environ['OMP_NUM_THREADS']='1'
import time, numpy as np, pandas as pd, multiprocessing as mp, lostlang as L
from sklearn.metrics import adjusted_rand_score as ARI
J=[]
for K,kind in [(0,'odd'),(0,'expressive'),(1,'odd'),(2,'odd'),(3,'odd')]: J+=[('A',K,200,.2,0.,kind,sd,True) for sd in range(10000,10100)]
for sm in (0.,.5,.8):
    for n in (25,50,100,200,400,800): J+=[('B',2,n,.2,sm,'odd',sd,sm==0) for sd in range(20000,20060)]
for K in (0,1):
    for n in (25,50,100,400,800): J+=[('N',K,n,.2,0.,'odd',sd,False) for sd in range(30000,30060)]
for c in (0.,.2,.4,.6,.8): J+=[('C',2,int(round(160/(1-c))),c,0.,'odd',sd,False) for sd in range(40000,40060)]
def job(a):
    e,K,n,c,sm,kind,sd,bl=a
    nat,W,y=L.make_case(np.random.default_rng([sd,K,n,int(sm*10),int(c*10)]),K,n,c,sm,kind); k,z,sc=L.fit(nat,W,seed=sd,Kmax=5)
    d=dict(test=e,true_donors=K,words=n,native_share=c if K else 1.,similarity=sm,native_kind=kind,seed=sd,found=k,grouping_score=ARI(y,z) if K else np.nan,
      loans_flagged=((z>0)&(y>0)).sum()/(y>0).sum() if K else np.nan,natives_flagged=((z>0)&(y==0)).sum()/(y==0).sum() if (y==0).any() else np.nan)
    if bl:
        kb,zb=L.baseline(nat,W,seed=sd); d.update(found_simple=kb,grouping_simple=ARI(y,zb) if K else np.nan)
    return d
if __name__=='__main__':
    t=time.time()
    with mp.get_context('fork').Pool(os.cpu_count()) as p: R=p.map(job,J,chunksize=5)
    pd.DataFrame(R).to_csv('experiment_results.csv',index=False); print(len(R),'cases',round(time.time()-t),'s')
