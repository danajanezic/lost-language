"""Nahuatl / Arabic / Quechua loans in Spanish, donors hidden.  python run_spanish.py <sabor forms.csv>"""
import sys,os,re,json,numpy as np,pandas as pd,unicodedata
import run_real as RR, lostlang as L
from sklearn.metrics import adjusted_rand_score as ARI
def g2p(w):
    """Spelling -> Mexican Spanish sounds (simple rules, no stress)."""
    w=unicodedata.normalize('NFC',w.lower()); w=w.replace('ü','W').replace('ñ','N')
    w=''.join(c for c in unicodedata.normalize('NFD',w) if not unicodedata.combining(c))
    w=re.sub('^x','s',w); w=w.replace('ch','C').replace('ll','Y').replace('rr','R'); w=re.sub('^r','R',w); w=re.sub('(?<=[nls])r','R',w)
    w=re.sub('qu(?=[ei])','k',w); w=re.sub('gu(?=[ei])','G',w); w=re.sub('g(?=[ei])','x',w).replace('j','x'); w=re.sub('[gh]u(?=[aeio])','W',w); w=w.replace('gW','W')
    w=re.sub('c(?=[ei])','s',w).replace('z','s').replace('c','k').replace('q','k').replace('G','g').replace('h','').replace('v','b')
    w=re.sub('(?<=[aeiou])x(?=t)','s',w); w=re.sub('y$','i',w).replace('y','Y'); w=re.sub('i(?=[aeou])','j',w); w=re.sub('u(?=[aeio])','W',w); w=re.sub('(?<=[aeo])i','j',w); w=re.sub('(?<=[aeo])u','W',w)
    m=dict(C='tʃ',Y='ʝ',R='r',W='w',N='ɲ',r='ɾ'); return [m.get(c,c) for c in w if c.isalpha()]
WL=json.load(open(__import__('paths').DATA+'spanish_loans.json')); 
S=pd.read_csv(sys.argv[1],dtype=str); S=S[(S.Language_ID=='Spanish')].drop_duplicates('Form'); allL={x for v in WL.values() for x in v}
n=[w for w in S.Form if re.fullmatch('[a-záéíóúüñ]{2,}',w) and w not in allL and not re.search('[aeií]r$|rse$',w)]
nat=[g2p(w) for w in n]; print('ordinary Spanish words',len(n)); print({w:''.join(g2p(w)) for w in ['aguacate','coyote','guajolote','xoloitzcuintle','alcalde','guitarra','huipil','cielo']})
out=[]
def one(name,don,sd,mode):
    r=np.random.default_rng(sd); W=[];y=[];wd=[]
    for i,(d,m) in enumerate(don,1):
        v=list(r.permutation(sorted(WL[d])))[:m]; W+=[g2p(x) for x in v]; y+=[i]*len(v); wd+=v
    o=r.permutation(len(nat)); nb=200 if not don else int(.25*len(W)); W+=[nat[i] for i in o[:nb]]; wd+=[n[i] for i in o[:nb]]; y=np.array(y+[0]*nb); tr=[nat[i] for i in o[nb:]]
    allw=W+tr; inv=sorted({s for w in allw for s in w}); c=[s for s in inv if not RR.isv(s)]; v=[s for s in inv if RR.isv(s)]; RR.setup(c,v); ix={s:i for i,s in enumerate(c+v)}; e=lambda w:[ix[s] for s in w]
    T=[e(w) for w in tr]; X=[e(w) for w in W]; k,z,sc=L.fit(T,X,seed=sd,Kmax=5,mode=mode); m=y>0; kb,zb=L.baseline(T,X,seed=sd)
    names=['native']+[d for d,_ in don]
    out.append(dict(test=name,mode=mode,seed=sd,words=len(W),true_donors=len(don),found=k,score=ARI(y,z) if don else np.nan,loans_only=ARI(y[m],z[m]) if len(don)>1 else np.nan,loans_flagged=(z[m]>0).mean() if don else np.nan,natives_flagged=(z[~m]>0).mean(),found_simple=kb,score_simple=ARI(y,zb) if don else np.nan))
    if sd==0 and don:
        print('---',name,mode); print(pd.crosstab(pd.Series([names[i] for i in y],name='origin'),pd.Series(z,name='group')).to_string())
        for g in range(1,k+1):
            ww=[wd[i] for i in range(len(wd)) if z[i]==g]; print(g,len(ww),'ends',pd.Series([w[-2:] for w in ww]).value_counts().head(4).to_dict(),'starts',pd.Series([w[:2] for w in ww]).value_counts().head(4).to_dict())
T=[('no donor',[]),('Nahuatl',[('Nahuatl',200)]),('Nahuatl+Arabic',[('Nahuatl',200),('Arabic',115)]),('Nahuatl+Arabic+Quechua',[('Nahuatl',200),('Arabic',115),('Quechua',50)])]
for mode in ('unigram','affix'):
    for nm,d in T:
        for sd in range(20): one(nm,d,sd,mode)
D=pd.DataFrame(out); D.to_csv('spanish_results.csv',index=False)
g=D.groupby(['mode','test'],sort=False); print(g.agg(words=('words','first'),true=('true_donors','first'),found=('found',lambda x:np.bincount(x,minlength=6).tolist()),score=('score','mean'),loans_only=('loans_only','mean'),loans=('loans_flagged','mean'),nat=('natives_flagged','mean'),simple=('found_simple',lambda x:np.bincount(x,minlength=6).tolist()),score_simple=('score_simple','mean')).round(2).to_string())
