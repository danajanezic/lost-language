"""A looser start for the learning step: is it safe? FROZEN, committed and pushed before running.
Development (dev_seed_loose.py, results/dev_seed_loose.csv): the borrowers of Chinese give the learning step (--more) a strict list of
three words at most, so it never starts (section 203: 1 of 4 found). With the switch SEED_LOOSE (start from all words at chance value
.01 or less when the strict list is under ten and there are 15 such words) Japanese against Vietnamese goes from 4 to 18 candidates
and is claimed, Vietnamese against Japanese from 13 to 25, White Hmong against Oroqen from 0 to 7 and is claimed: 3 of the 4 lists
found instead of 1. In 12 controls no claim, but their candidate lists grow (up to 7), and only the deviation, which the switch does
not change, keeps them out. That is the risk tested here, on controls only and at scale.
CONTROLS A 60 pairs of the series drawn with a fixed seed as in section 185 (a list of the Americas or the Pacific against a list of the
  Nakh-Daghestanian, Turkic or Uralic families; 1,000 forms or more), known sources English and Spanish.
CONTROLS B the 16 case lists of section 203 other than Seychelles Creole, each against Yaqui, Imbabura Quechua, Mapudungun and
  Zinacantan Tzotzil (64 pairs of the loanword database), known source English.
Every pair is run with --more, once with the switch off and once on.
CHECKS Q1 with the switch on no pair of A is claimed. Q2 with the switch on no pair of B is claimed. GOAL both; only then is the
  switch offered as an option of the tool (off by default), with the Chinese result reported as development.
REPORTED: the longest candidate list and the largest deviation with the switch off and on.
Declared: a pass says the switch is safe on these controls; the gain rests on one development set of four lists and one source.
python run_seed_loose.py <ids cldf folder> <out prefix> <wold cldf folder> x"""
import sys,os; _ids,_out,_wold=sys.argv[1:4]
import find_layer as FL
import numpy as np,pandas as pd, realdata as D
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ip=pd.read_csv(_ids+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
    P=pd.read_csv(_wold+'/parameters.csv',dtype=str).set_index('ID'); W=pd.read_csv(_wold+'/forms.csv',dtype=str)
    tmp=os.path.dirname(os.path.abspath(_out))+'/sl_tmp/'; os.makedirs(tmp,exist_ok=True)
    def wl(l):
        d=W[(W.Language_ID==l)&W.Segments.notna()].copy(); d['meaning']=d.Parameter_ID.map(P.Concepticon_ID); d=d.dropna(subset=['meaning']); d['form']=[''.join(D.segs(x)) for x in d.Segments]; d=d.drop_duplicates(['form','meaning']); fn=tmp+'w_'+l+'.csv'; d[['form','meaning']].to_csv(fn,index=False); return fn
    def idl(i):
        d=I[I.Language_ID==i]; fn=tmp+'i_'+str(i)+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    n=I.Language_ID.value_counts(); il['n']=il.ID.map(n).fillna(0).astype(int); big=il[il.n>=1000]; nm=il.set_index('ID').Name
    A=sorted(big[big.Macroarea.isin(['South America','North America','Papunesia'])].ID); B=sorted(big[big.Family.isin(['Nakh-Daghestanian','Turkic','Uralic'])].ID)
    rng=np.random.default_rng(20270103); pa=list(rng.permutation(A))*2; pb=list(rng.permutation(B))*2; KA=[idl(il[il.Name==x].ID.iloc[0]) for x in ('English','Spanish')]
    RUNS=[('A',nm[a],nm[b],idl(a),idl(b),KA) for a,b in zip(pa[:60],pb[:60])]
    KB=[wl('English')]
    for a in ['Swahili','Kanuri','Archi','Japanese','Vietnamese','WhiteHmong','Oroqen','Hawaiian','Hausa','Sakha','KildinSaami','Ket','Bezhta']:
        for b in ['Yaqui','ImbaburaQuechua','Mapudungun','ZinacantanTzotzil']: RUNS.append(('B',a,b,wl(a),wl(b),KB))
    out=[]
    for st,a,b,fa,fb,KN in RUNS:
        row=dict(set=st,ranked=a,witness=b)
        for tag,sw in (('off',False),('on',True)):
            FL.SEED_LOOSE=sw; r=FL.main(fa,fb,KN,tmp+'o',quiet=True,more=True); row[tag+'_z']=round(r['z'],1); row[tag+'_candidates']=len(r['candidates']); row[tag+'_claimed']=bool(r['claimed'])
        out.append(row); print(row,flush=True)
    o=pd.DataFrame(out); o.to_csv(_out+'_seed_loose.csv',index=False); print(o.sort_values('on_candidates',ascending=False).head(12).to_string(index=False))
    q1=int(o[o.set=='A'].on_claimed.sum()); q2=int(o[o.set=='B'].on_claimed.sum())
    print(f"pairs A {int((o.set=='A').sum())}, B {int((o.set=='B').sum())} | Q1 claimed in A with the switch {q1} (needed 0) | Q2 in B {q2} (needed 0) | GOAL {'MET' if q1==0 and q2==0 else 'MISSED'} | switch off: claimed {int(o.off_claimed.sum())}, longest list {o.off_candidates.max()}, largest deviation {o.off_z.max()}; on: longest list {o.on_candidates.max()}, largest deviation {o.on_z.max()}"); print('DONE')
