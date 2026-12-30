"""Retroflex consonants aligned position by position (issue #39, third step). FROZEN and committed before running.
run_features2.py added a yes-or-no retroflex term to the fit and gained nothing. Here the retroflex consonants ṭ ḍ ṇ ḷ (and Tamil ḻ) become sounds of
their own inside the alignment. Each starts as a copy of its plain partner (t d n l) in the learned table, with two changes:
  bonus b  added when a retroflex consonant is aligned with a retroflex consonant
  cost  c  taken off when a retroflex consonant is aligned with a plain t, d, n or l
Task, positives, negatives, likeness and the split into halves are those of run_features2.py (same seeds, so the same words).
b and c are chosen from 0, 0.5, 1, 1.5, 2 (25 pairs) as the pair with the best area under the curve on the training half; b = c = 0 is the base scorer.
RULE fixed now: the change helps if the area on the test half is above the base scorer's and the 95 percent interval of the difference (2,000
resamples) lies above 0.
python run_features3.py <ids cldf folder> <out prefix> <south asia data folder> x"""
import sys,re,unicodedata
import run_features as RF
from run_features import RS,T,R2,S2,SA,M,cd,ok,wide,EXT
import csv,collections,itertools,numpy as np,pandas as pd
from scipy.stats import mannwhitneyu
auc=lambda a,b: mannwhitneyu(a,b,alternative='greater').statistic/(len(a)*len(b)); K0=S2.K0; RET={'ṭ':('t',K0),'ḍ':('d',K0+1),'ṇ':('n',K0+2),'ḷ':('l',K0+3),'ḻ':('l',K0+3)}
def enc(w):
    o=[]
    for ch in unicodedata.normalize('NFC',w):
        c=[RET[ch][1]] if ch in RET else S2.code([ch])
        for x in c:
            if not o or o[-1]!=x: o.append(x)
    return np.array(o[:16],np.int64)
def table(P,g,b,c):
    n=K0+4; Q=np.zeros((n,n)); Q[:K0,:K0]=P; base=[S2.IX[x] for x in 'tdnl']; gg=np.concatenate([g,g[base]]); plain=set(base)
    for i,bi in enumerate(base):
        Q[K0+i,:K0]=P[bi,:]; Q[:K0,K0+i]=P[:,bi]
        for j,bj in enumerate(base): Q[K0+i,K0+j]=P[bi,bj]+b
        for q in plain: Q[K0+i,q]-=c; Q[q,K0+i]-=c
    return Q,gg
if __name__=='__main__':
    _a=RS._a; out=_a[1]; R2.TAB[M]=R2.train_table(T.MODEL[M]); P_,g_=R2.TAB[M][0],R2.TAB[M][1]; Pw=pd.read_csv(EXT+'wold/parameters.csv',dtype=str); modern=set(Pw[Pw.Semantic_field.str.contains('Modern',na=False)].Concepticon_ID.dropna()); Mg,g=SA.glosses(); pos={}; rest={}; tam=collections.defaultdict(set); csv.field_size_limit(10**9)
    for x in csv.DictReader(open(_a[2]+'jambu/forms_full.csv',encoding='utf8')):
        if not x['Gloss'] or x['Status']=='rejected': continue
        m=wide(Mg,g,x['Gloss'])[:1]
        if not m or m[0][0] in modern: continue
        fm=SA.indological(x['Form'])
        if not ok(tuple(cd(fm))): continue
        if x['Language_ID']=='Indo-Aryan':
            b_=re.search(r'\[(.*?)\]',re.sub('<.*?>','',x['Etymology']),flags=re.S); b_=b_.group(1) if b_ else ''; (pos if re.search(r'←\s*Drav|Dravid',b_) else rest).setdefault(fm,m[0][0])
        elif x['Language_ID']=='Tamil': tam[m[0][0]].add(fm)
    r=np.random.default_rng(56); neg={k:rest[k] for k in r.choice(sorted(set(rest)-set(pos)),2000,replace=False)}; items=[(lab,enc(w),[enc(t) for t in sorted(tam.get(con,()))]) for lab,d in (('pos',pos),('neg',neg)) for w,con in sorted(d.items()) if tam.get(con)]
    lab=np.array([x[0]=='pos' for x in items]); r=np.random.default_rng(57); half=r.random(len(items))<.5; print('positives',int(lab.sum()),'negatives',int((~lab).sum()),'| words with a retroflex sound of their own:',sum(bool((x[1]>=K0).any()) for x in items),flush=True)
    def scores(b,c):
        Q,gg=table(P_,g_,b,c); o=[]
        for _,a,cs in items: sa=S2.score(a,a,Q,gg,.6); o.append(max(S2.score(a,t,Q,gg,.6)/max(min(sa,S2.score(t,t,Q,gg,.6)),1e-6) for t in cs))
        return np.array(o)
    G=[0,.5,1,1.5,2]; tr={}
    for b,c in itertools.product(G,G): s=scores(b,c); tr[(b,c)]=auc(s[half&lab],s[half&~lab])
    bb=max(tr,key=tr.get); print('training half: base',round(tr[(0,0)],4),'| best',bb,round(tr[bb],4),'| all',{k:round(v,3) for k,v in tr.items()},flush=True)
    s0,s1=scores(0,0),scores(*bb); p=np.flatnonzero(~half&lab); n=np.flatnonzero(~half&~lab); d=auc(s1[p],s1[n])-auc(s0[p],s0[n]); bs=[]
    for _ in range(2000): pp=r.choice(p,len(p)); nn=r.choice(n,len(n)); bs.append(auc(s1[pp],s1[nn])-auc(s0[pp],s0[nn]))
    res=dict(bonus=bb[0],cost=bb[1],test_positives=len(p),test_negatives=len(n),area_base=round(float(auc(s0[p],s0[n])),4),area_new=round(float(auc(s1[p],s1[n])),4),difference=round(float(d),4),low=round(float(np.percentile(bs,2.5)),4),high=round(float(np.percentile(bs,97.5)),4)); res['helps']=bool(d>0 and res['low']>0); pd.DataFrame([res]).to_csv(out+'_test.csv',index=False); print(res)
