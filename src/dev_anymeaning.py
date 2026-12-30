"""DEVELOPMENT look, not a test: search the donor side's WHOLE word lists, any meaning (Germanic layer of Finnic).
For each Finnic word: its best normalised score against all words of a Germanic list (1000 sampled words), ranked among its best scores against
60 lexicons from South America and Papunesia (1000 sampled words each). Word evidence = mean over the 6 Germanic lists of the normal score of
that rank. Prints ranking quality for words labelled as Germanic loans."""
import sys,os; _ids,_out,_ur,_w,_g,_key=sys.argv[1:7]
import find_layer as FL
from find_layer import *
import numpy as np,pandas as pd
from scipy.stats import norm, mannwhitneyu as U
R2.TAB[M]=R2.train_table(T.MODEL[M]); P0,g_=R2.TAB[M][0],R2.TAB[M][1]
selfs=lambda X,lx: np.array([S2.score(X[n,:lx[n]],X[n,:lx[n]],P0,g_,.6) for n in range(len(lx))])
f=pd.read_csv(_ur+'/forms.csv',dtype=str); b=pd.read_csv(_ur+'/borrowings.csv',dtype=str)
f['form']=f.item_IPA.fillna(f.item_UPA).fillna(f.Form).str.strip(); don=b.groupby('Target_Form_ID').SourceLanguoid.apply(lambda x:'|'.join(sorted(set(map(str,x))))).to_dict(); f['don']=f.ID.map(don).fillna('')
I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); n_=I.groupby('Language_ID').size()
def lex(i,seed=0):
    k=[cd(x)[:16] for x in I[I.Language_ID==i].Form.dropna().unique()]; k=[x for x in k if okc(x) and len(x)>=3]; r=np.random.default_rng(seed).permutation(len(k))[:1000]; k=[k[j] for j in r]; A=np.zeros((len(k),16),np.int64); la=np.array([len(x) for x in k])
    for n,x in enumerate(k): A[n,:len(x)]=x
    return A,la,selfs(A,la)
ctl=[i for i in il[il.Macroarea.isin(['South America','Papunesia'])].ID if n_.get(i,0)>=1100][:60]; print('controls',len(ctl),flush=True)
CT=[lex(i) for i in ctl]; WT=[lex(il[il.Name==w].ID.iloc[0]) for w in _w.split(',')]; res=[]
for a in _g.split(','):
    d=f[f.Language_ID==a].dropna(subset=['form']); k=[cd(x)[:16] for x in d.form]; ok=[okc(x) and len(x)>=3 for x in k]; d=d[ok]; k=[x for x,q in zip(k,ok) if q]; RA=np.zeros((len(k),16),np.int64); rl=np.array([len(x) for x in k])
    for n,x in enumerate(k): RA[n,:len(x)]=x
    sa=selfs(RA,rl); best=lambda L: (S2.simmat(RA,rl,L[0],L[1],P0,g_,.6).astype(float)/np.maximum(np.minimum(sa[:,None],L[2][None,:]),1e-6)).max(1)
    C=np.array([best(L) for L in CT]); ev=np.zeros(len(k))
    for L in WT:
        s=best(L); ev+=norm.isf(((C>=s[None,:]).sum(0)+1)/(len(CT)+1))
    res.append(pd.DataFrame(dict(lang=a,form=d.form.values,don=d.don.values,ev=ev/len(WT),n=rl))); print(a,len(k),flush=True)
r=pd.concat(res); lab=r.don.str.contains(_key).values; r.to_csv(_out+'_anymeaning.csv',index=False)
print('words',len(r),'labelled',lab.sum(),'AUC',round(U(r.ev[lab],r.ev[~lab]).statistic/(lab.sum()*(~lab).sum()),3))
od=r.sort_values('ev',ascending=False); 
for k in (20,50,100): print('top',k,'labelled',int(od.don.str.contains(_key).head(k).sum()),'any loan',int((od.don!='').head(k).sum()))
print('base rate labelled',round(lab.mean(),3),'any loan',round((r.don!='').mean(),3)); print(od.head(30)[['lang','form','don','ev']].to_string(index=False)); print('DONE')
