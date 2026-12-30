"""A fresh language pair: the old layer of Romanian and Albanian. FROZEN and committed before running.
Everything on lost languages so far came from one pair of lists (Latin and Greek). Romanian has a famous layer of words with no Latin or Slavic
source that have counterparts in Albanian; whether Romanian took them from an early form of Albanian or both took them from a lost Balkan language
(Dacian, Thracian) is an old dispute. The World Loanword Database's Romanian chapter labels such words "Albanian" (42 rows) or "Unidentified" (15).
None of this has been looked at in this project.
  A lists   Romanian words by the database's source label: Albanian; Unidentified; and, as checks, Hungarian and Turkish
  B         the whole Albanian list of the Intercontinental Dictionary Series (Tosk), about 2,000 words, no marks
  pool      Romanian words the database gives as "no evidence for borrowing"
  rule      as in sections 46, 49 and 55: evidence against shuffled meanings (median of five draws of 80 percent), supported only if above all 40
            random lists of the same size from the pool. Meanings are the survey's own; no gloss matching.
GOALS (known answers)  1 the Albanian-labelled words are supported   2 the Hungarian loans are not (Albanian has no Hungarian layer)
                       3 the Turkish loans are supported (Albanian took many of the same Ottoman words)
QUESTION do the 15 words of unidentified source fit Albanian? (Fifteen is below what section 50 found reliable; a "no" will mean little.)
What a pass on goal 1 would and would not show: that the method finds, from the two vocabularies alone, the tie a specialist marked. Not which way the
words went, and not that a lost language lies behind them.
python run_romanian.py <ids cldf folder> <out prefix> x x"""
import sys; _o=sys.argv[2]; _ids=sys.argv[1]
import run_standins as T
from run_standins import Q,C,R2,R1
import re,numpy as np,pandas as pd,multiprocessing as mp, realdata as D
from paths import EXT
M='free'; N=40; LISTS={'RoAlbanian':['Albanian'],'RoUnidentified':['Unidentified'],'RoHungarian':['Hungarian'],'RoTurkish':['Turkish']}; EXPECT={'RoAlbanian':True,'RoHungarian':False,'RoTurkish':True,'RoUnidentified':None}
def alb(w):
    w=re.sub(r'\(.*?\)','',str(w).lower()).split(',')[0].split(';')[0].split('/')[0].strip()
    for a,b in (('xh','ʤ'),('sh','ʃ'),('zh','ʒ'),('th','θ'),('dh','ð'),('gj','ʤ'),('nj','ɲ'),('ll','l'),('rr','r'),('ç','ʧ'),('q','ʧ'),('c','ʦ'),('x','ʦ'),('ë','ə')): w=w.replace(a,b)
    return w
if __name__=='__main__':
    R2.TAB[M]=R2.train_table(T.MODEL[M]); R2.rates(); R2.LM[M]=R2.train_links(M,T.MODEL[M]); R2.RAW.clear(); f=R1.F[~R1.F.kind.isin(T.DROP)]; R2.RATE=f.assign(l=(f.kind!='native')*1.).groupby(['con','Language_ID']).l.mean().unstack(); R2.LG.clear()
    P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wd=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Wd=Wd[(Wd.Language_ID=='Romanian')&Wd.Segments.notna()].copy(); Wd['con']=Wd.Parameter_ID.map(P.Concepticon_ID); Wd['mean']=Wd.Parameter_ID.map(P.Name); Wd=Wd.dropna(subset=['con']); Wd['Form']=[''.join(D.segs(s)) for s in Wd.Segments]
    B=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str); B=B[(B.Source_relation=='immediate')&B.Target_Form_ID.isin(Wd.ID)]; src=B.groupby('Target_Form_ID').Source_languoid.apply(set).to_dict(); rows=[]; sizes={}
    for name,labs in LISTS.items():
        x=Wd[[bool(src.get(i,set())&set(labs)) for i in Wd.ID]].drop_duplicates('Form'); sizes[name]=len(x); rows.append(x[['con','mean','Form']].assign(l=name))
    pool=Wd[Wd.Borrowed.fillna('').str.startswith('5')].drop_duplicates('Form'); print('words per list',sizes,'| pool',len(pool),flush=True)
    I=pd.read_csv(_ids+'forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); Lg=pd.read_csv(_ids+'languages.csv',dtype=str).set_index('ID').Name; Pi=pd.read_csv(_ids+'parameters.csv',dtype=str).set_index('ID'); I=I[I.Language_ID.map(Lg)=='Albanian (Tosk variety)'].copy(); I['con']=I.Parameter_ID.map(Pi.Concepticon_ID); I['mean']=I.Parameter_ID.map(Pi.Name); I=I.dropna(subset=['con']); I['Form']=I.Form.map(alb); rows.append(I[['con','mean','Form']].assign(l='Albanian')); print('Albanian words',len(I),'| e.g.',' '.join(I.Form.head(12)),flush=True)
    r=np.random.default_rng(58); NULL={}
    for name in LISTS:
        NULL[name]=[f'{name}#{i}' for i in range(N)]
        for q in NULL[name]: rows.append(pool.iloc[r.choice(len(pool),sizes[name],replace=False)][['con','mean','Form']].assign(l=q))
    W=pd.concat(rows,ignore_index=True)[['l','con','mean','Form']]; cons=sorted(set(W.con)); add=[W]; need=[]
    for d in range(5):
        keep=set(r.choice(cons,int(.8*len(cons)),replace=False)); x=W[W.con.isin(keep)]; add.append(x.assign(l=x.l+f'@{d}')); need+=[(M,)+tuple(sorted((a+f'@{d}',f'Albanian@{d}'))) for n_ in LISTS for a in [n_]+NULL[n_]]
    C.F=pd.concat(add,ignore_index=True); R2.LG.clear()
    for l in sorted(set(C.F.l)): T.FA[l]='Albanian' if l.startswith('Albanian') else 'Romanian'; C.lang(l)
    print(len(need),'pair scores',flush=True)
    with mp.get_context('fork').Pool(2) as q: Z=dict(zip(need,q.imap(T.pair,need,chunksize=4)))
    ev=lambda a: float(np.median([Z[(M,)+tuple(sorted((a+f'@{d}',f'Albanian@{d}')))] for d in range(5)])); out=[]
    for name in LISTS:
        e=ev(name); nl=np.array([ev(q) for q in NULL[name]]); out.append(dict(list=name,words=sizes[name],evidence=round(e,2),random_median=round(float(np.median(nl)),2),random_highest=round(float(nl.max()),2),random_at_or_above=int((nl>=e).sum()),supported=bool(e>nl.max()),expected='' if EXPECT[name] is None else EXPECT[name]))
    R=pd.DataFrame(out); R.to_csv(_o+'_tests.csv',index=False); print(R.to_string())
    R2.LEAVE=[]; one=lambda l:np.ones(len(C.lang(l)['L']),bool)
    for name in LISTS:
        L=[]
        for p,po in Q.post([R2.Pair(M,name,'Albanian',one(name),one('Albanian'),7,0)])[0]:
            for (i,j),v in zip(p.links,po):
                if v>=.5: X,Y=C.lang(p.a),C.lang(p.b); x,y=X['Form'][p.ia[i]],Y['Form'][p.ib[j]]; L.append(((x,y) if p.a==name else (y,x))+(X['mean'][p.ia[i]],round(float(v),2)))
        print(name,'links:','; '.join(f'{a}~{b} ({m}) {v}' for a,b,m,v in sorted(set(L),key=lambda x:-x[3])[:40]))
