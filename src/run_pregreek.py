"""A new target: the Pre-Greek substrate. FROZEN before running. Pair score and model 'free' of run_standins.py; mixed stand-in rule of run_robust3.py.
Pre-Greek is a lost language (or several) that left hundreds of words in Ancient Greek. Section 7 looked at Greek alone. Here the question is the project's
own: do those words share a source with words of other, unrelated old languages of the region?
Lists
  GreekPre  Ancient Greek words of the IDS survey whose Wiktionary entry derives them from a Pre-Greek substrate (tags largely after Beekes), and that carry
            no tag as inherited or Semitic. Matching of the two sources is by sound, so a word whose sounds also match an inherited word is left out.
  GreekInh  a baseline: for each draw, a sample of Greek words tagged only as inherited, with the same number of words per chapter of the survey as GreekPre
  partners  Hittite, Sumerian, Akkadian, Elamite: written before or outside Greek influence. Aramaic and Latin are left out because they borrowed from Greek.
Rule: 30 stand-ins (15 from Siberia and Southeast Asia, 15 from the Americas and Oceania), each cut down to the meanings of the Greek list it is compared
with; five draws of 80 percent of the meanings. A Greek list is supported if no stand-in fits the partners as well; it counts if so in at least four draws.
Two sets of partners: the three that are not Indo-European (Sumerian, Akkadian, Elamite), and Hittite alone.
CHECK (known answer) GreekInh with Hittite is supported: Greek and Hittite are related, so inherited words must fit.
QUESTIONS 1 is GreekPre supported by the three non-Indo-European partners, where GreekInh is not?  2 is GreekPre supported by Hittite?
A yes at 1 would be a lead that Pre-Greek words belong to a wider Near Eastern layer; it would not show which way the words travelled.
python run_pregreek.py <ids cldf folder> <out prefix> <sets of run_confirm4> <sets of run_ancient> <south asia data folder>"""
import sys,unicodedata,collections; _sa=sys.argv[5]; _ids=sys.argv[1]
import run_standins as T
from run_standins import Q,C,R2,R1,A
import greek as G, shared2 as S2, southasia as SA
import itertools,numpy as np,pandas as pd,multiprocessing as mp
from paths import EXT
FA=T.FA; M='free'; PART=['Hittite','Sumerian','Akkadian','Elamite']; NONIE=['Sumerian','Akkadian','Elamite']; FA.update({'GreekPre':'Indo-European','GreekInh':'Indo-European','Akkadian':'Semitic','Ancient Greek':'Indo-European'})
def ids_key(f):
    f=unicodedata.normalize('NFD',str(f).lower()); f=''.join(c for c in f if not unicodedata.combining(c)).replace("'",'').replace('ph','pʰ').replace('th','tʰ').replace('kh','kʰ').replace('ē','ɛ').replace('ō','ɔ').replace('x','ks').replace('g','ɡ')
    return tuple(S2.code(list(f.split(',')[0].strip())))
def tags():
    cats={'pre':['derived from a Pre-Greek substrate','borrowed from a Pre-Greek substrate'],'inh':['inherited from Proto-Indo-European','inherited from Proto-Hellenic'],'sem':['borrowed from Semitic languages','borrowed from Phoenician','borrowed from Akkadian','borrowed from Aramaic','borrowed from Hebrew']}; t=collections.defaultdict(set)
    for k,cs in cats.items():
        for c in cs:
            for w in sorted(G.S.get(G.P+c,[])):
                s=G.sounds(w,stem=False)
                if s: t[tuple(S2.code(s))].add(k)
    return t
