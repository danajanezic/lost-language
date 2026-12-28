"""Step 7: Ancient Greek. (a) hide the proposed Pre-Greek words among inherited ones; (b) learn a foreign pattern from OTHER words (no known origin;
place names) and ask whether the proposed Pre-Greek words fit it. Method lostlang3 unchanged.   python run_greek.py <runs>"""
import os,sys; os.environ['OMP_NUM_THREADS']='1'
import greek, wordlists as WL, lostlang2 as L, lostlang3 as M, numpy as np, pandas as pd, multiprocessing as mp
from sklearn.metrics import roc_auc_score as AUC
from ranking import top_share
WL.VOW=set('aeiouyɛɔ'); NR=int(sys.argv[1]); X=greek.lists(); syl=lambda s: min(sum(c in WL.VOW for c in s),4)
def matched(y,o,n):
    """ranking score among words with the same number of vowels (so that longer words gain nothing), averaged by size"""
    y,o,n=map(np.asarray,(y,o,n)); a=[(AUC(y[n==k],o[n==k]),min(y[n==k].sum(),(1-y[n==k]).sum())) for k in np.unique(n) if 5<=y[n==k].sum()<=(n==k).sum()-5]; return np.average([q for q,_ in a],weights=[w for _,w in a]) if a else np.nan
def hide(a):
    d,sh,sd=a; ds=d.split(' + ') if sh else []; tot=240 if sh!=.8 else None; nat,W,y,wd,nc,nv=WL.build({**X},ds,sd,share=sh,total=tot); k,z,s=M.decide(nat,W,nc,nv,19,sd,Kmax=3)
    sp=L.Space(nc,nv); Tn,Gn=sp.enc(nat); T,G=sp.enc(W); _,zs=M.search(sp,Tn,Gn,T,G,True,sd,1); z1=zs[1]; o=M.odds(nat,W,M.donors(z1),z1,nc,nv,sd)[0].max(1) if z1.max() else np.zeros(len(W)); n=[min(sum(x>=nc for x in w),4) for w in W]; b=(y>0)*1
    r=dict(donors=d,share=sh,seed=sd,words=len(W),loans=int(b.sum()),found=k); lab=M.label(nat,W,z,s,nc,nv,sd)[0]; r.update(native_flagged=(lab[b==0]>0).mean())
    if sh: r.update(auc=AUC(b,o),auc_same_length=matched(b,o,n),auc_length_only=AUC(b,n),top20=top_share(b,o),loans_flagged=(lab[b>0]>0).mean())
    if len(ds)>1 and k>1: m=z>0; r['sorted']=max(np.mean([np.mean(z[m&(y==1)]==p),np.mean(z[m&(y==2)]==q)]) for p in range(1,k+1) for q in range(1,k+1) if p!=q)
    return r
def transfer(a):
    """learn 'foreign' from group src (no labels used from Pre-Greek), then score proposed Pre-Greek and unseen inherited words"""
    src,sd=a; r=np.random.default_rng([sd,701]); nat=X['native']; o=r.permutation(len(nat)); tr=[nat[i][1] for i in o[:300]]; te=[nat[i] for i in o[300:]]; tagged={w for w,_ in X['PreGreek']}
    if src=='native again': W=[s for _,s in te[:100]]; te=te[100:]
    else: g=[(w,s) for w,s in X[src] if not greek.TAG(w)] if src!='Latin + Semitic' else X['Latin']+X['Semitic']; W=[s for _,s in g]; p=r.permutation(len(W))[:150]; W=[W[i] for i in p]
    sets={'PreGreek':[s for w,s in X['PreGreek'] if s not in W],'native':[s for _,s in te],'other loans':[s for _,s in X['Latin']+X['Semitic'] if s not in W]}; allw=W+[s for v in sets.values() for s in v]; (a_,b_),nc,nv=WL.ints(tr,allw); w_,rest=b_[:len(W)],b_[len(W):]
    k=M.decide(a_,w_,nc,nv,19,sd,Kmax=2)[0]; sp=L.Space(nc,nv); Tn,Gn=sp.enc(a_); T,G=sp.enc(w_); _,zs=M.search(sp,Tn,Gn,T,G,True,sd,1); z=zs[1]
    if not z.max(): return dict(learned_from=src,seed=sd,words=len(W),found=k)
    od=M.odds(rest,w_,M.donors(z),z,nc,nv,sd)       # second output scores `rest` against the donor, but with rest as background; so recompute with the true background
    comps,base=L.native_model(sp,Tn,Gn,True,sd); Tr,Gr=sp.enc(rest); bg=L.score(comps,Tr); st=[x for x in np.unique(z) if x]; vt=sp.vt; cn=np.zeros((2,vt)); tn=np.zeros((2,5)); cv=np.zeros((max(st)+1,vt)); tv=np.zeros((max(st)+1,5)); ns=np.bincount(z)
    for i in range(len(w_)):
        if z[i]: M._add2(T,G,i,cn[1],tn[1],cv[z[i]],tv[z[i]],1.)
    f=np.array([np.logaddexp.reduce([M._pred2(Tr,Gr,i,cn[1],tn[1],cv[y],tv[y],base,L.AL)+np.log(ns[y]) for y in st])-bg[i] for i in range(len(rest))]); g=np.repeat(list(sets),[len(v) for v in sets.values()]); n=np.array([syl(s) for v in sets.values() for s in v])
    q=lambda a_,b_: (lambda m:(AUC(g[m]==a_,f[m]),matched((g[m]==a_)*1,f[m],n[m])))(np.isin(g,[a_,b_])); A,B=q('PreGreek','native'),q('other loans','native'); return dict(learned_from=src,seed=sd,words=len(W),found=k,pregreek_vs_native=A[0],pregreek_vs_native_same_length=A[1],otherloans_vs_native_same_length=B[1])
if __name__=='__main__':
    hide(('PreGreek',.4,99)); J=[(d,sh,s) for s in range(NR) for d,sh in [('PreGreek',0)]+[('PreGreek',x) for x in (.05,.1,.2,.4,.8)]+[('Latin',.2),('unknown',.8),('PreGreek + Latin',.8)]]
    with mp.get_context('fork').Pool(2) as p: H=pd.DataFrame(p.imap(hide,J,chunksize=1)); V=pd.DataFrame(p.imap(transfer,[(g,s) for s in range(NR) for g in ('unknown','places','Latin + Semitic','native again')],chunksize=1))
    H.to_csv('greek_hidden.csv',index=False); V.to_csv('greek_transfer.csv',index=False); cnt=lambda x: ' '.join(f'{k}:{v}' for k,v in x.value_counts().sort_index().items())
    print(H.groupby(['donors','share']).agg(words=('words','median'),loans=('loans','median'),found=('found',cnt),**{c:(c,'mean') for c in H if c.startswith(('auc','top','loans_f','native_f','sorted'))}).round(2).to_string()); print(V.groupby('learned_from').agg(words=('words','median'),found=('found',cnt),**{c:(c,'mean') for c in V if '_vs_' in c},lo=('pregreek_vs_native_same_length','min'),hi=('pregreek_vs_native_same_length','max')).round(3).to_string())
