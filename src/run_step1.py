"""Step 1: does letting a donor have two vowel classes stop one harmony language being counted as two?
python run_step1.py invented|estonian|russian|hungarian <first seed> <runs> <out.csv>"""
import os,sys; os.environ['OMP_NUM_THREADS']='1'
import wordlists as WL, lostlang2 as L, lostlang3 as M, numpy as np, pandas as pd, multiprocessing as mp
from sklearn.metrics import adjusted_rand_score as ARI
from scipy.optimize import linear_sum_assignment as LSA
SET,S0,NR,OUT=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
INV={'none':([],0,200),'none, native has harmony':([],1,200),'1 plain':([0],0,200),'1 with harmony':([1],0,200),'1 with harmony, native too':([1],1,200),'2 plain':([0,0],0,400),'1 plain + 1 with harmony':([0,1],0,400),'2 with harmony':([1,1],0,400)}
REAL=dict(estonian=[[],['Middle Low German'],['Russian'],['Middle Low German','Russian']],russian=[[],['Turkic'],['Mongolic'],['German'],['Turkic','Mongolic'],['Turkic','German'],['Turkic','French']],
          hungarian=[[],['Old Turkic'],['Slavic'],['German'],['Latin'],['Old Turkic','Slavic'],['Old Turkic','Latin'],['Slavic','Latin'],['Old Turkic','Slavic','Latin']])
def load(s):
    if s!='hungarian': return WL.csvlist(s,getattr(WL,s))
    H=WL.hungarian(); g=lambda *k: [x for q in k for x in H.get(q,[])]
    return {'native':g('Proto-Finno-Ugric','Proto-Uralic','Proto-Ugric','internal','derived word'),'Old Turkic':g('Turkic','Chuvash','Cuman'),'Slavic':g('Slavic'),'German':g('German'),'Latin':g('Latin')}
X=None if SET=='invented' else load(SET)
def sorted_right(y,z,seed):
    """share of labeled loans that sit in their own donor's group (average over donors), and the same after shuffling"""
    m=(y>0)&(z>0); ds=np.unique(y[y>0]); ks=np.unique(z[m])
    if len(ds)<2 or len(ks)<2: return np.nan,np.nan
    f=lambda a: (lambda C:C[LSA(-C)].sum()/len(ds))(np.array([[np.mean(z[m][a==d]==k) if (a==d).any() else 0 for k in ks] for d in ds]))
    r=np.random.default_rng(seed); return f(y[m]),np.mean([f(r.permutation(y[m])) for _ in range(100)])
def job(a):
    t,sd=a
    if SET=='invented': h,nh,n=INV[t]; nat,W,y=M.make_case(np.random.default_rng([sd,601,list(INV).index(t)]),h,n,nh); nc,nv=L.NC,L.NV; wd=['']*len(W); K=len(h)
    else: d=[] if t=='none' else t.split(' + '); nat,W,y,wd,nc,nv=WL.build(X,d,sd); K=len(d)
    o=dict(test=t,seed=sd,words=len(W),true=K); k,z,_=L.decide(nat,W,nc,nv,19,sd); k3,z3,s3=M.decide(nat,W,nc,nv,19,sd); lb,_=M.label(nat,W,z3,s3,nc,nv,sd); lo=L.label(nat,W,z,nc,nv,sd)
    for nm,kk,zz,ll in (('old',k,z,lo),('new',k3,z3,lb)): a_,c_=sorted_right(y,zz,sd); o.update({nm+'_found':kk,nm+'_sorted':a_,nm+'_chance':c_,nm+'_loans':(ll[y>0]>0).mean() if K else np.nan,nm+'_native':(ll[y==0]>0).mean()})
    o.update(y=' '.join(map(str,y)),z_old=' '.join(map(str,z)),z_new=' '.join(map(str,z3)),state=' '.join(map(str,s3)),w=' '.join(wd)); return o
if __name__=='__main__':
    T=list(INV) if SET=='invented' else [' + '.join(d) or 'none' for d in REAL[SET]]
    M.decide(*M.make_case(np.random.default_rng(0),[1],40)[:2],L.NC,L.NV,1,0); L.decide(*M.make_case(np.random.default_rng(0),[1],40)[:2],L.NC,L.NV,1,0)
    with mp.get_context('fork').Pool(2) as p: R=pd.DataFrame(p.imap(job,[(t,s) for s in range(S0,S0+NR) for t in T],chunksize=1))
    R.to_csv(OUT,index=False); cnt=lambda x: ' '.join(f'{k}:{v}' for k,v in x.value_counts().sort_index().items()); g=R.groupby('test',sort=False)
    print(g.agg(words=('words','median'),true=('true','first'),old=('old_found',cnt),new=('new_found',cnt),old_sort=('old_sorted','mean'),new_sort=('new_sorted','mean'),chance=('new_chance','mean'),old_loans=('old_loans','mean'),new_loans=('new_loans','mean'),old_nat=('old_native','mean'),new_nat=('new_native','mean')).round(2).to_string())
