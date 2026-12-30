"""The lost-donor case, with a known answer. FROZEN and committed before running.
Section 58 passed where the partner was the donor itself. With a lost language the donor is gone, and the only witnesses are OTHER languages that
borrowed from it. Here that case is built from known material: two unrelated languages that both borrowed from the same donor, with the donor and all
its relatives withheld. The search gets the whole vocabulary of recipient A and the whole vocabulary of recipient B (both from the World Loanword
Database, as sounds) and nothing else: no source lists, no labels. It ranks A's words by their fit to B's word for the same meaning, exactly as in
run_blindpair.py (same score, same chance value). Only afterwards are A's labels laid over the ranking.
MAIN SET, fresh languages (none used in any earlier section), donor withheld = Spanish. Three pairs fixed now, each run in both directions = 6 runs:
  Yaqui and Otomi; Wichi and Mapudungun; Imbabura Quechua and Q'eqchi'
CHECKS for each run, the same as section 58:
  E1 target-labelled words rank higher than the rest: area under the curve at least .75 and one-sided rank test p below .01
  E2 the 20 top-ranked words hold more target-labelled words than their share predicts: one-sided binomial p below .01
GOAL: at least 5 of the 6 runs meet both checks.
HARDER SET, reported apart and not counted in the goal (older layers; these languages appeared in earlier sections, and Chinese loans were among the
model's training material): Swahili and Hausa (Arabic withheld); Vietnamese and Japanese (Chinese withheld), each in both directions.
python run_withheld.py <ids cldf folder> <out prefix> x x"""
import sys; _o=sys.argv[2]; _ids=sys.argv[1]
import run_standins as T
from run_standins import C,R2,R1
import re,collections,numpy as np,pandas as pd, realdata as D, shared2 as S2
from scipy.stats import mannwhitneyu
from paths import EXT
M='free'; KNOWN=['Latin','Italian','French','Old Church Slavonic','Bulgarian','Russian','Serbo-Croatian','Turkish','Azerbaijani','Ancient Greek','Modern Greek','Hungarian','German']
def alb(w):
    w=re.sub(r'\(.*?\)','',str(w).lower()).split(',')[0].split(';')[0].split('/')[0].strip()
    for a,b in (('xh','ʤ'),('sh','ʃ'),('zh','ʒ'),('th','θ'),('dh','ð'),('gj','ʤ'),('nj','ɲ'),('ll','l'),('rr','r'),('ç','ʧ'),('q','ʧ'),('c','ʦ'),('x','ʦ'),('ë','ə')): w=w.replace(a,b)
    return w
cd=lambda w: S2.code(list(C.clean(w))); okc=lambda c: len(c)>=2 and any(not S2.ISV[t] for t in c)
from scipy.stats import binomtest
MAIN=[('Yaqui','Otomi','Spanish'),('Otomi','Yaqui','Spanish'),('Wichi','Mapudungun','Spanish'),('Mapudungun','Wichi','Spanish'),('ImbaburaQuechua','Qeqchi','Spanish'),('Qeqchi','ImbaburaQuechua','Spanish')]
HARD=[('Swahili','Hausa','Arabic'),('Hausa','Swahili','Arabic'),('Vietnamese','Japanese','Chinese'),('Japanese','Vietnamese','Chinese')]
def words(lang,P,Wall,Ball):
    Wd=Wall[(Wall.Language_ID==lang)&Wall.Segments.notna()].copy(); Wd['con']=Wd.Parameter_ID.map(P.Concepticon_ID); Wd=Wd.dropna(subset=['con']); Wd['Form']=[''.join(D.segs(x)) for x in Wd.Segments]
    B=Ball[(Ball.Source_relation=='immediate')&Ball.Target_Form_ID.isin(Wd.ID)]; src=B.groupby('Target_Form_ID').Source_languoid.apply(lambda x:'+'.join(sorted(set(x)))).to_dict(); Wd['label']=[src.get(k,'') for k in Wd.ID]; Wd=Wd.drop_duplicates(['Form','con'])
    rc=[cd(f)[:16] for f in Wd.Form]; keep=[okc(k) for k in rc]; Wd=Wd[keep].reset_index(drop=True); rc=[k for k,q in zip(rc,keep) if q]; A=np.zeros((len(rc),16),np.int64); la=np.array([len(k) for k in rc])
    for n,k in enumerate(rc): A[n,:len(k)]=k
    return Wd,A,la
def run(rec,partner,target,P_,g_,P,Wall,Ball,hard):
    Wd,RA,rl=words(rec,P,Wall,Ball); Wp,A,la=words(partner,P,Wall,Ball); o=collections.defaultdict(list)
    for n,c in enumerate(Wp.con): o[c].append(n)
    selfs=lambda X,lx: np.array([S2.score(X[n,:lx[n]],X[n,:lx[n]],P_,g_,.6) for n in range(len(lx))]); Z=S2.simmat(RA,rl,A,la,P_,g_,.6).astype(float)/np.maximum(np.minimum(selfs(RA,rl)[:,None],selfs(A,la)[None,:]),1e-6); p=np.full(len(rl),np.nan)
    for n,c in enumerate(Wd.con):
        js=o.get(c)
        if js: obs=Z[n,js].max(); rest=np.ones(Z.shape[1],bool); rest[js]=False; q=((Z[n,rest]>=obs).sum()+1)/(rest.sum()+1); p[n]=1-(1-q)**len(js)
    Wd['p_partner']=p; R=Wd[Wd.p_partner.notna()].copy(); R['score']=-np.log10(R.p_partner); R=R.sort_values('score',ascending=False,kind='stable').reset_index(drop=True); t=R.label.str.contains(target); a=R.score[t]; b=R.score[~t]; u=mannwhitneyu(a,b,alternative='greater'); k20=int(t.head(20).sum()); bp=binomtest(k20,20,float(t.mean()),alternative='greater').pvalue; au=u.statistic/(len(a)*len(b))
    pl=Wp.label.str.contains(target); both=int(R.con[t].isin(set(Wp.con[pl])).sum())
    print(f'{rec} ranked against {partner}, {target} withheld'+(' (HARDER SET)' if hard else '')+f': ranked {len(R)}, target-labelled {int(t.sum())} ({t.mean():.3f}), of those with a target-labelled word for the same meaning in the partner {both}'); print(f'  E1 area under the curve {au:.3f}, p = {u.pvalue:.2g} | E2 target-labelled in the top 20: {k20}, binomial p = {bp:.2g}'); print('  top 20:','; '.join(f'{x.Form} [{x.label or "-"}]' for x in R.head(20).itertuples()),flush=True)
    return dict(recipient=rec,partner=partner,withheld=target,harder_set=hard,ranked=len(R),target_ranked=int(t.sum()),base_share=round(float(t.mean()),4),target_with_partner_loan=both,area=round(float(au),4),p_rank=float(u.pvalue),top20=k20,p_binomial=float(bp),E1=bool(au>=.75 and u.pvalue<.01),E2=bool(bp<.01))
if __name__=='__main__':
    R2.TAB[M]=R2.train_table(T.MODEL[M]); P_,g_=R2.TAB[M][0],R2.TAB[M][1]; P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    out=[run(*c,P_,g_,P,Wall,Ball,False) for c in MAIN]; n=sum(r['E1'] and r['E2'] for r in out); print(f'MAIN SET: {n} of 6 runs meet both checks; goal (at least 5) {"MET" if n>=5 else "NOT met"}',flush=True)
    out+=[run(*c,P_,g_,P,Wall,Ball,True) for c in HARD]; pd.DataFrame(out).to_csv(_o+'_runs.csv',index=False)
