"""Fourth confirmation. Two changes, FROZEN before running, both answering a known problem:
 * eight languages: a shared source is reported only if the pooled evidence is above 9.7 (as before) AND at least half of the languages have their own
   evidence above 14.7 (the same level as in run_confirm4.py). Before, a few pairs could carry the set: 2 of 12 far-apart sets passed.
 * meaning scores ('how often is this meaning borrowed') no longer count Spanish, Russian or Arabic loans (issue #6). This is the primary version;
   the earlier scores are run beside it, and a version with no meaning scores at all.
GOALS, written before running: few-loan sets of eight found in 80 percent or more; far-apart sets of eight 10 percent or fewer; the new sets of three from
run_confirm4.py keep their goals (every language supported in 80 percent of eligible sets, 10 percent or fewer in controls); top 20 for the 31 eligible
unused languages 15 or more. Sets of eight are new draws: none was used in run_confirm4.py, though single languages recur.
python run_confirm5.py <ids cldf folder> <out prefix> <sets file of run_confirm4>"""
import os,sys,itertools,collections; os.environ['OMP_NUM_THREADS']='1'
_ids,_out,_prev=sys.argv[1:4]; sys.argv=['x',_ids,_out]
import numpy as np,pandas as pd,multiprocessing as mp
import run_confirm4 as Q, run_confirm as C, run_shared2 as R2, run_shared as R1, support as SU, known as K
TARGET=['Spanish','Russian','Arabic']; RATES={}
def prior(clean):
    f=R1.F[~R1.F.kind.isin(TARGET)] if clean else R1.F; return f.assign(l=(f.kind!='native')*1.).groupby(['con','Language_ID']).l.mean().unstack()
def test(a):
    part,sph,ls,sd=a; o=[]
    for how in ('clean','earlier','none'):
        R2.RATE=RATES['earlier' if how=='none' else how]; R2.LEAVE=list(ls); one=lambda l:np.ones(len(C.lang(l)['L']),bool); pr=[R2.Pair(Q.TAB,x,y,one(x),one(y),sd,Q.NP) for x,y in itertools.combinations(ls,2) if Q.FAMI[x]!=Q.FAMI[y]]
        if how=='none':
            for p in pr: p.bor=np.zeros(len(p.bor)); p.null=[(x,np.zeros(len(b))) for x,b in p.null]
        z,_,zl=SU.evidence(Q.TAB,pr,Q.NP); o.append(dict(part=part,sphere=sph,langs='+'.join(ls),k=len(ls),meaning_scores=how,z=z,weakest_language=min(zl.values()),supported=sum(v>Q.LS for v in zl.values())))
    R2.RAW.clear(); return o
def rank(a):
    o=[]; keep=R2.RAW.clear
    for how in ('clean','earlier'): R2.RATE=RATES[how]; o+=[(how,)+r for r in Q.rank(a)]
    return o
if __name__=='__main__':
    RATES.update(clean=prior(True),earlier=prior(False)); R2.TAB[Q.TAB]=R2.train_table(Q.TRAIN); R2.rates(); R2.LM[Q.TAB]=R2.train_links(Q.TAB,Q.TRAIN); R2.RAW.clear(); R2.LG.clear(); Q.reload_forms()
    DC=K.Dictionaries(_ids); cS=Q.counts(DC,{**C.SPAN,**Q.S2},'Spanish'); cR=Q.counts(DC,Q.RU2,'Russian'); P=pd.read_csv(_prev); used=set(P.langs)
    assert set(C.lang('Hausa')['Form'])<=set(C.F[C.F.l=='Hausa'].Form.map(C.clean)),'Hausa must come from the new database'
    low={l:f for l,f in {**C.SPAN,**Q.S2}.items() if 5<=cS[l]<=25}; J=[('eight','few loans',c,i) for i,c in enumerate(Q.pick(low,8,20,116,lambda c:'+'.join(c) not in used))]; r=np.random.default_rng(117); far=set()
    while len(far)<40:
        c={str(r.choice([l for l in sorted(Q.SEA) if Q.SEA[l]==f])) for f in ('Austroasiatic','Tai-Kadai')}|{str(r.choice(sorted(C.OCEA))),str(r.choice(Q.ND)),str(r.choice(sorted(Q.S2)))}|{str(x) for x in r.choice(sorted(C.NAMER),3,replace=False)}; c=tuple(sorted(c))
        if '+'.join(c) not in used: far.add(c)
    J+=[('eight','far apart',c,i) for i,c in enumerate(sorted(far))]; n=P[P.part=='new']; J+=[('new',s,tuple(l.split('+')),i) for i,(s,l) in enumerate(zip(n.sphere,n.langs))]
    V=[]
    for sph,new,old in (('Spanish',Q.S2,{}),('Russian',Q.RU2,C.RUSS)):       # same draws as in run_confirm4.py
        al={**old,**new}
        for q,h in enumerate(sorted(new)):
            f=[l for l in sorted(al) if al[l]!=new[h]]; s=np.random.default_rng([q,909])
            c=tuple(sorted(f[i] for i in s.permutation(len(f))[:8]))
            if (cS if sph=='Spanish' else cR)[h]>=10: V.append((sph,h,c,q))
    for l in {l for j in J for l in j[2]}|{l for v in V for l in v[2]+(v[1],)}: C.lang(l)
    print(len(J),'sets',len(V),'rankings',flush=True)
    with mp.get_context('fork').Pool(2) as p:
        o=[]
        for q,v in enumerate(p.imap(test,J)):
            o+=v
            if q%5==4: pd.DataFrame(o).to_csv(_out+'_sets.csv',index=False)
        R=pd.DataFrame(o); R['found_pooled']=R.z>np.where(R.k>3,Q.L8,Q.L3); R['found']=R.found_pooled&np.where(R.k>3,R.supported>=R.k/2,R.weakest_language>Q.LS); cnt={'Spanish':cS,'Russian':cR}; R['least_donor_like']=[min(cnt[s].get(l,0) for l in ls.split('+')) if s in cnt else -1 for s,ls in zip(R.sphere,R.langs)]; R.to_csv(_out+'_sets.csv',index=False)
        print(R.groupby(['meaning_scores','part','sphere'],sort=False).agg(sets=('z','size'),pooled=('found_pooled','sum'),found=('found','sum'),zmed=('z','median'),supported=('supported','median')).round(1).to_string()); e=R[(R.part=='new')&(R.least_donor_like>=10)]; print('eligible',e.groupby(['meaning_scores','sphere']).found.agg(['sum','size']).to_string(),flush=True)
        o=[]
        for v in p.imap(rank,V): o+=v
    pd.DataFrame(o,columns=['meaning_scores','sphere','held_out','langs','how','rank','word','meaning','score']).to_csv(_out+'_top20.csv',index=False)
