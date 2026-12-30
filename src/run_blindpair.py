"""The blind search of run_romanian2.py with one repair, tried on two pairs not used before. FROZEN and committed before running.
Repair, fixed now: a word is EXPLAINED by a known source only if its chance p is at most .05 divided by the number of source lists (section 57 lost
half its target to twelve separate cuts at .05). Nothing else is changed.
Fresh pairs, from the World Loanword Database (recipient, with source labels used only afterwards) and the survey (partner and sources, unmarked):
  1 Selice Romani, partner Hungarian. Known sources: Czech, Polish, Serbo-Croatian, Russian, Bulgarian, Modern Greek, Ancient Greek, Persian, German,
    Romanian. Target layer: words labelled Hungarian.
  2 Lower Sorbian, partner German. Known sources: Czech, Polish, Russian, Old Church Slavonic, Bulgarian, Serbo-Croatian (Sorbian's relatives, which
    explain its inherited words), Latin, French. Target layer: words labelled with any variety of German.
In both the partner is a known, living donor; that is what makes the answer checkable. The search itself does not use that knowledge.
CHECKS for each pair, fixed now:
  E1 target-labelled words rank higher than the other ranked words: area under the curve at least .75 and one-sided rank test p below .01
  E2 the 20 top-ranked words hold more target-labelled words than their share of all ranked words predicts: one-sided binomial test p below .01
Also run, and reported apart as a SECOND LOOK that does not count: Romanian and Albanian with the repaired cut.
python run_blindpair.py <ids cldf folder> <out prefix> x x"""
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
def hun(w):
    w=re.sub(r'\(.*?\)','',str(w).lower()).split(',')[0].split(';')[0].split('/')[0].strip()
    for a,b in (('dzs','ʤ'),('sz','S'),('zs','ʒ'),('cs','ʧ'),('cz','ʦ'),('gy','ʤ'),('ny','ɲ'),('ty','ʧ'),('ly','j'),('s','ʃ'),('S','s'),('c','ʦ'),('á','a'),('é','e'),('í','i'),('ó','o'),('ú','u'),('ő','ø'),('ö','ø'),('ű','y'),('ü','y')): w=w.replace(a,b)
    return w
def ger(w):
    w=re.sub(r'\(.*?\)','',str(w).lower()).split(',')[0].split(';')[0].split('/')[0].strip()
    for a,b in (('tsch','ʧ'),('sch','ʃ'),('ch','x'),('ck','k'),('qu','kv'),('ph','f'),('th','t'),('z','ʦ'),('v','f'),('w','v'),('ß','s'),('ei','ai'),('eu','oi'),('äu','oi'),('ie','i'),('ä','e'),('ö','ø'),('ü','y')): w=w.replace(a,b)
    return w
CFG=[('SeliceRomani','Hungarian',hun,['Czech','Polish','Serbo-Croatian','Russian','Bulgarian','Modern Greek','Ancient Greek','Persian','German','Romanian'],'Hungarian',False),
     ('LowerSorbian','German',ger,['Czech','Polish','Russian','Old Church Slavonic','Bulgarian','Serbo-Croatian','Latin','French'],'German',False),
     ('Romanian','Albanian (Tosk variety)',alb,['Latin','Italian','French','Old Church Slavonic','Bulgarian','Russian','Serbo-Croatian','Azerbaijani','Ancient Greek','Modern Greek','Hungarian','German'],'Albanian',True)]
