"""Section 27 again, answering issues #34 and #37. FROZEN and committed before running.
Changes from run_turner.py: every word is filed under ONE meaning (the first the matcher finds), so no word pair counts twice; a list is judged
against 40 random lists of as many Old Indo-Aryan entries from the same dictionary, scored the same way (median of five draws of 80 percent of the
meanings), supported if above all 40; and the catch-all "OIA-other" is split by what Turner's bracket says:
  OIA-Drav      derives the word from Dravidian (pattern as before)
  OIA-Munda     names Munda ("Mu." or "Munda") and not Dravidian
  OIA-nonAryan  says non-Aryan or non-Indo-, and names neither Munda nor Dravidian
The word "foreign" alone no longer counts, and "unknown origin" is only counted (issue #37 found two such entries). A bracket that names a source only
to doubt it still counts as naming it; that cannot be settled by pattern.
GOALS (checks of the scorer, not discoveries) OIA-Drav with Tamil is supported; OIA-Drav with Proto-Dravidian is supported
QUESTIONS OIA-Munda with Kharia, Santali, Tamil; OIA-nonAryan with Tamil, Kharia, Santali, Burushaski
python run_recheck_turner.py <ids cldf folder> <out prefix> <south asia data folder> x"""
import sys,re,json
import run_turner as RT
from run_turner import RS,T,Q,C,R2,R1,S2,SA,M,FA,cd,ok,wide,EXT,MN
import csv,collections,numpy as np,pandas as pd,multiprocessing as mp
N=40; TESTS=[('OIA-Drav','Tamil',True),('OIA-Drav','Proto-Dravidian',True),('OIA-Munda','Kharia',None),('OIA-Munda','Santali',None),('OIA-Munda','Tamil',None),('OIA-nonAryan','Tamil',None),('OIA-nonAryan','Kharia',None),('OIA-nonAryan','Santali',None),('OIA-nonAryan','Burushaski',None)]
if __name__=='__main__':
    _a=RS._a; out=_a[1]; Q.TAB=M; R2.TAB[M]=R2.train_table(T.MODEL[M]); R2.rates(); R2.LM[M]=R2.train_links(M,T.MODEL[M]); R2.RAW.clear(); f=R1.F[~R1.F.kind.isin(T.DROP)]; R2.RATE=f.assign(l=(f.kind!='native')*1.).groupby(['con','Language_ID']).l.mean().unstack(); R2.LG.clear()
    P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str); modern=set(P[P.Semantic_field.str.contains('Modern',na=False)].Concepticon_ID.dropna()); F=T.words(); C.F=F; SA.concepts=lambda Mg,g,gl: wide(Mg,g,gl)[:1]
    W,K=SA.load(_a[2],modern); W=W[W.l.isin(['Burushaski','Kharia','Santali'])]; Mg,g=SA.glosses(); rows=[]; ent=collections.defaultdict(dict); csv.field_size_limit(10**9); cnt=collections.Counter(); r=np.random.default_rng(49)
    for x in csv.DictReader(open(_a[2]+'jambu/forms_full.csv',encoding='utf8')):
        if not x['Gloss'] or x['Status']=='rejected': continue
        m=wide(Mg,g,x['Gloss'])[:1]
        if not m: continue
        fm=SA.indological(x['Form'])
        if x['Language_ID']=='Indo-Aryan':
            b_=re.search(r'\[(.*?)\]',re.sub('<.*?>','',x['Etymology']),flags=re.S); b_=b_.group(1) if b_ else ''; dr=bool(re.search(r'←\s*Drav|Dravid',b_)); mu=bool(re.search(r'\bMu\.|Munda',b_)); na=bool(re.search(r'non-?Aryan|non-?Indo',b_)); cnt['unknown origin']+=bool(re.search('unknown origin',b_))
            k_='OIA-Drav' if dr else 'OIA-Munda' if mu else 'OIA-nonAryan' if na else 'rest'; ent[k_][fm]=m[0]
        elif x['Language_ID']=='Tamil': rows.append(('Tamil',)+m[0]+(fm,))
        elif x['Language_ID']=='PDr': rows.append(('Proto-Dravidian',)+m[0]+(fm,))
    print({k:len(v) for k,v in ent.items()},'| brackets saying unknown origin:',cnt['unknown origin'],flush=True); pool=sorted(ent['rest']); NULL={}
    for name in ('OIA-Drav','OIA-Munda','OIA-nonAryan'):
        rows+=[(name,)+m+(fm,) for fm,m in sorted(ent[name].items())]; NULL[name]=[f'{name}#{i}' for i in range(N)]
        for q in NULL[name]: rows+=[(q,)+ent['rest'][fm]+(fm,) for fm in r.choice(pool,len(ent[name]),replace=False)]
    W=pd.concat([W,pd.DataFrame(rows,columns=['l','con','mean','Form'])],ignore_index=True); W=W[~W.con.isin(modern)]; W['c']=[tuple(cd(x)) for x in W.Form]; W=W[[ok(c) for c in W.c]].drop_duplicates(['l','con','c']).reset_index(drop=True)
    LISTS=sorted(set(W.l)); FA.update({l:('Indo-Aryan' if l.startswith('OIA') else 'Dravidian' if l in ('Tamil','Proto-Dravidian') else l) for l in LISTS})
    rr=np.random.default_rng(2); base=W.iloc[rr.permutation(len(W))].groupby(['l','con']).head(6)[['l','con','mean','Form']]; print(base[~base.l.str.contains('#')].groupby('l').agg(words=('Form','nunique'),meanings=('con','nunique')).to_string(),flush=True)
    PR=[(x,b) for a,b,_ in TESTS for x in [a]+NULL[a]]; r=np.random.default_rng(50); cons=sorted(set(base.con)); add=[]; need=[]
    for d in range(5):
        keep=set(r.choice(cons,int(.8*len(cons)),replace=False)); x=base[base.con.isin(keep)]; add.append(x.assign(l=x.l+f'@{d}')); need+=[(M,)+tuple(sorted((a+f'@{d}',b+f'@{d}'))) for a,b in PR]
        for l in LISTS: FA[l+f'@{d}']=FA[l]
    C.F=pd.concat(add,ignore_index=True); R2.LG.clear()
    for l in sorted(set(C.F.l)): C.lang(l)
    print(len(need),'pair scores',flush=True)
    with mp.get_context('fork').Pool(2) as q: Z=dict(zip(need,q.imap(T.pair,need,chunksize=4)))
    ev=lambda a,b: float(np.median([Z[(M,)+tuple(sorted((a+f'@{d}',b+f'@{d}')))] for d in range(5)])); rows=[]
    for a,b,exp in TESTS:
        e=ev(a,b); nl=np.array([ev(q,b) for q in NULL[a]]); rows.append(dict(list=a,partner=b,evidence=round(e,2),random_median=round(float(np.median(nl)),2),random_max=round(float(nl.max()),2),random_at_or_above=int((nl>=e).sum()),supported=bool(e>nl.max()),expected='' if exp is None else exp))
    R=pd.DataFrame(rows); R.to_csv(out+'_tests.csv',index=False); print(R.to_string())
