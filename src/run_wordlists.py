"""Hide the donors of loanwords in a language and ask how many there were. Method: lostlang2.decide, unchanged.
python run_wordlists.py <language>   reads <language>_words.csv (word, origin), writes <language>_results.csv"""
import os,sys; from paths import WIKT; os.environ['OMP_NUM_THREADS']='1'
import re,numpy as np,pandas as pd,multiprocessing as mp,lostlang2 as L,realdata as D
from sklearn.metrics import adjusted_rand_score as ARI
def estonian(w):      # near-phonemic spelling; length is dropped, as in the earlier real-language tests
    m={'õ':'ɤ','ä':'æ','ö':'ø','ü':'y','š':'ʃ','ž':'ʒ'}; o=[m.get(c,c) for c in w]; return [c for i,c in enumerate(o) if i==0 or c!=o[i-1]]
def russian(w):       # simple spelling-to-sound rules, stress and vowel reduction ignored
    J={'я':'a','ё':'o','ю':'u','е':'e'}; m=dict(zip('абвгдежзийклмнопрстуфхцчшщъыьэ','a b v g d e ʐ z i j k l m n o p r s t u f x ʦ ʨ ʂ ɕ - ɨ - e'.split())); o=[]
    for i,c in enumerate(w):
        if c in J:
            if i==0 or w[i-1] in 'аеёиоуыэюяъь': o.append('j')
            elif w[i-1] in 'бвгдзклмнпрстфх': o[-1]+='ʲ' if not o[-1].endswith('ʲ') else ''
            o.append(J[c])
        elif c=='и': 
            if i and w[i-1] in 'бвгдзклмнпрстфх': o[-1]+='ʲ'
            o.append('i')
        elif c=='ь':
            if i and w[i-1] in 'бвгдзклмнпрстфх': o[-1]+='ʲ'
        elif c!='ъ': o.append(m[c])
    return [c for i,c in enumerate(o) if i==0 or c!=o[i-1]]
G2P=dict(estonian=estonian,russian=russian); LANG=sys.argv[1]; X=pd.read_csv(WIKT+LANG+'_words.csv',keep_default_na=False); W0={k:g.word.tolist() for k,g in X.groupby('origin')}
TESTS=dict(estonian=[[],['Middle Low German'],['Russian'],['Swedish'],['Middle Low German','Russian'],['Middle Low German','Russian','Swedish'],['Middle Low German','High German']],
           russian=[[],['Turkic'],['Mongolic'],['Turkic','Mongolic'],['German'],['Turkic','German'],['Turkic','French']]).get(LANG)
def job(a):
    don,sd=a; g=G2P[LANG]; w=[x for d in don for x in W0[d]]; y=[i for i,d in enumerate(don,1) for _ in W0[d]]; (N,Lo),nc,nv=D.ints([g(x) for x in W0['native']],[g(x) for x in w]); r=np.random.default_rng([sd,12]); o=r.permutation(len(N))
    nb=200 if not don else max(10,round(.25*len(w))); W=Lo+[N[i] for i in o[:nb]]; y=np.array(y+[0]*nb); wd=w+[W0['native'][i] for i in o[:nb]]; tr=[N[i] for i in o[nb:nb+1000]]
    keep=np.array([not L.doubled(q) for q in W]); W=[q for q,k in zip(W,keep) if k]; y=y[keep]; wd=[q for q,k in zip(wd,keep) if k]; tr=[q for q in tr if not L.doubled(q)]
    k,z,_=L.decide(tr,W,nc,nv,19,sd); zl=L.label(tr,W,z,nc,nv,sd); K=len(don); kb,zb=0,None
    return dict(test=' + '.join(don) or 'none',seed=sd,words=len(W),true=K,found=k,score=ARI(y,z) if K else np.nan,loans_only=ARI(y[y>0],z[y>0]) if K>1 else np.nan,loans_labeled=(zl[y>0]>0).mean() if K else np.nan,native_labeled=(zl[y==0]>0).mean(),z=' '.join(map(str,z)),y=' '.join(map(str,y)),w=' '.join(wd))
if __name__=='__main__':
    L.analyse(*L.make_case(np.random.default_rng(0),1,40)[:2],L.NC,L.NV,True,1)
    with mp.get_context('fork').Pool(6) as p: R=pd.DataFrame(p.map(job,[(d,s) for d in TESTS for s in range(20)],chunksize=1))
    R.to_csv(LANG+'_results.csv',index=False); g=R.groupby('test',sort=False)
    print(g.agg(words=('words','first'),true=('true','first'),found=('found',lambda x:np.bincount(x,minlength=6).tolist()),score=('score','mean'),loans_only=('loans_only','mean'),loans=('loans_labeled','mean'),native=('native_labeled','mean')).round(2).to_string())
    for t,q in g:
        q=q[q.found==q.found.mode().iloc[0]].iloc[0]
        if q.found==0: continue
        names=['native']+t.split(' + '); y=[names[int(i)] for i in q.y.split()]; z=q.z.split(); print('---',t); print(pd.crosstab(pd.Series(y,name='origin'),pd.Series(z,name='group')).to_string())
        for k in range(1,q.found+1):
            ww=[a for a,b in zip(q.w.split(),z) if b==str(k)]; print(k,len(ww),'ends',pd.Series([x[-2:] for x in ww]).value_counts().head(5).to_dict(),'starts',pd.Series([x[:1] for x in ww]).value_counts().head(5).to_dict())
