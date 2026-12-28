"""Step 3: known answers. Hide the Sumerian loans in Akkadian (and the Akkadian words in Sumerian) and see whether they are found.
python run_step3.py <runs> <out.csv>"""
import os,sys; os.environ['OMP_NUM_THREADS']='1'
import wordlists as WL, ancient, lostlang2 as L, lostlang3 as M, numpy as np, pandas as pd, multiprocessing as mp
from sklearn.metrics import roc_auc_score as AUC
NR,OUT=int(sys.argv[1]),sys.argv[2]; WL.VOW=set('aeiu')
X={'Akkadian':ancient.akkadian(),'Sumerian':ancient.sumerian()[0]}; DON={'Akkadian':'Sumerian','Sumerian':'Akkadian'}
def job(a):
    l,sh,sd=a; d=[DON[l]] if sh else []; n=600 if sh!=.8 else None; nat,W,y,wd,nc,nv=WL.build(X[l],d,sd,share=sh,total=n if sh!=.8 else None); k,z,s=M.decide(nat,W,nc,nv,19,sd,Kmax=3)
    sp=L.Space(nc,nv); Tn,Gn=sp.enc(nat); T,G=sp.enc(W); _,zs=M.search(sp,Tn,Gn,T,G,True,sd,1); z1=zs[1]; o1,on=M.odds(nat,W,M.donors(z1),z1,nc,nv,sd) if z1.max() else (np.zeros((len(W),1)),np.zeros((len(nat),1))); o1,on=o1.max(1),on.max(1)
    simple=-L.score(L.native_model(sp,Tn,Gn,True,sd)[0],T)/(T>=0).sum(1); r=dict(language=l,share=sh,seed=sd,words=len(W),loans=int((y>0).sum()),found=k)
    for lim in (.10,.02): f=o1>np.quantile(on,1-lim); q=str(int(lim*100)); r.update({'flag'+q:int(f.sum()),'right'+q:int((f&(y>0)).sum())})
    if sh: t=np.argsort(-o1)[:20]; u=np.argsort(-simple)[:20]; r.update(auc=AUC(y>0,o1),auc_simple=AUC(y>0,simple),top20=(y[t]>0).mean(),top20_simple=(y[u]>0).mean())
    r.update(y=' '.join(map(str,y)),z=' '.join(map(str,z)),odds=' '.join(f'{v:.2f}' for v in o1),w=' '.join(wd)); return r
if __name__=='__main__':
    for l in X:
        print(l,{k:len(v) for k,v in X[l].items()}); r=np.random.default_rng(1)
        for k,v in X[l].items(): print('  ',k,[(v[i][0],''.join(v[i][1])) for i in r.permutation(len(v))[:9]])
    job(('Akkadian',.2,99)); jobs=[(l,sh,s) for s in range(NR) for l in X for sh in (0,.8,.05,.1,.2,.4) if not (sh==.4 and round(600*sh)>len(X[l][DON[l]]))]
    with mp.get_context('fork').Pool(2) as p: R=pd.DataFrame(p.imap(job,jobs,chunksize=1))
    R.to_csv(OUT,index=False); g=R.groupby(['language','share']); cnt=lambda x: ' '.join(f'{k}:{v}' for k,v in x.value_counts().sort_index().items())
    t=g.agg(words=('words','median'),loans=('loans','median'),found=('found',cnt),auc=('auc','mean'),auc_simple=('auc_simple','mean'),top20=('top20','mean'),top20_simple=('top20_simple','mean'),nl=('loans','sum'),**{c:(c,'sum') for c in ('flag10','right10','flag2','right2')})
    for q in ('10','2'): t['prec'+q]=t['right'+q]/t['flag'+q]; t['recall'+q]=t['right'+q]/t['nl']
    print(t.drop(columns=['nl','flag10','right10','flag2','right2']).round(2).to_string())
    for l in X:
        q=R[(R.language==l)&(R.share==.2)].iloc[0]; o=np.array([float(v) for v in q.odds.split()]); y=[int(v) for v in q.y.split()]; w=q.w.split(' '); print(l,'top 40 at 20 percent, run 0 (* = real loan):',' '.join(w[i]+('*' if y[i] else '') for i in np.argsort(-o)[:40]))
