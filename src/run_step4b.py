"""Step 4, second way: no trusted native list, but MEANING helps. Across languages some meanings are rarely borrowed (body parts, 'two',
'water') and others often. Words for rarely borrowed meanings stand in for 'native', whatever their true origin; the rest is searched.
How often a meaning is borrowed is counted in the OTHER languages only. Verbs are left out on both sides.
python run_step4b.py <runs> <out.csv> <dev|test|all>"""
import os,sys; os.environ['OMP_NUM_THREADS']='1'
from paths import EXT
import realdata as D, blind as B, lostlang2 as L, lostlang3 as M, numpy as np, pandas as pd, multiprocessing as mp
from sklearn.metrics import roc_auc_score as AUC
NR,OUT,PART=int(sys.argv[1]),sys.argv[2],sys.argv[3]; C=EXT+'wold/'; N=400
F=pd.read_csv(C+'forms.csv',dtype=str); P=pd.read_csv(C+'parameters.csv',dtype=str).set_index('ID'); F['meaning']=F.Parameter_ID.map(P.Name); F=F[F.Segments.notna()&~F.meaning.str.match('(the )?to |to ',na=False)]
F['b']=F.Borrowed.str[0]; F['loan']=F.b.map({'1':1.,'2':1.,'3':.5,'4':0.,'5':0.}); MM=F.groupby(['Parameter_ID','Language_ID']).loan.mean().unstack()
def lang(l):
    x=F[(F.Language_ID==l)&F.b.isin(['1','5'])].drop_duplicates('Form').copy(); x['s']=x.Segments.map(D.segs); x=x[x.s.map(len)>0]; x['rate']=x.Parameter_ID.map(MM.drop(columns=l).mean(1)); x['y']=(x.b=='1')*1; return x[x.rate.notna()]
X={l:lang(l) for l in sorted(F.Language_ID.unique())}; X={l:x for l,x in X.items() if len(x)>=450 and x.y.sum()>=15}; KEYS=list(X); KEYS=KEYS if PART=='all' else KEYS[::2] if PART=='dev' else KEYS[1::2]
def job(a):
    l,kind,sd=a; x=X[l]; r=np.random.default_rng([sd,606]); cut=x.rate.quantile(1/3); tr=x[x.rate<=cut]; te=x[x.rate>cut]
    if kind=='loans removed': te=te[te.y==0]
    if kind=='true natives': n=te[te.y==0]; h=n.iloc[r.permutation(len(n))[:len(n)//2]]; tr=h; te=te.drop(h.index)
    te=te.iloc[r.permutation(len(te))[:N]]; (a_,b_),nc,nv=D.ints(tr.s.tolist(),te.s.tolist()); k=np.array([not L.doubled(q) for q in b_]); W=[q for q,z in zip(b_,k) if z]; nat=[q for q in a_ if not L.doubled(q)]; te=te[k]; y=te.y.values
    d=dict(language=l,kind=kind,seed=sd,train=len(nat),train_loans=tr.y.mean(),words=len(W),loans=int(y.sum()),share=y.mean()); d['found']=M.decide(nat,W,nc,nv,19,sd,Kmax=2)[0]
    sp=L.Space(nc,nv); Tn,Gn=sp.enc(nat); T,G=sp.enc(W); _,zs=M.search(sp,Tn,Gn,T,G,True,sd,1); z=zs[1]; od=M.odds(nat,W,M.donors(z),z,nc,nv,sd)[0].max(1) if z.max() else np.zeros(len(W)); simple=-L.score(L.native_model(sp,Tn,Gn,True,sd)[0],T)/(T>=0).sum(1)
    if 5<=y.sum()<len(y):
        rk=lambda v: pd.Series(v).rank().values/len(v); mean_=te.rate.values
        for n,v in (('sound',od),('simple',simple),('meaning',mean_),('sound+meaning',rk(od)+rk(mean_)),('simple+meaning',rk(simple)+rk(mean_))): d['auc_'+n]=AUC(y,v); d['top20_'+n]=y[np.argsort(-v)[:20]].mean()
    return d
if __name__=='__main__':
    job((KEYS[0],'mixed',99)); jobs=[(l,k,s) for l in KEYS for k in ('mixed','loans removed','true natives') for s in range(NR)]
    with mp.get_context('fork').Pool(2) as p: R=pd.DataFrame(p.imap(job,jobs,chunksize=1))
    R.to_csv(OUT,index=False); print(len(KEYS),'languages'); R['hit']=R.found>0
    print(R.groupby('kind',sort=False).agg(train=('train','median'),train_loans=('train_loans','mean'),share=('share','mean'),reported=('hit','mean'),**{c:(c,'mean') for c in R if c.startswith(('auc_','top20_'))}).round(2).T.to_string())
    m=R.pivot_table(index='language',columns='kind',values='hit'); a=R[R.kind=='mixed'].groupby('language')[['share','auc_sound','auc_simple','auc_meaning','auc_simple+meaning']].mean(); print(a.join(m).round(2).to_string())
