"""DEVELOPMENT look, not a test: do the Germanic loans of Finnic fit SOME reconstructed Proto-Germanic lemma, whatever its meaning, better than
other Finnic words do? Best normalised fit of each Finnic word among 4,700 lemmas; ranking quality for the labelled loans; by word length."""

import sys,os; _ids,_out,_ur,_pg=sys.argv[1:5]
import find_layer as FL
from find_layer import *
import numpy as np,pandas as pd
from scipy.stats import mannwhitneyu as U
R2.TAB[M]=R2.train_table(T.MODEL[M]); P_,g_=R2.TAB[M][0],R2.TAB[M][1]; selfs=lambda X,lx: np.array([S2.score(X[n,:lx[n]],X[n,:lx[n]],P_,g_,.6) for n in range(len(lx))])
def arr(forms):
    k=[cd(x)[:16] for x in forms]; ok=[okc(x) and len(x)>=3 for x in k]; k=[x for x,q in zip(k,ok) if q]; A=np.zeros((len(k),16),np.int64); la=np.array([len(x) for x in k])
    for n,x in enumerate(k): A[n,:len(x)]=x
    return A,la,np.array(ok)
o=pd.read_csv(_pg+'/pgm_ortho_cognates.csv',dtype=str)['Proto-Germanic'].dropna(); o=o[~o.str.startswith('-')&~o.str.endswith('-')]
stem=lambda w: __import__('re').sub(r'(az|iz|uz|ō|ô|ą|aną|janą|ōną|ijaz|az)$','',w)
fo=[stem(w.replace('*','').replace('þ','θ').replace('hw','xw').replace('ą','a').replace('į','i').replace('ǫ','o').replace('ǭ','ō').replace('ų','u')) for w in o.unique()]; PA,pl,_=arr(fo); ps=selfs(PA,pl); print('lemmas',len(pl))
f=pd.read_csv(_ur+'/forms.csv',dtype=str); b=pd.read_csv(_ur+'/borrowings.csv',dtype=str); f['form']=f.item_IPA.fillna(f.item_UPA).fillna(f.Form).str.strip(); f=f.dropna(subset=['form']); don=b.groupby('Target_Form_ID').SourceLanguoid.apply(lambda x:'|'.join(sorted(set(map(str,x))))).to_dict(); res=[]
for a in ['203','204','207','208','209','210','211','212','902','901','907']:
    d=f[f.Language_ID==a]; RA,rl,ok=arr(d.form); d=d[ok]; Z=S2.simmat(RA,rl,PA,pl,P_,g_,.6).astype(float)/np.maximum(np.minimum(selfs(RA,rl)[:,None],ps[None,:]),1e-6); res.append(pd.DataFrame(dict(lang=a,form=d.form.values,best=Z.max(1),lemma=[fo[j] for j in Z.argmax(1)],n=rl,don=[don.get(x,'') for x in d.ID])))
r=pd.concat(res); fin=r[~r.lang.isin(['902','901','907'])]; g=fin.don.str.contains('Germanic').values; auc=lambda x,y: round(U(x[y],x[~y]).statistic/(y.sum()*(~y).sum()),3)
print('Finnic words',len(fin),'Germanic loans',g.sum(),'ranking quality',auc(fin.best.values,g))
for lo,hi in ((3,4),(5,5),(6,16)):
    m=(fin.n>=lo)&(fin.n<=hi); print('length',lo,hi,'words',int(m.sum()),'loans',int(g[m.values].sum()),'quality',auc(fin.best.values[m.values],g[m.values]),'| share with fit >=.8: loans',round((fin.best.values[m.values&g]>=.8).mean(),3),'other Finnic',round((fin.best.values[m.values&~g]>=.8).mean(),3),'| Samoyedic controls',round((r[r.lang.isin(['902','901','907'])&(r.n>=lo)&(r.n<=hi)].best>=.8).mean(),3))
print(fin[g].sort_values('best',ascending=False).drop_duplicates('lemma').head(25)[['form','lemma','best']].to_string(index=False)); print('DONE')
