"""Follow-up to run_medit.py, written after its result was seen; rule, model and lists unchanged. FROZEN before running.
The first run cannot tell a word that Latin and Greek each took from a lost language from a word that Latin simply took from Greek. Lewis & Short marks
the Latin words it regards as Greek loans. Wigman's words with a Greek counterpart are split by that mark:
  LatSubGrLoan  marked as a Greek loan by Lewis & Short (any entry of that spelling)      LatSubGrOwn  not marked
QUESTION 1 does LatSubGrOwn with GreekNon still pass? (LatSubGrLoan with GreekNon is expected to pass.)
QUESTION 2 (to identify more) LatMain = every other Latin noun that Lewis & Short does not mark as Greek. Which of them link to a GreekNon word with the
same meaning at .7 or more? These are candidates for a specialist to judge, not findings: Lewis & Short misses many Greek loans.
python run_medit2.py <ids cldf folder> <out prefix> <south asia data folder> <perseus pdllex folder>"""
import sys
import run_medit as MD
from run_medit import RS,T,Q,C,R2,R1,S2,SA,M,FA,cd,ok,wide,EXT,K,G,GR,NO,tagged,_p
import numpy as np,pandas as pd,multiprocessing as mp
PR=[('LatSubGrOwn','GreekNon'),('LatSubGrLoan','GreekNon'),('LatMain','GreekNon')]
if __name__=='__main__':
    _a=RS._a; out=_a[1]; Q.TAB=M; R2.TAB[M]=R2.train_table(T.MODEL[M]); R2.rates(); R2.LM[M]=R2.train_links(M,T.MODEL[M]); R2.RAW.clear(); f=R1.F[~R1.F.kind.isin(T.DROP)]; R2.RATE=f.assign(l=(f.kind!='native')*1.).groupby(['con','Language_ID']).l.mean().unstack(); R2.LG.clear()
    P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str); modern=set(P[P.Semantic_field.str.contains('Modern',na=False)].Concepticon_ID.dropna()); F=T.words(); C.F=F; Mg,g=SA.glosses(); rows=[]
    non,inh,sem=tagged(); rows+=[('GreekNon',c,n,s) for let,s,gl in K.greek(_p,lambda w:G.sounds(w,stem=True)) if let in non for c,n in wide(Mg,g,gl)]
    La=K.latin(_p); loan={k for k,t,noun,s,gl in La if t=='greek'}; back={}
    for k,t,noun,s,gl in La:
        if k in GR: rows+=[('LatSubGrLoan' if k in loan else 'LatSubGrOwn',c,n,s) for c,n in wide(Mg,g,gl)]
        elif k not in NO and k not in loan and t=='main' and noun: rows+=[('LatMain',c,n,s) for c,n in wide(Mg,g,gl)]; back.setdefault(C.clean(s),k)
    print('with a Greek counterpart: marked as Greek loan',sorted(set(GR)&loan),'| not marked',sorted(set(GR)-loan),flush=True)
    W=pd.DataFrame(rows,columns=['l','con','mean','Form']); W=W[~W.con.isin(modern)]; W['c']=[tuple(cd(x)) for x in W.Form]; W=W[[ok(c) for c in W.c]].drop_duplicates(['l','con','c']).reset_index(drop=True)
    LISTS=sorted(set(W.l)); FA.update({l:('Latin' if l.startswith('Lat') else 'Greek') for l in LISTS})
    rr=np.random.default_rng(2); base=W.iloc[rr.permutation(len(W))].groupby(['l','con']).head(6)[['l','con','mean','Form']]
    nf=base.assign(f=base.l.map(FA)).groupby('con').f.nunique(); base=base[base.con.isin(nf[nf>=2].index)]; print(base.groupby('l').agg(words=('Form','nunique'),rows=('con','size'),meanings=('con','nunique')).to_string(),flush=True)
    sh=lambda x,y:len(set(base.con[base.l==x])&set(base.con[base.l==y])); r=np.random.default_rng(35); cons=sorted(set(base.con)); add=[base]; need=[]
    for d in range(5):
        keep=set(r.choice(cons,int(.8*len(cons)),replace=False)); x=base[base.con.isin(keep)]; add.append(x.assign(l=x.l+f'@{d}')); need+=[(M,)+tuple(sorted((a+f'@{d}',b+f'@{d}'))) for a,b in PR]
        for l in LISTS: FA[l+f'@{d}']=FA[l]
    C.F=pd.concat(add,ignore_index=True); R2.LG.clear()
    for l in sorted(set(C.F.l)): C.lang(l)
    def lk(pair):
        R2.LEAVE=[]; one=lambda l:np.ones(len(C.lang(l)['L']),bool); o=[]
        for p,po in Q.post([R2.Pair(M,pair[0],pair[1],one(pair[0]),one(pair[1]),7,0)])[0]:
            for (i,j),v in zip(p.links,po): X,Y=C.lang(p.a),C.lang(p.b); o.append((p.a,X['Form'][p.ia[i]],p.b,Y['Form'][p.ib[j]],X['mean'][p.ia[i]],float(v)))
        return o
    with mp.get_context('fork').Pool(2) as q: Z=dict(zip(need,q.imap(T.pair,need,chunksize=1))); L=[x for v in q.map(lk,PR,chunksize=1) for x in v]
    rows=[]
    for a,b in PR: v=[Z[(M,)+tuple(sorted((a+f'@{d}',b+f'@{d}')))] for d in range(5)]; rows.append(dict(a=a,b=b,shared_meanings=sh(a,b),median=round(float(np.median(v)),2),draws_passed=int(sum(x>8.1 for x in v)),passed=sum(x>8.1 for x in v)>=4,each=' '.join(f'{x:.1f}' for x in v)))
    R=pd.DataFrame(rows); R.to_csv(out+'_pairs.csv',index=False); print(R.to_string()); d=pd.DataFrame(L,columns=['a','word_a','b','word_b','meaning','prob']).sort_values('prob',ascending=False)
    for (a,b),v in d.groupby(['a','b'],sort=False):
        lat=lambda x: x.word_a if x.a.startswith('Lat') else x.word_b; gr=lambda x: x.word_b if x.a.startswith('Lat') else x.word_a; v=v.assign(lat=[back.get(lat(x),lat(x)) for x in v.itertuples()],gr=[gr(x) for x in v.itertuples()]).drop_duplicates(['lat','gr'])
        print(a,b,'word pairs linked at .5 or more:',int((v.prob>=.5).sum()),'at .7:',int((v.prob>=.7).sum()),'|','; '.join(f'{x.lat}~{x.gr}={x.meaning} {x.prob:.2f}' for x in v.head(90).itertuples()))
