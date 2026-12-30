"""Does a retroflex term help tell Dravidian loans from other Sanskrit words? (issue #39, second step) FROZEN and committed before running.
run_features.py found that retroflex consonants agree in 78 percent of linked Dravidian loans against 51 percent by chance. This run asks whether using
that makes the scorer better at a task with a known answer.
  positives  Old Indo-Aryan words that Turner derives from Dravidian          negatives  2,000 other Old Indo-Aryan entries drawn at random (seed 56)
  score      for each word, over the Tamil words of the same meaning (one meaning per word): the best of
               base:  likeness under the learned sound table (alignment score over the smaller self-score), as in run_blind4.py
               new:   likeness + w if both words have a retroflex consonant or neither has, likeness - w otherwise
  w          chosen from 0, .02, .05, .1, .15, .2, .3 as the value with the best area under the curve on a random half of the words (seed 57)
  test       area under the curve, positives against negatives, on the other half: new minus base, with a 95 percent interval from 2,000 resamples
RULE fixed now: the term helps if the difference on the test half is above 0 and its interval lies above 0.
python run_features2.py <ids cldf folder> <out prefix> <south asia data folder> x"""
import sys,re
import run_features as RF
from run_features import RS,T,R2,S2,SA,M,cd,ok,wide,EXT,feats
import csv,collections,numpy as np,pandas as pd
from scipy.stats import mannwhitneyu
auc=lambda a,b: mannwhitneyu(a,b,alternative='greater').statistic/(len(a)*len(b))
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
    r=np.random.default_rng(56); neg={k:rest[k] for k in r.choice(sorted(set(rest)-set(pos)),2000,replace=False)}; enc=lambda w: np.array(tuple(cd(w))[:16],np.int64); self_=lambda c: S2.score(c,c,P_,g_,.6); rows=[]
    for lab,d in (('pos',pos),('neg',neg)):
        for w,con in sorted(d.items()):
            cs=sorted(tam.get(con,()))
            if not cs: continue
            a=enc(w); sa=self_(a); Ra=feats(w,True)[0]; lk=[]; ag=[]
            for t in cs: b=enc(t); lk.append(S2.score(a,b,P_,g_,.6)/max(min(sa,self_(b)),1e-6)); ag.append(1. if feats(t,False)[0]==Ra else -1.)
            rows.append((lab,w,np.array(lk),np.array(ag)))
    print('words with a Tamil word of the same meaning: positives',sum(x[0]=='pos' for x in rows),'negatives',sum(x[0]=='neg' for x in rows),flush=True)
    r=np.random.default_rng(57); half=r.random(len(rows))<.5; lab=np.array([x[0]=='pos' for x in rows]); sc=lambda w: np.array([(x[2]+w*x[3]).max() for x in rows]); WS=[0,.02,.05,.1,.15,.2,.3]; tr={w:auc(sc(w)[half&lab],sc(w)[half&~lab]) for w in WS}; wb=max(WS,key=lambda w:tr[w]); print('training half, area by w:',{w:round(v,4) for w,v in tr.items()},'| chosen w',wb)
    s0,s1=sc(0),sc(wb); te=~half; p=np.flatnonzero(te&lab); n=np.flatnonzero(te&~lab); d=auc(s1[p],s1[n])-auc(s0[p],s0[n]); bs=[]
    for _ in range(2000): pp=r.choice(p,len(p)); nn=r.choice(n,len(n)); bs.append(auc(s1[pp],s1[nn])-auc(s0[pp],s0[nn]))
    res=dict(test_positives=len(p),test_negatives=len(n),area_base=round(float(auc(s0[p],s0[n])),4),area_with_term=round(float(auc(s1[p],s1[n])),4),difference=round(float(d),4),low=round(float(np.percentile(bs,2.5)),4),high=round(float(np.percentile(bs,97.5)),4),w=wb); res['helps']=bool(d>0 and res['low']>0); pd.DataFrame([res]).to_csv(out+'_test.csv',index=False); print(res)
