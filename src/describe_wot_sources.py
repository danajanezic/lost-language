"""DESCRIPTION, not a test: for the West Old Turkic sources of Hungarian loans, is a fitting word in the living Turkic lists under the same meaning,
under another meaning, or nowhere? Control lexicons give the chance level of a fit under any meaning."""

import sys; _ids=sys.argv[1]
import find_layer as FL
from find_layer import *
import numpy as np,pandas as pd
R2.TAB[M]=R2.train_table(T.MODEL[M]); P_,g_=R2.TAB[M][0],R2.TAB[M][1]
selfs=lambda X,lx: np.array([S2.score(X[n,:lx[n]],X[n,:lx[n]],P_,g_,.6) for n in range(len(lx))])
W=pd.read_csv('/home/claude/fresh/data/external/wot/repo/cldf/forms.csv',dtype=str); pc=pd.read_csv('/home/claude/fresh/data/external/wot/repo/cldf/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
s=W[W.Language_ID=='WOT'].copy(); s['c']=s.Parameter_ID.map(pc); k=[cd(x)[:16] for x in s.Form]; ok=[okc(x) and len(x)>=3 for x in k]; s=s[ok].reset_index(drop=True); k=[x for x,q in zip(k,ok) if q]; SA=np.zeros((len(k),16),np.int64); sl=np.array([len(x) for x in k])
for n,x in enumerate(k): SA[n,:len(x)]=x
ss=selfs(SA,sl); I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ip=pd.read_csv(_ids+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID; I['c']=I.Parameter_ID.map(ip); I=I.dropna(); t='/home/claude/fresh/try/wot2_tmp/'
print('sources',len(s),'with a meaning number',int(s.c.notna().sum()))
for w in ['Azerbaijani','Kumyk','Nogai','Hawaiian','Aymara','Basque','Hausa']:
    x=I[I.Language_ID==il[il.Name==w].ID.iloc[0]]; fb=t+'D'+w+'.csv'; pd.DataFrame(dict(form=x.Form,meaning=x.c)).dropna().to_csv(fb,index=False); Db,A,la,ob=FL.load(fb)
    Z=S2.simmat(SA,sl,A,la,P_,g_,.6).astype(float)/np.maximum(np.minimum(ss[:,None],selfs(A,la)[None,:]),1e-6); anyb=Z.max(1); has=np.array([c in ob for c in s.c]); same=np.array([Z[n,ob[c]].max() if c in ob else np.nan for n,c in enumerate(s.c)])
    print(w.ljust(12),'list',len(la),'| any meaning >=.7:',round((anyb>=.7).mean(),3),' >=.85:',round((anyb>=.85).mean(),3),'| sources whose meaning the list has',int(has.sum()),' same meaning >=.7:',round(np.nanmean(same[has]>=.7),3),' >=.5:',round(np.nanmean(same[has]>=.5),3),flush=True)
