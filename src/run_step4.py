"""Step 4: learn 'native' from a list with unknown loans already in it (blind.py). World Loanword Database plus Russian, Estonian, Hungarian.
python run_step4.py <runs> <out.csv> <V> <dev|test|all>   dev and test are two halves of the languages"""
import os,sys; os.environ['OMP_NUM_THREADS']='1'
from paths import EXT
import wordlists as WL, realdata as D, blind as B, lostlang2 as L, numpy as np, pandas as pd, multiprocessing as mp
from run_step1_data import hungarian_sets
from sklearn.metrics import roc_auc_score as AUC
NR,OUT,V,PART=int(sys.argv[1]),sys.argv[2],int(sys.argv[3]),sys.argv[4]; N=400; C=EXT+'wold/'
def wold():
    F=pd.read_csv(C+'forms.csv',dtype=str); out={}
    for l in F.Language_ID.unique():
        X=F[(F.Language_ID==l)&F.Segments.notna()].drop_duplicates('Form'); s=X.Segments.map(D.segs); ok=s.map(len)>0; X=X[ok]; s=s[ok]
        a=s[X.Borrowed.str[0]=='5'].tolist(); b=s[X.Borrowed.str[0]=='1'].tolist()
        if len(a)>=300: out[l]=(a,b)
    return out
X=wold(); hu=hungarian_sets(); X['Hungarian*']=([s for _,s in hu['native']],[s for k in ('Old Turkic','Slavic','German','Latin') for _,s in hu[k]])
ru=WL.csvlist('russian',WL.russian); X['Russian*']=([s for _,s in ru['native']],[s for k in ru if k!='native' for _,s in ru[k]])
et=WL.csvlist('estonian',WL.estonian); X['Estonian*']=([s for _,s in et['native']],[s for k in et if k!='native' for _,s in et[k]])
KEYS=sorted(X); KEYS=KEYS if PART=='all' else KEYS[::2] if PART=='dev' else KEYS[1::2]; X={k:X[k] for k in KEYS}
def job(a):
    l,kind,sd=a; nat,lo=X[l]; r=np.random.default_rng([sd,604]); n=min(N,len(nat)); sh=0 if kind=='none' else len(lo)/(len(lo)+len(nat)) if kind=='natural' else float(kind); m=int(round(sh*n))
    if m>len(lo): return None
    A=[nat[i] for i in r.permutation(len(nat))[:n-m]]; Bq=[lo[i] for i in r.permutation(len(lo))[:m]]; W=A+Bq; y=np.r_[np.zeros(len(A)),np.ones(m)]; o=r.permutation(len(W)); W=[W[i] for i in o]; y=y[o]
    (W,),nc,nv=D.ints(W); k=np.array([not L.doubled(q) for q in W]); W=[q for q,x in zip(W,k) if x]; y=y[k]
    g,od,z=B.fit_sym(W,nc,nv,sd,V); at=B.atypical(W,nc,nv); d=dict(language=l,kind=kind,seed=sd,words=len(W),loans=int(y.sum()),share=y.mean(),gain=g,group=(z>0).mean())
    if 5<=y.sum()<len(y): t=np.argsort(-od)[:20]; u=np.argsort(-at)[:20]; d.update(auc=AUC(y,od),auc_simple=AUC(y,at),top20=y[t].mean(),top20_simple=y[u].mean(),in_group=(z[y>0]>0).mean(),nat_in_group=(z[y==0]>0).mean())
    return d
if __name__=='__main__':
    job((list(X)[0],'none',99)); jobs=[(l,k,s) for l in X for k in ('none','natural','0.05','0.1','0.2') for s in range(NR)]
    with mp.get_context('fork').Pool(2) as p: R=pd.DataFrame([d for d in p.imap(job,jobs,chunksize=2) if d])
    R.to_csv(OUT,index=False); print(len(X),'languages'); q=R[R.kind=='none'].groupby('language').gain.mean(); print('loan-free gain per word:',q.describe().round(3).to_dict())
    # threshold for each language: 95th percentile of loan-free lists of the OTHER languages
    N0=R[R.kind=='none']; R['thr']=[np.quantile(N0[N0.language!=l].gain,.95) for l in R.language]; R['hit']=R.gain>R.thr
    print(R.groupby('kind',sort=False).agg(lists=('gain','size'),languages=('language','nunique'),share=('share','mean'),gain=('gain','median'),detected=('hit','mean'),auc=('auc','mean'),auc_simple=('auc_simple','mean'),top20=('top20','mean'),top20_simple=('top20_simple','mean'),loans_in=('in_group','mean'),native_in=('nat_in_group','mean')).round(3).to_string())
    n=R[R.kind=='natural'].groupby('language').agg(share=('share','mean'),gain=('gain','mean'),hit=('hit','mean'),auc=('auc','mean'),simple=('auc_simple','mean')).round(2).sort_values('share'); n['loanfree_gain']=q.round(2); print(n.to_string())