from scipy.stats import binomtest
def run(rec,partner,conv,KNOWN,target,second,P_,g_,I,P,Wall,Ball):
    Wd=Wall[(Wall.Language_ID==rec)&Wall.Segments.notna()].copy(); Wd['con']=Wd.Parameter_ID.map(P.Concepticon_ID); Wd=Wd.dropna(subset=['con']); Wd['Form']=[''.join(D.segs(s)) for s in Wd.Segments]
    B=Ball[(Ball.Source_relation=='immediate')&Ball.Target_Form_ID.isin(Wd.ID)]; src=B.groupby('Target_Form_ID').Source_languoid.apply(lambda x:'+'.join(sorted(set(x)))).to_dict(); Wd['label']=[src.get(i,'') for i in Wd.ID]; Wd=Wd.drop_duplicates(['Form','con'])
    have=[k for k in KNOWN if (I.l==k).sum()>300]
    def lst(name,conv=lambda w:w):
        x=I[I.l==name]; o=collections.defaultdict(list); cs=[]
        for c,f in zip(x.con,x.Form):
            k=cd(conv(f))[:16]
            if okc(k): o[c].append(len(cs)); cs.append(k)
        A=np.zeros((len(cs),16),np.int64); la=np.array([len(k) for k in cs])
        for i,k in enumerate(cs): A[i,:len(k)]=k
        return A,la,o
    L={k:lst(k) for k in have}; L['PARTNER']=lst(partner,conv); rc=[cd(f)[:16] for f in Wd.Form]; keep=[okc(k) for k in rc]; Wd=Wd[keep].reset_index(drop=True); rc=[k for k,q in zip(rc,keep) if q]; RA=np.zeros((len(rc),16),np.int64); rl=np.array([len(k) for k in rc])
    for i,k in enumerate(rc): RA[i,:len(k)]=k
    selfs=lambda A,la: np.array([S2.score(A[i,:la[i]],A[i,:la[i]],P_,g_,.6) for i in range(len(la))]); sr=selfs(RA,rl); PV={}
    for name,(A,la,o) in L.items():
        Z=S2.simmat(RA,rl,A,la,P_,g_,.6).astype(float)/np.maximum(np.minimum(sr[:,None],selfs(A,la)[None,:]),1e-6); p=np.full(len(rc),np.nan)
        for i,c in enumerate(Wd.con):
            js=o.get(c)
            if js: obs=Z[i,js].max(); rest=np.ones(Z.shape[1],bool); rest[js]=False; q=((Z[i,rest]>=obs).sum()+1)/(rest.sum()+1); p[i]=1-(1-q)**len(js)
        PV[name]=p
    K_=np.vstack([PV[k] for k in have]); allnan=np.all(np.isnan(K_),axis=0); Wd['p_known']=np.where(allnan,1.,np.nanmin(np.where(np.isnan(K_),1.,K_),axis=0)); Wd['explained']=Wd.p_known<=.05/len(have); Wd['p_partner']=PV['PARTNER']; ist=Wd.label.str.contains(target)
    R=Wd[~Wd.explained&Wd.p_partner.notna()].copy(); R['score']=-np.log10(R.p_partner); R=R.sort_values('score',ascending=False).reset_index(drop=True); t=R.label.str.contains(target); a=R.score[t]; b=R.score[~t]; u=mannwhitneyu(a,b,alternative='greater'); k20=int(t.head(20).sum()); bp=binomtest(k20,20,float(t.mean()),alternative='greater').pvalue; au=u.statistic/(len(a)*len(b))
    print(f'{rec} with {partner}'+(' (SECOND LOOK)' if second else '')+f': sources {len(have)} | words {len(Wd)}, target-labelled {int(ist.sum())}, of those set aside as explained {int((ist&Wd.explained).sum())} | all set aside {int(Wd.explained.sum())} | ranked {len(R)}, target among them {int(t.sum())}'); print(f'  E1 area under the curve {au:.3f}, p = {u.pvalue:.2g} | E2 target-labelled in the top 20: {k20}, share among ranked {t.mean():.3f}, binomial p = {bp:.2g}'); print('  top 20:','; '.join(f'{x.Form} [{x.label or "-"}]' for x in R.head(20).itertuples()),flush=True)
    return dict(recipient=rec,partner=partner,second_look=second,sources=len(have),words=len(Wd),target=int(ist.sum()),target_set_aside=int((ist&Wd.explained).sum()),ranked=len(R),target_ranked=int(t.sum()),area=round(float(au),4),p_rank=float(u.pvalue),top20=k20,base_share=round(float(t.mean()),4),p_binomial=float(bp),E1=bool(au>=.75 and u.pvalue<.01),E2=bool(bp<.01))
if __name__=='__main__':
    R2.TAB[M]=R2.train_table(T.MODEL[M]); P_,g_=R2.TAB[M][0],R2.TAB[M][1]; P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    I=pd.read_csv(_ids+'forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); Lg=pd.read_csv(_ids+'languages.csv',dtype=str).set_index('ID').Name; Pi=pd.read_csv(_ids+'parameters.csv',dtype=str).set_index('ID'); I['l']=I.Language_ID.map(Lg); I['con']=I.Parameter_ID.map(Pi.Concepticon_ID); I=I.dropna(subset=['con'])
    out=[run(*c,P_,g_,I,P,Wall,Ball) for c in CFG]; pd.DataFrame(out).to_csv(_o+'_pairs.csv',index=False)
