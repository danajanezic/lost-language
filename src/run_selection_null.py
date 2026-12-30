"""The whole selection procedure under permutation (review issue #84). FROZEN and committed before running.
Section 160: on section 141's eight groups, "any of three single witnesses claimed" and "the three in one list claimed" give the same 7 of 8.
Both give a ranked language several chances. Here the null of the whole procedure: for each of the eight ranked languages and four seeds, the
ranked list's meanings are shuffled over its words (so that it shares no layer with anything by construction, while its words, the witnesses,
the known sources and the claim rule stay as they were), and the entire procedure is run: three single runs and one merged run.
CHECKS over the 32 permuted group-runs: Q1 any-of-three claims at most 1. Q2 the merged list claims at most 1. GOAL both.
Reported: single runs claimed, detector alone, the longest candidate list.
python run_selection_null.py <ids cldf folder> <out prefix> <shard 0 or 1, or 'sum'> x"""
import sys,os; _ids,_out=sys.argv[1:3]; _sh=sys.argv[3]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/selnull_tmp/'; os.makedirs(tmp,exist_ok=True)
    def lst(name):
        d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    def merged(names,tag):
        fn=tmp+tag+'.csv'; pd.concat([pd.read_csv(lst(x),dtype=str) for x in names]).drop_duplicates().to_csv(fn,index=False); return fn
    A='Armenian (Eastern variety)'; AL='Albanian (Tosk variety)'
    CASES=[('Chechen',[A,AL,'Udmurt']),('Lak',[A,AL,'Mari']),('Mari',[A,AL,'Avar']),(AL,[A,'Lezgian','Mari']),('Dargwa',[A,'Romanian','Udmurt']),('Komi',['Hungarian','Romanian',AL]),('Romanian',['Hungarian','Komi','Estonian']),('Welsh',['Basque',AL,'Hungarian'])]
    CON=['Hawaiian','Maori','Tongan','Tlingit','Seri','Mapudungun','Guaraní','Central Thai']; KN=[lst(x) for x in ('English','Spanish')]; out=[]; rows=[]
    if _sh=='sum':
        o=pd.concat([pd.read_csv(f'{_out}_selection_null_{k}.csv') for k in (0,1)]); o.to_csv(_out+'_selection_null.csv',index=False); print(o.to_string(index=False)); q1=int(o.any_single_claimed.sum()); q2=int(o.merged_claimed.sum())
        print(f"permuted group-runs {len(o)} | any of three single runs claimed {q1} (at most 1) | merged list claimed {q2} (at most 1) | single runs claimed {int(o.single_claimed.sum())} of {3*len(o)}, detector alone {int(o.single_detected.sum())}; merged detector alone {int(o.merged_detected.sum())}; most candidates in any run {int(o.most_candidates.max())} |",'GOAL MET' if q1<=1 and q2<=1 else 'GOAL MISSED'); print('DONE'); sys.exit()
    jobs=[(n,s_) for n in range(8) for s_ in (1,2,3,4)][int(_sh)::2]
    for n,s_ in jobs:
        a,ws=CASES[n]; x0=pd.read_csv(lst(a),dtype=str); x=x0.copy(); x['meaning']=x0.meaning.values[np.random.default_rng(1000*n+s_).permutation(len(x0))]; fs=tmp+f'perm_{_sh}.csv'; x.to_csv(fs,index=False)
        sg=[FL.main(fs,lst(w),KN,tmp+'o'+_sh,quiet=True) for w in ws]; m=FL.main(fs,merged(ws,f'W{n}_{_sh}'),KN,tmp+'o'+_sh,quiet=True)
        out.append(dict(ranked=a,seed=s_,single_claimed=sum(bool(r['claimed']) for r in sg),any_single_claimed=any(r['claimed'] for r in sg),single_detected=sum(bool(r['detected']) for r in sg),merged_claimed=bool(m['claimed']),merged_detected=bool(m['detected']),most_candidates=max([len(r['candidates']) for r in sg]+[len(m['candidates'])]))); print(out[-1],flush=True); pd.DataFrame(out).to_csv(f'{_out}_selection_null_{_sh}.csv',index=False)
    print('DONE')
