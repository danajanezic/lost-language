"""Step 6: rank words by how often their MEANING is borrowed in modern languages (meaning.py), alone and with sounds.
Settings (3 senses, lambda 1) were chosen on the modern survey only. No native list is used: the third of words with the least borrowed
meanings stands in for 'native' when sounds are learned."""
import os,sys,json; os.environ['OMP_NUM_THREADS']='1'
from paths import EXT
import ancient, meaning as Q, wordlists as WL, lostlang2 as L, lostlang3 as M, numpy as np, pandas as pd
from sklearn.metrics import roc_auc_score as AUC
WL.VOW=set('aeiu'); model=Q.Model(Q.survey()[0],1,3)
G={}
for f in ('gloss-akk-x-stdbab','gloss-akk','gloss-akk-x-neoass'):
    for x in json.load(open(f'{EXT}oracc/{f}.json'))['entries']:
        if x['pos']=='N': a=x['cf']; G.setdefault(a[:-1] if a.endswith('um') else a,x['gw'])
A=ancient.akkadian(); S,info=ancient.sumerian(); J={x['cf']:x for x in json.load(open(EXT+'epsd2_src.json')) if x['pos']=='N'}
gl=lambda x: (x['senses'][0].rsplit('(',1)[0] if x['senses'] else x['gw'])
akk=pd.DataFrame([(w,s,G[w],int(k=='Sumerian')) for k in A for w,s in A[k] if w in G],columns=['word','s','gloss','loan'])      # one gloss source for both kinds
sux=pd.DataFrame([(w,s,gl(info[w]),0,info[w]['freq']) for w,s in S['native']]+[(w,s,gl(J[w+'um']),1,J[w+'um']['freq']) for w,s in S['Akkadian']],columns=['word','s','gloss','loan','freq'])
rank=lambda v: pd.Series(v).rank(pct=True).values
def study(D,name,seed=0):
    D=D.copy(); D['head']=D.gloss.map(Q.head); D['meaning']=model.predict(D['head']); n=len(D); D=D[D.meaning.notna()&~D.s.map(lambda s: len(s)>=4 and len(s)%2==0 and s[:len(s)//2]==s[len(s)//2:])].reset_index(drop=True)
    low=(D.meaning<=D.meaning.quantile(1/3)).values; r=np.random.default_rng(seed); tr=np.flatnonzero(low); tr=tr[r.permutation(len(tr))[:1200]]; (a,b),nc,nv=WL.ints(D.s[tr].tolist(),D.s.tolist()); sp=L.Space(nc,nv); Tn,Gn=sp.enc(a); T,G_=sp.enc(b); od=np.full(len(D),np.nan); up=np.flatnonzero(~low); up=up[r.permutation(len(up))]
    for part in np.array_split(up,max(1,round(len(up)/800))):       # search in blocks of about 800 words
        _,zs=M.search(sp,Tn,Gn,T[part],G_[part],True,seed,1); z=zs[1]
        if z.max(): od[part]=M.odds(a,[b[i] for i in part],M.donors(z),z,nc,nv,seed)[0].max(1)
    D['sound']=od; D['searched']=~low; U=D[D.searched&D.sound.notna()].copy(); U['both']=rank(U.meaning)+rank(U.sound); y,yu=D.loan,U.loan
    top=lambda X,c,k: X.sort_values(c,ascending=False).loan.head(k).mean(); rng=np.random.default_rng(1); bs=[AUC(y.values[i],D.meaning.values[i]) for i in (rng.integers(0,len(D),len(D)) for _ in range(500))]
    print(f"\n{name}: {n} words, {len(D)} with a usable meaning, {int(y.sum())} known loans ({y.mean():.1%}); loans among the stand-in native third: {D.loan[low].mean():.1%}")
    print(f"  meaning, all words: ranking {AUC(y,D.meaning):.3f} (95% range {np.quantile(bs,.025):.2f}-{np.quantile(bs,.975):.2f}); real loans in top 50 {top(D,'meaning',50):.0%}, top 200 {top(D,'meaning',200):.0%}")
    print(f"  searched two thirds ({len(U)} words, {yu.mean():.1%} loans): meaning {AUC(yu,U.meaning):.3f}, sound {AUC(yu,U.sound):.3f}, both {AUC(yu,U.both):.3f}; top 50: meaning {top(U,'meaning',50):.0%}, sound {top(U,'sound',50):.0%}, both {top(U,'both',50):.0%}")
    return D,U
if __name__=='__main__':
    d,u=study(akk,'Akkadian (Sumerian loans hidden)'); d.drop(columns='s').to_csv('step6_akkadian_meaning.csv',index=False)
    print('  highest meanings:',d.sort_values('meaning',ascending=False)[['word','gloss','loan']].head(12).values.tolist())
    sx=sux[sux.freq>=5]; d2,u2=study(sx,'Sumerian (Akkadian words planted)'); d2.drop(columns='s').to_csv('step6_sumerian_planted.csv',index=False)
    d3,u3=study(sx[sx.loan==0],'Sumerian alone') if False else (None,None)
    C='engar udul sipad šuhudak nukarib muhaldim simug tibira nagar bahar ušbar ašgab adgub šidim azlag damgar apin absin nimbar sulumb ulušin'.split()
    e=sx.copy(); e['head']=e.gloss.map(Q.head); e['meaning']=model.predict(e['head']); e=e[e.meaning.notna()]; e['pct']=e.meaning.rank(pct=True); t=pd.DataFrame([(w,)+tuple(q) for w in C for q in [e[(e.word==w)|(e.word+'um'==w)][['gloss','head','meaning','pct']].values.tolist()] for q in q[:1]],columns=['word','gloss','head','meaning','pct']); print('\nproposed pre-Sumerian words, by meaning:\n',t.round(2).to_string()); print('average percentile',round(t.pct.mean(),2)); t.to_csv('step6_proposed_words.csv',index=False)
