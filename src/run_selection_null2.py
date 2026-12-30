"""Section 163 with a permutation that keeps word length (review issue #96). FROZEN and committed before running.
Section 163 shuffled the ranked list's meanings over all its words. That also breaks the tie between a meaning and the length of its word,
which section 156 found to inflate the detector, so it was a lenient null. Here meanings are shuffled only among words of the same length in
sounds (2 to 7, 8 and over together): short words keep meanings that short words had. Everything else as section 163: eight ranked languages,
four seeds, three single runs and the merged run each.
CHECKS over the 32 permuted group-runs: Q1 any-of-three claims at most 1. Q2 the merged list claims at most 1. GOAL both.
python run_selection_null2.py <ids cldf folder> <out prefix> <shard 0 or 1, or 'sum'> x"""
import sys,os; _ids,_out=sys.argv[1:3]; _sh=sys.argv[3]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/selnull2_tmp/'; os.makedirs(tmp,exist_ok=True)
    def lst(name):
        d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    def merged(names,tag):
        fn=tmp+tag+'.csv'; pd.concat([pd.read_csv(lst(x),dtype=str) for x in names]).drop_duplicates().to_csv(fn,index=False); return fn
    A='Armenian (Eastern variety)'; AL='Albanian (Tosk variety)'
    CASES=[('Chechen',[A,AL,'Udmurt']),('Lak',[A,AL,'Mari']),('Mari',[A,AL,'Avar']),(AL,[A,'Lezgian','Mari']),('Dargwa',[A,'Romanian','Udmurt']),('Komi',['Hungarian','Romanian',AL]),('Romanian',['Hungarian','Komi','Estonian']),('Welsh',['Basque',AL,'Hungarian'])]
    CON=['Hawaiian','Maori','Tongan','Tlingit','Seri','Mapudungun','Guaraní','Central Thai']; KN=[lst(x) for x in ('English','Spanish')]; out=[]; rows=[]
    if _sh=='sum':
        o=pd.concat([pd.read_csv(f'{_out}_selection_null2_{k}.csv') for k in (0,1)]); o.to_csv(_out+'_selection_null2.csv',index=False); print(o.to_string(index=False)); q1=int(o.any_single_claimed.sum()); q2=int(o.merged_claimed.sum())
        print(f"permuted group-runs {len(o)} | any of three single runs claimed {q1} (at most 1) | merged list claimed {q2} (at most 1) | single runs claimed {int(o.single_claimed.sum())} of {3*len(o)}, detector alone {int(o.single_detected.sum())}; merged detector alone {int(o.merged_detected.sum())}; most candidates in any run {int(o.most_candidates.max())} |",'GOAL MET' if q1<=1 and q2<=1 else 'GOAL MISSED'); print('DONE'); sys.exit()
    jobs=[(n,s_) for n in range(8) for s_ in (1,2,3,4)][int(_sh)::2]
    for n,s_ in jobs:
        a,ws=CASES[n]; x0=pd.read_csv(lst(a),dtype=str); x=x0.copy(); rg_=np.random.default_rng(1000*n+s_); ln=np.array([min(len(FL.cd(f)),8) for f in x0.form]); mv=x0.meaning.values.copy()
        for L_ in np.unique(ln): ii=np.nonzero(ln==L_)[0]; mv[ii]=x0.meaning.values[ii][rg_.permutation(len(ii))]
        x['meaning']=mv; fs=tmp+f'perm_{_sh}.csv'; x.to_csv(fs,index=False)
        sg=[FL.main(fs,lst(w),KN,tmp+'o'+_sh,quiet=True) for w in ws]; m=FL.main(fs,merged(ws,f'W{n}_{_sh}'),KN,tmp+'o'+_sh,quiet=True)
        out.append(dict(ranked=a,seed=s_,single_claimed=sum(bool(r['claimed']) for r in sg),any_single_claimed=any(r['claimed'] for r in sg),single_detected=sum(bool(r['detected']) for r in sg),merged_claimed=bool(m['claimed']),merged_detected=bool(m['detected']),most_candidates=max([len(r['candidates']) for r in sg]+[len(m['candidates'])]))); print(out[-1],flush=True); pd.DataFrame(out).to_csv(f'{_out}_selection_null2_{_sh}.csv',index=False)
    print('DONE')
