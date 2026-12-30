"""Single-witness claims, cases chosen by the lists: a third source and region (English in Polynesia). FROZEN, committed, pushed first.
Sections 193 and 194 gave the conditional claim on Spanish in the Americas (after the fact) and on Russian in the Caucasus (tested, one
family). This is a third source and region, small because the series holds little else that fits.
POOL the seven Polynesian lists of the series: Hawaiian, Maori, Marquesan, Rapa Nui, Rotuman, Tongan, Tuamotuan.
STAGE 1 each pool list against English itself, known source Spanish. A list is a CASE if the tool claims a layer.
STAGE 2 each case against Hausa, Zuni, Northern Haida and Tlingit one by one (four families unrelated to Polynesian and to each other,
  in countries where English is or was the colonial language), known source Spanish, no English or other Germanic list given.
  SAID = at least one witness gives a claim.
CONTROLS every pool list against Chechen, Lak, Avar and Kumyk one by one, known source Spanish; SAID by the same rule.
CHECKS Q1 at least 4 cases. Q2 at least three quarters of the cases SAID. Q3 no control list SAID. GOAL all three.
Declared before running: it is not known whether the four witness lists hold English words under the meanings the Polynesian lists
have; if they hold few, the cases cannot be found through them and the test fails for a reason section 192 already named (the witness
side was not checked by a stage of its own, on purpose: a user would not be able to check it either). The pool lists are related to each
other. Rapa Nui and Marquesan stand under Spanish and French more than English and may not become cases.
python run_visible_cases3.py <ids cldf folder> <out prefix> x x"""
import sys,os; _ids,_out=sys.argv[1:3]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/vis3_tmp/'; os.makedirs(tmp,exist_ok=True)
    def lst(name):
        assert (il.Name==name).sum()==1,name; d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    POOL=['Hawaiian','Maori','Marquesan','Rapa Nui','Rotuman','Tongan','Tuamotuan']
    SA=['Hausa','Zuni','Northern Haida','Tlingit']; CA=['Chechen','Lak','Avar','Kumyk']; EN=[lst('Spanish')]; SRC='English'
    for x in POOL+SA+CA+[SRC]: lst(x)
    st1=[]
    for a in POOL:
        r=FL.main(lst(a),lst(SRC),EN,tmp+'o',quiet=True); st1.append(dict(ranked=a,z=round(r['z'],1),candidates_against_source=len(r['candidates']),case=bool(r['claimed']))); print('stage1',st1[-1],flush=True)
    s1=pd.DataFrame(st1); s1.to_csv(_out+'_visible3_stage1.csv',index=False); CASES=list(s1[s1.case].ranked)
    def four(a,ws,kind):
        P=[]; single=0; best=0
        for w in ws:
            r=FL.main(lst(a),lst(w),EN,tmp+'o',quiet=True); P.append(r['data'].chance_value.values.astype(float)); single+=int(r['claimed']); best=max(best,len(r['candidates']))
        n=int(((np.array(P)<=.01).sum(0)>=2).sum()); row=dict(kind=kind,ranked=a,single_claims=single,most_candidates=best,confirmed_by_two=n,said=bool(single>0)); print(row,flush=True); return row
    res=[four(a,SA,'case') for a in CASES]+[four(a,CA,'control') for a in POOL]
    o=pd.DataFrame(res); o.to_csv(_out+'_visible3_cases.csv',index=False); print(s1.to_string(index=False)); print(o.to_string(index=False)); c=o[o.kind=='case']; k=o[o.kind=='control']; n=len(c); q2=int(c.said.sum()); q3=int(k.said.sum())
    print(f"Q1 cases {n} (needed 4) | Q2 cases said {q2} of {n} = {q2/max(n,1):.2f} (needed .75) | Q3 controls said {q3} of {len(k)} (needed 0) | GOAL {'MET' if n>=4 and q2/max(n,1)>=.75 and q3==0 else 'MISSED'} | for the record: cases with ten words confirmed by two witnesses {int((c.confirmed_by_two>=10).sum())}, controls {int((k.confirmed_by_two>=10).sum())}, controls most candidates {int(k.most_candidates.max())}"); print('DONE')
