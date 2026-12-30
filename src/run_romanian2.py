"""Blind search on the fresh pair: can the method pick out Romanian's old Albanian-linked layer without being told which words are in it?
FROZEN and committed before running.
Section 56 checked a specialist's list. Here no list is given. The method gets the whole Romanian vocabulary of the World Loanword Database, the whole
Albanian list, and word lists of the languages Romanian is known to have taken words from. The database's source labels are used only to mark the
result afterwards.
  known sources  whichever of these the survey holds: Latin, Italian, French, Old Church Slavonic, Bulgarian, Russian, Serbo-Croatian, Turkish,
                 Azerbaijani, Ancient Greek, Modern Greek, Hungarian, German
  chance p       for a Romanian word and a list: best likeness (learned sound table, model 'free') among that list's words of the same meaning, set
                 against how like it the list's other words are; p = 1 - (1 - q)^k as in run_blind4.py
  EXPLAINED      p at most .05 with any known source; such words are set aside
  score          for the words that remain and have an Albanian word of the same meaning: -log10 of the chance p with Albanian
CHECKS against the database's labels, fixed now:
  E1 words labelled Albanian rank higher than the other remaining words: area under the curve at least .75 and one-sided rank test p below .01
  E2 at least 8 of the 20 top-ranked words are labelled Albanian or Unidentified (their share of all Romanian words is under 3 percent)
  E3 words labelled Hungarian do not rank higher than the rest (p above .05), if at least 10 of them remain
REPORTED how many of the Albanian-labelled words were set aside as explained, and by which source.
python run_romanian2.py <ids cldf folder> <out prefix> x x"""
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
if __name__=='__main__':
    R2.TAB[M]=R2.train_table(T.MODEL[M]); P_,g_=R2.TAB[M][0],R2.TAB[M][1]; P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wd=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Wd=Wd[(Wd.Language_ID=='Romanian')&Wd.Segments.notna()].copy(); Wd['con']=Wd.Parameter_ID.map(P.Concepticon_ID); Wd=Wd.dropna(subset=['con']); Wd['Form']=[''.join(D.segs(s)) for s in Wd.Segments]
    B=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str); B=B[(B.Source_relation=='immediate')&B.Target_Form_ID.isin(Wd.ID)]; src=B.groupby('Target_Form_ID').Source_languoid.apply(lambda x:'+'.join(sorted(set(x)))).to_dict(); Wd['label']=[src.get(i,'') for i in Wd.ID]; Wd=Wd.drop_duplicates(['Form','con'])
    I=pd.read_csv(_ids+'forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); Lg=pd.read_csv(_ids+'languages.csv',dtype=str).set_index('ID').Name; Pi=pd.read_csv(_ids+'parameters.csv',dtype=str).set_index('ID'); I['l']=I.Language_ID.map(Lg); I['con']=I.Parameter_ID.map(Pi.Concepticon_ID); I=I.dropna(subset=['con']); have=[k for k in KNOWN if (I.l==k).sum()>300]; print('known sources in the survey:',have,flush=True)
    def lst(name,conv=lambda w:w):
        x=I[I.l==name]; o=collections.defaultdict(list); cs=[]
        for c,f in zip(x.con,x.Form):
            k=cd(conv(f))[:16]
            if okc(k): o[c].append(len(cs)); cs.append(k)
        A=np.zeros((len(cs),16),np.int64); la=np.array([len(k) for k in cs])
        for i,k in enumerate(cs): A[i,:len(k)]=k
        return A,la,o
    L={k:lst(k) for k in have}; L['Albanian']=lst('Albanian (Tosk variety)',alb); rc=[cd(f)[:16] for f in Wd.Form]; keep=[okc(k) for k in rc]; Wd=Wd[keep].reset_index(drop=True); rc=[k for k,q in zip(rc,keep) if q]; RA=np.zeros((len(rc),16),np.int64); rl=np.array([len(k) for k in rc])
    for i,k in enumerate(rc): RA[i,:len(k)]=k
    selfs=lambda A,la: np.array([S2.score(A[i,:la[i]],A[i,:la[i]],P_,g_,.6) for i in range(len(la))]); sr=selfs(RA,rl); PV={}
    for name,(A,la,o) in L.items():
        Z=S2.simmat(RA,rl,A,la,P_,g_,.6).astype(float)/np.maximum(np.minimum(sr[:,None],selfs(A,la)[None,:]),1e-6); p=np.full(len(rc),np.nan)
        for i,c in enumerate(Wd.con):
            js=o.get(c)
            if js: obs=Z[i,js].max(); rest=np.ones(Z.shape[1],bool); rest[js]=False; q=((Z[i,rest]>=obs).sum()+1)/(rest.sum()+1); p[i]=1-(1-q)**len(js)
        PV[name]=p
    Wd['p_alb']=PV['Albanian']; K_=np.vstack([PV[k] for k in have]); Wd['best_source']=[have[int(np.nanargmin(K_[:,i]))] if not np.all(np.isnan(K_[:,i])) else '' for i in range(len(Wd))]; Wd['p_known']=[np.nanmin(K_[:,i]) if not np.all(np.isnan(K_[:,i])) else 1. for i in range(len(Wd))]; Wd['explained']=Wd.p_known<=.05
    isalb=Wd.label.str.contains('Albanian'); print('Romanian words',len(Wd),'| labelled Albanian',int(isalb.sum()),'| of those explained by a known source',int((isalb&Wd.explained).sum()),Wd[isalb&Wd.explained].best_source.value_counts().to_dict(),'| all words explained',int(Wd.explained.sum()),flush=True)
    R=Wd[~Wd.explained&Wd.p_alb.notna()].copy(); R['score']=-np.log10(R.p_alb); R=R.sort_values('score',ascending=False).reset_index(drop=True); R[['Form','con','label','score','best_source','p_known']].to_csv(_o+'_ranking.csv',index=False); a=R.score[R.label.str.contains('Albanian')]; b=R.score[~R.label.str.contains('Albanian')]; u=mannwhitneyu(a,b,alternative='greater')
    print(f'remaining {len(R)} | E1 labelled Albanian: {len(a)} words, area under the curve {u.statistic/(len(a)*len(b)):.3f}, p = {u.pvalue:.2g}'); top=R.head(20); print('E2 top 20: labelled Albanian or Unidentified',int(top.label.str.contains('Albanian|Unidentified').sum()),'| labels',top.label.replace('','(none)').value_counts().to_dict())
    h=R.score[R.label.str.contains('Hungarian')]; print(f'E3 labelled Hungarian remaining: {len(h)}'+(f', area under the curve {mannwhitneyu(h,R.score[~R.label.str.contains("Hungarian")],alternative="greater").statistic/(len(h)*(len(R)-len(h))):.3f}, p = {mannwhitneyu(h,R.score[~R.label.str.contains("Hungarian")],alternative="greater").pvalue:.2g}' if len(h)>=10 else ''))
    print('top 40:','; '.join(f'{x.Form} [{x.label or "-"}] {x.score:.2f}' for x in R.head(40).itertuples())); print('labels in the top 100:',R.head(100).label.replace('','(none)').value_counts().to_dict())
