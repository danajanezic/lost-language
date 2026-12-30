"""DEVELOPMENT look, not a test: a candidate list of MEANINGS for a whole family against several donor-side lists (Germanic layer of Finnic).
Pooled score as in dev_uralex_family.py (mean over every Finnic language and witness of the best normalised word score), standardised by row and
column. The list is cut as in the tool: longest top-k for which meanings paired at random (20 shuffles) scoring as high average a tenth of k."""
import sys,os; _ids,_out,_ur,_files,_g,_key=sys.argv[1:7]
import find_layer as FL
from find_layer import *
import numpy as np,pandas as pd
R2.TAB[M]=R2.train_table(T.MODEL[M]); P_,g_=R2.TAB[M][0],R2.TAB[M][1]; selfs=lambda X,lx: np.array([S2.score(X[n,:lx[n]],X[n,:lx[n]],P_,g_,.6) for n in range(len(lx))])
f=pd.read_csv(_ur+'/forms.csv',dtype=str); b=pd.read_csv(_ur+'/borrowings.csv',dtype=str); p=pd.read_csv(_ur+'/parameters.csv',dtype=str).set_index('ID')
f['form']=f.item_IPA.fillna(f.item_UPA).fillna(f.Form).str.strip(); f['meaning']=f.Parameter_ID.map(p.Concepticon_ID); f=f.dropna(subset=['form','meaning']); don=b.groupby('Target_Form_ID').SourceLanguoid.apply(lambda x:'|'.join(sorted(set(map(str,x))))).to_dict(); f['don']=f.ID.map(don).fillna('')
nm=pd.read_csv(_ids+'/parameters.csv',dtype=str).drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss; tmp=os.path.dirname(os.path.abspath(_out))+'/uralex_tmp/'
def rank(a):
    fn=tmp+'F'+a+'.csv'; f[f.Language_ID==a][['form','meaning']].to_csv(fn,index=False); return FL.load(fn)
GR=_g.split(','); LA=[rank(a) for a in GR]; LW=[FL.load(x) for x in _files.split(',')]
ms=sorted(set().union(*[set(d.meaning.astype(str)) for d,_,_,_ in LW]) & set().union(*[set(d.meaning) for d,_,_,_ in LA])); n=len(ms); tot=np.zeros((n,n)); cnt=np.zeros((n,n))
for Da,RA,rl,oa in LA:
    sa=selfs(RA,rl)
    for Db,A,la,ob in LW:
        ob={str(k):v for k,v in ob.items()}; Z=S2.simmat(RA,rl,A,la,P_,g_,.6).astype(float)/np.maximum(np.minimum(sa[:,None],selfs(A,la)[None,:]),1e-6); R=np.full((n,Z.shape[1]),np.nan)
        for i,m in enumerate(ms):
            if m in oa: R[i]=Z[np.array(oa[m])].max(0)
        for j,m in enumerate(ms):
            if m in ob:
                v=R[:,np.array(ob[m])].max(1); ok=~np.isnan(v); tot[ok,j]+=v[ok]; cnt[ok,j]+=1
Zb=np.where(cnt>=len(GR)//2,tot/np.maximum(cnt,1),np.nan); zz=np.minimum((Zb-np.nanmean(Zb,1,keepdims=True))/np.nanstd(Zb,1,keepdims=True),(Zb-np.nanmean(Zb,0,keepdims=True))/np.nanstd(Zb,0,keepdims=True))
sc=np.diag(zz).copy(); ok=~np.isnan(sc); idx=np.nonzero(ok)[0]; sh=[]
for s in range(20):
    pm=idx[np.random.default_rng(s).permutation(len(idx))]; v=zz[idx,pm]; v=v[(idx!=pm)&~np.isnan(v)]; sh.append(v)
S=np.sort(np.concatenate(sh)); od=idx[np.argsort(-sc[idx],kind='stable')]; kb=0
for k in range(1,len(od)+1):
    if (len(S)-np.searchsorted(S,sc[od[k-1]],side='left'))/20<=.10*k: kb=k
sub=f[f.Language_ID.isin(GR)]; lab=np.array([sub[sub.meaning==m].don.str.contains(_key).any() for m in ms]); anyl=np.array([(sub[sub.meaning==m].don!='').any() for m in ms])
r25=int((sc[idx]>=2.5).sum()); n25=np.array([(v>=2.5).sum() for v in sh]); L=od[:kb]
print('meanings',len(idx),'with a',_key,'loan',int(lab[idx].sum()),'any loan',int(anyl[idx].sum()),'| at 2.5:',r25,'shuffled mean',n25.mean(),'max',n25.max(),'z',round((r25-n25.mean())/max(n25.std(ddof=1),1e-9),1))
print('LIST',kb,'meanings | with a',_key,'loan',int(lab[L].sum()),'| any loan',int(anyl[L].sum())); print(' '.join(f"{nm.get(ms[i],'?')}{'*' if lab[i] else ('+' if anyl[i] else '')}" for i in L)); print('DONE')
