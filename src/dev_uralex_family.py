"""DEVELOPMENT look, not a test: old Germanic layer in Finnic. Pool the evidence by meaning over a family on each side:
score of meanings (m, m') = mean over (Finnic language, Germanic witness) of the best normalised word score. A meaning's evidence is its own
score against its scores with every other meaning (row and column). Prints how the top of the ranking is labelled."""
import sys,os; _ids,_out,_ur,_w=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4]
import find_layer as FL
from find_layer import *
import numpy as np,pandas as pd
R2.TAB[M]=R2.train_table(T.MODEL[M]); P_,g_=R2.TAB[M][0],R2.TAB[M][1]
selfs=lambda X,lx: np.array([S2.score(X[n,:lx[n]],X[n,:lx[n]],P_,g_,.6) for n in range(len(lx))])
f=pd.read_csv(_ur+'/forms.csv',dtype=str); b=pd.read_csv(_ur+'/borrowings.csv',dtype=str); p=pd.read_csv(_ur+'/parameters.csv',dtype=str).set_index('ID'); 
f['form']=f.item_IPA.fillna(f.item_UPA).fillna(f.Form).str.strip(); f['meaning']=f.Parameter_ID.map(p.Concepticon_ID); f=f.dropna(subset=['form','meaning']); don=b.groupby('Target_Form_ID').SourceLanguoid.apply(lambda x:'|'.join(sorted(set(map(str,x))))).to_dict(); f['don']=f.ID.map(don).fillna('')
I=pd.read_csv(_ids+'/forms.csv',dtype=str); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ip=pd.read_csv(_ids+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID; tmp=os.path.dirname(os.path.abspath(_out))+'/uralex_tmp/'
def wit(name):
    i=il[il.Name==name].ID.iloc[0]; d=I[I.Language_ID==i]; d=pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna(); fn=tmp+name.replace(' ','_')+'.csv'; d.to_csv(fn,index=False); return fn
def rank(a):
    fn=tmp+'U'+a+'.csv'; f[f.Language_ID==a][['form','meaning']].to_csv(fn,index=False); return fn
FIN=['203','204','207','208','209','210','211','212']; WIT=_w.split(',')
LA=[FL.load(rank(a)) for a in FIN]; LW=[FL.load(wit(w)) for w in WIT]
ms=sorted(set.intersection(*[set(d.meaning) for d,_,_,_ in LW[:1]]) & set().union(*[set(d.meaning) for d,_,_,_ in LA])); ix={m:i for i,m in enumerate(ms)}; n=len(ms)
tot=np.zeros((n,n)); cnt=np.zeros((n,n))
for Da,RA,rl,oa in LA:
    sa=selfs(RA,rl)
    for Db,A,la,ob in LW:
        Z=S2.simmat(RA,rl,A,la,P_,g_,.6).astype(float)/np.maximum(np.minimum(sa[:,None],selfs(A,la)[None,:]),1e-6)
        ra=[np.array(oa[m]) if m in oa else None for m in ms]; cb=[np.array(ob[m]) if m in ob else None for m in ms]
        R=np.full((n,Z.shape[1]),np.nan)
        for i,r in enumerate(ra):
            if r is not None: R[i]=Z[r].max(0)
        for j,c in enumerate(cb):
            if c is not None:
                v=R[:,c].max(1); ok=~np.isnan(v); tot[ok,j]+=v[ok]; cnt[ok,j]+=1
Zb=np.where(cnt>0,tot/np.maximum(cnt,1),np.nan); d=np.diag(Zb).copy(); off=Zb.copy(); np.fill_diagonal(off,np.nan)
zr=(d-np.nanmean(off,1))/np.nanstd(off,1); zc=(d-np.nanmean(off,0))/np.nanstd(off,0); sc=np.minimum(zr,zc)
ger=np.array([f[(f.Language_ID.isin(FIN))&(f.meaning==m)].don.str.contains('Germanic').any() for m in ms]); loan=np.array([(f[(f.Language_ID.isin(FIN))&(f.meaning==m)].don!='').any() for m in ms])
ok=~np.isnan(sc); od=np.argsort(-np.where(ok,sc,-9)); print(WIT,'meanings',ok.sum(),'germanic',ger[ok].sum(),'any loan',loan[ok].sum())
for k in (10,20,30,50): print('top',k,'germanic',ger[od[:k]].sum(),'any loan',loan[od[:k]].sum())
from scipy.stats import mannwhitneyu as U
print('AUC germanic vs rest', round(U(sc[ok&ger],sc[ok&~ger]).statistic/(ger[ok].sum()*(~ger[ok]).sum()),3))
nm=pd.read_csv(_ids+'/parameters.csv',dtype=str).drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
print([(nm.get(ms[i],'?'),round(sc[i],1),int(ger[i])) for i in od[:25]])
