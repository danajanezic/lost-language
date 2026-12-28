import unicodedata,re,numpy as np,pandas as pd,os
from paths import EXT as C
VS=set('aeiouyæøœɐɑɒɔəɘɛɜɞɤɨɪɯɵʉʊʌʏɶɚɿʅ')
MERGE={'French (Anglo-Norman)':'French','Old French':'French','Middle French':'French','Late Latin':'Latin','Middle Chinese':'Chinese','Standard Arabic':'Arabic','Arabic (Moroccan)':'Arabic','Early New High German':'German','New High German':'German','High German':'German','Bulgarian':'Slavic','Serbian':'Slavic','Kriol':'English','Ngaliwurru':'Jaminjung','Suriname Portuguese':'Portuguese'}
def segs(s):
    o=[]
    for x in str(s).split():
        x=x.split('/')[-1].replace('ː','').replace('ˑ','')
        if x in('+','_','#','-','') or re.fullmatch('[⁰¹²³⁴⁵⁶⁷⁸⁹˥˦˧˨˩]+',x): continue
        o.append(x)
    return o
isv=lambda x: unicodedata.normalize('NFD',x)[0] in VS
def ints(*lists):
    inv=sorted({s for l in lists for w in l for s in w}); c=[s for s in inv if not isv(s)]; v=[s for s in inv if isv(s)]; ix={s:i for i,s in enumerate(c+v)}; return [[[ix[s] for s in w] for w in l] for l in lists],len(c),len(v)
def wold():
    F=pd.read_csv(C+'wold/forms.csv',dtype=str); B=pd.read_csv(C+'wold/borrowings.csv',dtype=str); B=B[B.Source_relation=='immediate'].drop_duplicates('Target_Form_ID').set_index('Target_Form_ID').Source_languoid; F['donor']=F.ID.map(B).replace(MERGE); out={}
    for lang in F.Language_ID.unique():
        sure=('1','2','3') if lang=='Gurindji' else ('1',); X=F[(F.Language_ID==lang)&F.Segments.notna()].drop_duplicates('Form').copy(); X['s']=X.Segments.map(segs); X=X[X.s.map(len)>0]
        nat=X[X.Borrowed.str[0]=='5']; l=X[X.Borrowed.str[0].isin(sure)&X.donor.notna()&(X.donor!='Unidentified')]; c=l.donor.value_counts(); c=c[c>=25]; l=l[l.donor.isin(c.index)]
        if len(nat)>=150: out[lang]=(nat.s.tolist(),l.s.tolist(),l.donor.map({d:i+1 for i,d in enumerate(c.index)}).tolist(),list(c.index))
    return out
