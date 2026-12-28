"""Step 5: a first, exploratory look at Sumerian. Not a search result: steps 3 and 4 decide how far any of it can be trusted.
Uses step4_blind_dev.csv and step4_blind_test.csv for the loan-free comparison."""
import os,sys; os.environ['OMP_NUM_THREADS']='1'
import ancient, wordlists as WL, blind as B, lostlang2 as L, numpy as np, pandas as pd
from sklearn.metrics import roc_auc_score as AUC
WL.VOW=set('aeiu'); X,info=ancient.sumerian(); S=[(w,s) for w,s in X['native'] if info[w]['freq']>=5]; A=X['Akkadian']; print('Sumerian one-word nouns seen 5+ times:',len(S),' Akkadian words used in Sumerian:',len(A))
ref=pd.concat([pd.read_csv('step4_blind_dev.csv'),pd.read_csv('step4_blind_test.csv')]); g0=ref[ref.kind=='none'].groupby('language').gain.mean(); rows=[]
for sh in (0,.1,.2):
    for sd in range(10):
        r=np.random.default_rng([sd,int(sh*100),607]); m=int(400*sh); q=[(w,s,0) for w,s in (S[i] for i in r.permutation(len(S))[:400-m])]+[(w,s,1) for w,s in (A[i] for i in r.permutation(len(A))[:m])]; (W,),nc,nv=WL.ints([s for _,s,_ in q]); y=np.array([v for *_,v in q]); g,o,z=B.fit_sym(W,nc,nv,sd,2)
        rows.append(dict(added_akkadian=sh,seed=sd,gain=g,auc=AUC(y,o) if m else np.nan,higher_than=(g0<g).mean()))
R=pd.DataFrame(rows); R.to_csv('step5_sumerian_blind.csv',index=False); print('gain per word in loan-free lists of',len(g0),'languages: median',round(g0.median(),3),'95th percentile',round(g0.quantile(.95),3)); print(R.groupby('added_akkadian').agg(gain=('gain','mean'),lo=('gain','min'),hi=('gain','max'),share_of_languages_below=('higher_than','mean'),auc=('auc','mean')).round(3))
# words that scholars have proposed as pre-Sumerian (Landsberger's craft and farming terms; list fixed before looking)
C='engar udul sipad šuhudak nukarib muhaldim simug tibira nagar bahar ušbar ašgab adgub šidim azlag damgar apin absin nimbar sulumb ulušin'.split()
a={w:i for i,(w,_) in enumerate(S)}; print('proposed words found in the dictionary list:',[w for w in C if w in a],' missing:',[w for w in C if w not in a]); C=[w for w in C if w in a]
rest=[s for w,s in S if w not in C]; sp_all=[s for _,s in S]; (T_,A_),nc,nv=WL.ints(rest,sp_all); sp=L.Space(nc,nv); Tn,Gn=sp.enc(T_); T,G=sp.enc(A_); odd=-L.score(L.native_model(sp,Tn,Gn,True,0)[0],T)/(T>=0).sum(1)
syl=np.array([sum(x in 'aeiu' for x in s) for s in sp_all]); nseg=np.array([len(s) for s in sp_all]); out=[]
for w in C:
    i=a[w]; peer=(syl==syl[i])&(np.abs(nseg-nseg[i])<=1); out.append(dict(word=w,meaning=info[w]['gw'].lower(),peers=int(peer.sum()),oddness_percentile=round(float((odd[peer]<odd[i]).mean()),2)))
Q=pd.DataFrame(out); Q.to_csv('step5_proposed_words.csv',index=False); print(Q.to_string()); p=Q.oddness_percentile.values; r=np.random.default_rng(0)
sim=np.array([np.mean(r.random(len(p))) for _ in range(100000)]); print('average percentile',round(p.mean(),3),'(0.5 = like other words of the same length)  share of random sets at least this odd:',round((sim>=p.mean()).mean(),3))
pr=[]
for (w,s) in A: pass
(T_,A2),nc,nv=WL.ints([s for _,s in S],[s for _,s in A]); sp=L.Space(nc,nv); Tn,Gn=sp.enc(T_); T,G=sp.enc(A2); mod=L.native_model(sp,Tn,Gn,True,0)[0]; o2=-L.score(mod,T)/(T>=0).sum(1); o1=-L.score(mod,Tn)/(Tn>=0).sum(1); print('control: Akkadian words against Sumerian nouns by the same oddness score, AUC',round(AUC(np.r_[np.zeros(len(o1)),np.ones(len(o2))],np.r_[o1,o2]),2))
