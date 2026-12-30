"""DEVELOPMENT look, not a test: finding a layer with NO donor list at all. A word that has no counterpart in distant relatives is new to its
branch: an innovation or a loan. For each word of a Finnic language: evidence of a same-meaning match in each of 11 distant Uralic languages
(the tool's chance value), strongest one corrected for the number of relatives. Words ranked from least to most inherited-looking; checked against
UraLex labels (old Germanic or Baltic loan; any loan). Also the same ranking from UraLex's expert cognate sets, as an upper bound."""
import sys,os; _ids,_out,_ur=sys.argv[1:4]
import find_layer as FL
from find_layer import *
import adapt as AD
import numpy as np,pandas as pd
from scipy.stats import mannwhitneyu as U
R2.TAB[M]=R2.train_table(T.MODEL[M]); P_,g_=R2.TAB[M][0],R2.TAB[M][1]; selfs=lambda X,lx: np.array([S2.score(X[n,:lx[n]],X[n,:lx[n]],P_,g_,.6) for n in range(len(lx))])
f=pd.read_csv(_ur+'/forms.csv',dtype=str); b=pd.read_csv(_ur+'/borrowings.csv',dtype=str); l=pd.read_csv(_ur+'/languages.csv',dtype=str).set_index('ID').Name
f['form']=f.item_IPA.fillna(f.item_UPA).fillna(f.Form).str.strip(); f['meaning']=f.Parameter_ID; f['id']=f.ID; f=f.dropna(subset=['form']); don=b.groupby('Target_Form_ID').SourceLanguoid.apply(lambda x:'|'.join(sorted(set(map(str,x))))).to_dict()
tmp=os.path.dirname(os.path.abspath(_out))+'/uralex_tmp/'
def rank(a):
    fn=tmp+'I'+a+'.csv'; f[f.Language_ID==a][['form','meaning','id']].to_csv(fn,index=False); return FL.load(fn)
REL=['301','401','501','503','504','601','701','807','901','902','907']; LR=[rank(a) for a in REL]; relset=set(REL)
cog=f[f.Language_ID.isin(relset)&f.Cognacy.notna()]; cogs=set(zip(cog.meaning,cog.Cognacy))
res=[]
for a in ['203','204','207','208','209','210','211','212']:
    Da,RA,rl,oa=rank(a); sa=selfs(RA,rl); con=Da.meaning.values; pm=np.ones(len(rl)); k=np.zeros(len(rl))
    for Db,A,la,ob in LR:
        Z=S2.simmat(RA,rl,A,la,P_,g_,.6).astype(float)/np.maximum(np.minimum(sa[:,None],selfs(A,la)[None,:]),1e-6); p,_=AD.chance(Z,con,ob); ok=~np.isnan(p); pm[ok]=np.minimum(pm[ok],p[ok]); k+=ok
    inh=-np.log10(np.clip(1-(1-pm)**np.maximum(k,1),1e-12,1)); cg=f.set_index('ID').Cognacy.reindex(Da.id).values; ex=np.array([(m,c) in cogs if isinstance(c,str) else False for m,c in zip(con,cg)])
    res.append(pd.DataFrame(dict(lang=l[a],form=Da.form,inh=inh,k=k,expert=ex,don=[don.get(x,'') for x in Da.id])))
r=pd.concat(res); r=r[r.k>=6]; old=r.don.str.contains('Germanic|Baltic').values; anyl=(r.don!='').values; auc=lambda x,y: round(U(x[y],x[~y]).statistic/(y.sum()*(~y).sum()),3)
print('words',len(r),'old Germanic or Baltic loans',old.sum(),'any loan',anyl.sum())
print('scorer: ranking quality, old loans',auc(-r.inh.values,old),'| any loan',auc(-r.inh.values,anyl)); print('expert cognate sets: old loans',auc(-r.expert.values.astype(float),old),'| any loan',auc(-r.expert.values.astype(float),anyl))
q=r.sort_values('inh'); n=len(q)
for fr in (.1,.25,.5): h=q.head(int(n*fr)); print('least inherited',fr,': old loans',round(h.don.str.contains('Germanic|Baltic').mean(),3),'any loan',round((h.don!='').mean(),3))
print('base rates',round(old.mean(),3),round(anyl.mean(),3)); print('share with no expert cognate among relatives',round(1-r.expert.mean(),3),'| of those, any loan',round(anyl[~r.expert.values].mean(),3)); r.to_csv(_out+'_noninherited.csv',index=False); print('DONE')