if __name__=='__main__':
    out=T._out; R2.TAB[M]=R2.train_table(T.MODEL[M]); R2.rates(); R2.LM[M]=R2.train_links(M,T.MODEL[M]); R2.RAW.clear()
    f=R1.F[~R1.F.kind.isin(T.DROP)]; R2.RATE=f.assign(l=(f.kind!='native')*1.).groupby(['con','Language_ID']).l.mean().unstack(); R2.LG.clear(); F=T.words()[['l','con','mean','Form']]; C.F=F
    P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str); modern=set(P[P.Semantic_field.str.contains('Modern',na=False)].Concepticon_ID.dropna()); W,_=SA.load(_sa,modern); F=pd.concat([F,W[W.l=='Akkadian']],ignore_index=True)
    I=pd.read_csv(_ids+'forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); I['l']=I.Language_ID.map(C.LN); I=I[I.l=='Ancient Greek'].copy(); I['con']=I.Parameter_ID.map(C.P.Concepticon_ID); I['mean']=I.Parameter_ID.map(C.P.Name); I['chap']=I.Parameter_ID.str.split('-').str[0]; I=I[I.con.notna()&~I.con.isin(modern)]
    tg=tags(); I['tag']=[frozenset(tg.get(ids_key(x),())) for x in I.Form]; pre=I[I.tag==frozenset({'pre'})].drop_duplicates(['Form','con']); inh=I[I.tag==frozenset({'inh'})].drop_duplicates(['Form','con']); print('GreekPre',len(pre),'words',pre.con.nunique(),'meanings; inherited pool',len(inh),flush=True); print('sample:',', '.join(pre.Form.head(30)))
    fam={FA[x] for x in PART}|{'Indo-European'}; r=np.random.default_rng(1717); ar=lambda *a:[l for l in sorted(T.AREA) if T.AREA[l] in a and FA[l] not in fam and l in set(F.l)]
    n1=[str(x) for x in r.permutation(ar('Siberia','SE Asia'))]; n2=[str(x) for x in r.permutation(ar('N America','S America','Oceania'))]; SP=n1[:15]+n2[:15]; print('stand-ins',len(SP),flush=True); cons=sorted(set(pre.con)|set(inh.con)); add=[]; need=[]; J=[]; want=pre.chap.value_counts().sort_index()
    for d in range(5):
        keep=set(r.choice(cons,int(.8*len(cons)),replace=False)); smp=pd.concat([inh[inh.chap==c].iloc[r.permutation((inh.chap==c).sum())[:n]] for c,n in want.items()])
        for name,src in (('GreekPre',pre),('GreekInh',smp)):
            x=src[src.con.isin(keep)]; cs=set(x.con); n=f'{name}@{d}'; add.append(x[['con','mean','Form']].assign(l=n)); FA[n]='Indo-European'
            for s in SP: y=F[(F.l==s)&F.con.isin(cs)]; add.append(y.assign(l=f'{s}@{name}{d}')); FA[f'{s}@{name}{d}']=FA[s]
            for p in PART: need+=[(M,)+tuple(sorted((n,f'{p}@{d}')))]+[(M,)+tuple(sorted((f'{s}@{name}{d}',f'{p}@{d}'))) for s in SP]
        for p in PART: y=F[(F.l==p)&F.con.isin(keep)]; add.append(y.assign(l=f'{p}@{d}')); FA[f'{p}@{d}']=FA[p]
    C.F=pd.concat(add,ignore_index=True)[['l','con','mean','Form']]; need=sorted(set(need))
    for l in sorted(set(C.F.l)): C.lang(l)
    print(len(need),'pairs',flush=True)
    with mp.get_context('fork').Pool(2) as q: Z=dict(zip(need,q.imap(T.pair,need,chunksize=8)))
    z=lambda x,y:Z.get((M,)+tuple(sorted((x,y))),0.); rows=[]
    for d in range(5):
        for name in ('GreekPre','GreekInh'):
            for label,ps in (('non-Indo-European three',NONIE),('Hittite',['Hittite'])):
                me=sum(z(f'{name}@{d}',f'{p}@{d}') for p in ps); st=max(sum(z(f'{s}@{name}{d}',f'{p}@{d}') for p in ps) for s in SP); rows.append(dict(draw=d,greek_list=name,partners=label,evidence=round(me,2),best_standin=round(st,2),supported=bool(me>st),each=' '.join(f'{p[:4]}:{z(f"{name}@{d}",f"{p}@{d}"):.1f}' for p in ps)))
    R=pd.DataFrame(rows); R.to_csv(out+'_draws.csv',index=False); print(R.groupby(['greek_list','partners'],sort=False).agg(draws_supported=('supported','sum'),evidence=('evidence','median'),best_standin=('best_standin','median')).to_string()); print(R.to_string())
    def lk(pair):
        R2.LEAVE=[]; one=lambda l:np.ones(len(C.lang(l)['L']),bool); o=[]
        for p,po in Q.post([R2.Pair(M,pair[0],pair[1],one(pair[0]),one(pair[1]),7,0)])[0]:
            for (i,j),v in zip(p.links,po): X,Y=C.lang(p.a),C.lang(p.b); o.append((p.a,X['Form'][p.ia[i]],p.b,Y['Form'][p.ib[j]],X['mean'][p.ia[i]],float(v)))
        return o
    for p in PART:
        v=sorted(lk((f'GreekPre@0',f'{p}@0')),key=lambda x:-x[5])[:12]; print(p,'|','; '.join(f'{a[1]}~{a[3]}={a[4]} {a[5]:.2f}' for a in v))
