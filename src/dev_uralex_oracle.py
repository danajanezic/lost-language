"""DEVELOPMENT look, not a test. ORACLE version (the table is learned from the meanings LABELLED as loans in the other folds, an upper bound): Germanic layer of Finnic. Learn family-to-family sound correspondences from all same-meaning word pairs
(no seeds), cross-fitted over 5 folds of meanings, and rank the held-out meanings with the adapted table.
Table for a fold: counts of aligned sound pairs in same-meaning pairs of the other folds (round 2: only the best-scoring quarter of those meanings)
against counts in shuffled-meaning pairs; P = clip(P0 + log ratio, -4, 5)."""
import sys,os; _ids,_out,_ur,_w,_g,_key=sys.argv[1:7]
import find_layer as FL
from find_layer import *
import numpy as np,pandas as pd
from scipy.stats import mannwhitneyu as U
R2.TAB[M]=R2.train_table(T.MODEL[M]); P0,g_=R2.TAB[M][0],R2.TAB[M][1]
selfs=lambda X,lx,P: np.array([S2.score(X[n,:lx[n]],X[n,:lx[n]],P,g_,.6) for n in range(len(lx))])
f=pd.read_csv(_ur+'/forms.csv',dtype=str); b=pd.read_csv(_ur+'/borrowings.csv',dtype=str); p=pd.read_csv(_ur+'/parameters.csv',dtype=str).set_index('ID')
f['form']=f.item_IPA.fillna(f.item_UPA).fillna(f.Form).str.strip(); f['meaning']=f.Parameter_ID.map(p.Concepticon_ID); f=f.dropna(subset=['form','meaning']); don=b.groupby('Target_Form_ID').SourceLanguoid.apply(lambda x:'|'.join(sorted(set(map(str,x))))).to_dict(); f['don']=f.ID.map(don).fillna('')
I=pd.read_csv(_ids+'/forms.csv',dtype=str); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ip=pd.read_csv(_ids+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID; tmp=os.path.dirname(os.path.abspath(_out))+'/uralex_tmp/'
def wit(name):
    i=il[il.Name==name].ID.iloc[0]; d=I[I.Language_ID==i]; d=pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna(); fn=tmp+name.replace(' ','_')+'.csv'; d.to_csv(fn,index=False); return FL.load(fn)
def rank(a):
    fn=tmp+'F'+a+'.csv'; f[f.Language_ID==a][['form','meaning']].to_csv(fn,index=False); return FL.load(fn)
GR=_g.split(','); LA=[rank(a) for a in GR]; LW=[wit(w) for w in _w.split(',')]
ms=sorted(set().union(*[set(d.meaning) for d,_,_,_ in LW]) & set().union(*[set(d.meaning) for d,_,_,_ in LA])); n=len(ms); ix={m:i for i,m in enumerate(ms)}
def pooled(P):
    tot=np.zeros((n,n)); cnt=np.zeros((n,n))
    for Da,RA,rl,oa in LA:
        sa=selfs(RA,rl,P)
        for Db,A,la,ob in LW:
            Z=S2.simmat(RA,rl,A,la,P,g_,.6).astype(float)/np.maximum(np.minimum(sa[:,None],selfs(A,la,P)[None,:]),1e-6); R=np.full((n,Z.shape[1]),np.nan)
            for i,m in enumerate(ms):
                if m in oa: R[i]=Z[np.array(oa[m])].max(0)
            for j,m in enumerate(ms):
                if m in ob:
                    v=R[:,np.array(ob[m])].max(1); ok=~np.isnan(v); tot[ok,j]+=v[ok]; cnt[ok,j]+=1
    Zb=np.where(cnt>0,tot/np.maximum(cnt,1),np.nan); d=np.diag(Zb).copy(); off=Zb.copy(); np.fill_diagonal(off,np.nan); return np.minimum((d-np.nanmean(off,1))/np.nanstd(off,1),(d-np.nanmean(off,0))/np.nanstd(off,0))
def counts(P,use,shuf):
    C=np.zeros((S2.K0,S2.K0)); r=np.random.default_rng(shuf)
    for Da,RA,rl,oa in LA:
        for Db,A,la,ob in LW:
            mm=[m for m in use if m in oa and m in ob]; tg=mm if shuf is None else [mm[i] for i in r.permutation(len(mm))]
            for m,t in zip(mm,tg):
                for x in oa[m]:
                    best=None
                    for y in ob[t]:
                        s=S2.score(RA[x,:rl[x]],A[y,:la[y]],P,g_,.6)
                        if best is None or s>best[0]: best=(s,y)
                    for u,v in S2.align(RA[x,:rl[x]],A[best[1],:la[best[1]]],P,g_):
                        if u>=0 and v>=0: C[u,v]+=1
    return C
def table(train,P,sc):
    use=train if sc is None else [m for m in train if sc[ix[m]]>=np.nanquantile([sc[ix[t]] for t in train],.75)]
    C1=counts(P,use,None); C0=sum(counts(P,use,s) for s in (1,2,3))/3.; q1=(C1+.5)/(C1+.5).sum(); q0=(C0+.5)/(C0+.5).sum(); w=C1/(C1+10.); return np.clip(P0+w*np.log(q1/q0),-4,5)
base=pooled(P0); sub=f[f.Language_ID.isin(GR)]; lab=np.array([sub[sub.meaning==m].don.str.contains(_key).any() for m in ms]); anyl=np.array([(sub[sub.meaning==m].don!='').any() for m in ms])
def rep(name,sc):
    ok=~np.isnan(sc); od=np.argsort(-np.where(ok,sc,-99)); print(name,'AUC',round(U(sc[ok&lab],sc[ok&~lab]).statistic/(lab[ok].sum()*(~lab[ok]).sum()),3),'top20',int(lab[od[:20]].sum()),'top40',int(lab[od[:40]].sum()),'of',int(lab[ok].sum()),'in',int(ok.sum()),'| any loan top20',int(anyl[od[:20]].sum()),flush=True)
rep('base',base); fold=np.random.default_rng(0).permutation(n)%5; out=np.full(n,np.nan); out1=np.full(n,np.nan)
for k in range(5):
    train=[ms[i] for i in range(n) if fold[i]!=k and lab[i]]; P1=table(train,P0,None); s1=pooled(P1); P2=table(train,P1,None); s2=pooled(P2); te=fold==k
    # standardise within the fold so folds can be merged
    for o,s in ((out1,s1),(out,s2)): o[te]=(s[te]-np.nanmean(s[te]))/np.nanstd(s[te])
rep('adapted round 1',out1); rep('adapted round 2',out); print('DONE')
