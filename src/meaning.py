"""How often is a meaning borrowed across languages? Learned from the World Loanword Database (noun meanings, counted language by language)
and carried over to any English gloss through WordNet's 'is a kind of' ladder (bread > baked goods > food ...)."""
import os,re,io,zipfile,collections,numpy as np,pandas as pd
from paths import EXT
C=EXT+'wold/'; Z=zipfile.ZipFile(EXT+'wordnet.zip'); rd=lambda n: Z.read('wordnet/'+n).decode('utf8').split('\n')
IDX,HYP,NAME={}, {}, {}
for l in rd('index.noun'):
    if l and l[0]!=' ': q=l.split(); n=int(q[2]); IDX[q[0]]=q[-n:]
for l in rd('data.noun'):
    if l and l[0]!=' ':
        q=l.split(' | ')[0].split(); w=int(q[3],16); NAME[q[0]]=q[4]; p=q[4+2*w+1:]; HYP[q[0]]=[p[i+1] for i in range(0,4*int(q[4+2*w]),4) if p[i] in('@','@i')]
EXC={q[0]:q[1] for l in rd('noun.exc') for q in [l.split()] if len(q)>1}
def single(w):
    if w in IDX: return w
    if w in EXC and EXC[w] in IDX: return EXC[w]
    for a,b in (('ies','y'),('ves','f'),('ses','s'),('ches','ch'),('shes','sh'),('xes','x'),('s','')):
        if w.endswith(a) and w[:-len(a)]+b in IDX: return w[:-len(a)]+b
def head(g):
    """the main noun of a gloss, as a WordNet entry"""
    g=str(g).lower().replace('~','').replace('?','').replace('’',"'"); o=re.sub(r'\([^)]*\)|\[[^\]]*\]',' ',g).strip(' ,;'); g=o if o else re.sub(r'[()\[\]]',' ',g)
    g=re.split(r'[,;:/]| or | \+ ',g.strip())[0]
    if re.search('meaning unknown|unmng|uncertain',g): return None
    for part in (re.split(r' of | for | with | in | to | from | used | on | at | made | which | that | as ',g)[0],g):
        t=[x for x in re.findall(r"[a-z'\-]+",part) if x not in('a','an','the','type','kind','sort','some','certain')]
        for i in range(len(t)):
            w=single('_'.join(t[i:]))
            if w: return w
        for x in t[::-1]:
            w=single(x)
            if w: return w
    return None
def ladder(w,senses=2):
    """synsets above the word's commonest senses, with the first sense counting double"""
    f=collections.Counter()
    for r,s in enumerate(IDX.get(w,[])[:senses]):
        up={s}; new={s}
        while new: new={h for x in new for h in HYP.get(x,[])}-up; up|=new
        for x in up: f[x]+=1/(r+1)
    n=sum(1/(r+1) for r in range(min(senses,len(IDX.get(w,[]))))); return {k:v/n for k,v in f.items()} if n else {}
def survey(drop=()):
    F=pd.read_csv(C+'forms.csv',dtype=str); P=pd.read_csv(C+'parameters.csv',dtype=str).set_index('ID'); F=F[(F.Parameter_ID.map(P.Semantic_category)=='Noun')&~F.Language_ID.isin(drop)]; F['loan']=F.Borrowed.str[0].map({'1':1.,'2':1.,'3':.5,'4':0.,'5':0.})
    M=F.groupby(['Parameter_ID','Language_ID']).loan.mean().unstack(); q=pd.DataFrame({'gloss':P.Name.reindex(M.index).str.replace('^the ','',regex=True),'field':P.Semantic_field.reindex(M.index),'rate':M.mean(axis=1),'n':M.notna().sum(axis=1)}); q=q[q.n>=10].copy(); q['head']=q.gloss.map(head); return q,M
class Model:
    """kernel ridge regression on the ladders: meanings sharing higher rungs share borrowing rates; general rungs count less"""
    def __init__(s,q,lam=1.,senses=2):
        q=q[q['head'].notna()]; s.sen=senses; L=[ladder(w,senses) for w in q['head']]; df=collections.Counter(k for l in L for k in l); s.idf={k:np.log(len(L)/v) for k,v in df.items()}; s.ix={k:i for i,k in enumerate(s.idf)}; X=s.mat(L); s.mu=np.average(q.rate,weights=q.n); w=q.n.values/q.n.mean(); K=X@X.T; s.a=X.T@np.linalg.solve(K+lam*np.diag(1/w),q.rate.values-s.mu)
    def mat(s,L):
        X=np.zeros((len(L),len(s.ix)))
        for i,l in enumerate(L):
            for k,v in l.items():
                if k in s.ix: X[i,s.ix[k]]=v*s.idf[k]
        n=np.linalg.norm(X,axis=1,keepdims=True); return X/np.where(n>0,n,1)
    def predict(s,heads):
        """expected share of languages that borrow the word for this meaning; NaN where the gloss gives no usable noun"""
        ok=[bool(h) and bool(ladder(h,s.sen)) for h in heads]; X=s.mat([ladder(h,s.sen) if o else {} for h,o in zip(heads,ok)]); return np.where(ok,s.mu+X@s.a,np.nan)
