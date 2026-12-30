"""The looser start with the circle cut: is it safe? FROZEN, committed and pushed before running.
Section 204: starting the learning step from words that are only probably pairs made it claim 2 of 112 controls, because the same
words were then scored with the table learned from them. Switch SEED_CROSS splits the meanings in two halves by a fixed hash and scores
each half with a table learned from the seed words of the other half only.
Development (dev_seed_cross.py, results/dev_seed_cross.csv; the 12 ordered pairs among the four borrowers of Chinese and 12 controls):
Japanese against Vietnamese from 4 candidates to 9 and claimed, Vietnamese against Japanese from 13 to 18, nothing else changed; 2 of
the 4 lists found instead of 1 (section 204's unsafe switch: 3). In the 12 controls no list grew (longest 3, as without the switch).
The safety test is section 204's, on the same two sets of controls, which have now been seen under that other switch but not under
this one: A, 60 pairs of the series (seed 20270103); B, the 13 case lists of section 203 other than Seychelles Creole against four
lists with large Spanish layers, 52 pairs. Every pair with --more, switch off and on.
CHECKS Q1 with the switch on no pair of A is claimed. Q2 none of B. Q3 with the switch on no control list is longer than six words
  (the longest without it was four). GOAL all three; only then is the switch offered as an option of the tool, off by default.
Declared: the gain rests on one pair of lists of one source, seen in development; a pass shows safety on these controls, not a gain.
python run_seed_cross.py <ids cldf folder> <out prefix> <wold cldf folder> x"""
import sys,os; _ids,_out,_wold=sys.argv[1:4]
import find_layer as FL
import numpy as np,pandas as pd, realdata as D
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ip=pd.read_csv(_ids+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
    P=pd.read_csv(_wold+'/parameters.csv',dtype=str).set_index('ID'); W=pd.read_csv(_wold+'/forms.csv',dtype=str)
    tmp=os.path.dirname(os.path.abspath(_out))+'/sx_tmp/'; os.makedirs(tmp,exist_ok=True)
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
            FL.SEED_CROSS=sw; r=FL.main(fa,fb,KN,tmp+'o',quiet=True,more=True); row[tag+'_z']=round(r['z'],1); row[tag+'_candidates']=len(r['candidates']); row[tag+'_claimed']=bool(r['claimed'])
        out.append(row); print(row,flush=True)
    o=pd.DataFrame(out); o.to_csv(_out+'_seed_cross.csv',index=False); print(o.sort_values('on_candidates',ascending=False).head(12).to_string(index=False))
    q1=int(o[o.set=='A'].on_claimed.sum()); q2=int(o[o.set=='B'].on_claimed.sum()); q3=int(o.on_candidates.max())
    print(f"pairs A {int((o.set=='A').sum())}, B {int((o.set=='B').sum())} | Q1 claimed in A with the switch {q1} (needed 0) | Q2 in B {q2} (needed 0) | Q3 longest list with the switch {q3} (needed 6 or less) | GOAL {'MET' if q1==0 and q2==0 and q3<=6 else 'MISSED'} | switch off: claimed {int(o.off_claimed.sum())}, longest list {o.off_candidates.max()}; pairs whose list changed {int((o.on_candidates!=o.off_candidates).sum())}"); print('DONE')
