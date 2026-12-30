"""The Germanic layer of Finnic on a fuller vocabulary. FROZEN and committed before running.
Sections 92 to 131 looked for this layer in UraLex, 313 basic meanings, and found one to three words in a hundred. Basic vocabulary is where
loans are fewest and most worn. The Intercontinental Dictionary Series has Finnish and Estonian lists of some 1,700 words covering trade, tools,
rule and farming, never used in this project, and the reconstructed Proto-Germanic list of section 102 has entries for 978 meanings.
RANKED: Finnish, Estonian (the series' lists, column Form, as they stand). WITNESS: the Proto-Germanic list built in section 102 (pgmc.csv).
CONTROLS: Nenets, Selkup, Khanty, Mansi from the same series (Uralic languages of Siberia) against the same witness.
find_layer.py as published, plain, no known-source list.
CHECKS Q1 the layer is DETECTED for Finnish and for Estonian.
       Q2 it is detected for none of the four controls.
       Q3 Finnish and Estonian together give at least 40 candidates, and at least five times as many as the four controls together.
GOAL: all three. These lists carry no loan labels, so how many candidates are Germanic loans cannot be counted by rule; the candidates are
written out with their counterparts for a reader to judge, and any such reading is by eye.
python run_finnic_ids.py <ids cldf folder> <out prefix> <folder with pgmc_tmp/pgmc.csv> x"""
import sys,os; _ids,_out,_wd=sys.argv[1:4]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/finids_tmp/'; os.makedirs(tmp,exist_ok=True); fb=_wd+'/pgmc_tmp/pgmc.csv'; out=[]; rows=[]
    for kind,name in [('case','Finnish'),('case','Estonian'),('control','Nenets'),('control','Selkup'),('control','Khanty'),('control','Mansi')]:
        d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fa=tmp+name+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fa,index=False)
        r=FL.main(fa,fb,[],tmp+'o',quiet=True); D=r['data']; C=D.iloc[r['candidates']]; out.append(dict(kind=kind,ranked=name,words=len(D),with_counterpart=int(D.chance_value.notna().sum()),detected=bool(r['detected']),z=round(r['z'],1),strict_list=len(r['borrowed']),candidates=len(C))); print(out[-1],flush=True)
        for _,c in C.iterrows(): rows.append(dict(ranked=name,form=c.form,meaning=nm.get(str(c.meaning),c.meaning),counterpart=c.counterpart,chance_value=c.chance_value))
    o=pd.DataFrame(out); o.to_csv(_out+'_finnic_ids.csv',index=False); pd.DataFrame(rows).to_csv(_out+'_finnic_ids_candidates.csv',index=False); P=o[o.kind=='case']; K=o[o.kind=='control']
    q1=bool(P.detected.all()); q2=int(K.detected.sum()); q3=P.candidates.sum()>=40 and P.candidates.sum()>=5*K.candidates.sum()
    print(f"Q1 detected {int(P.detected.sum())} of 2 | Q2 controls detected {q2} of 4 | Q3 candidates {int(P.candidates.sum())} against {int(K.candidates.sum())} in the controls |",'GOAL MET' if q1 and q2==0 and q3 else 'GOAL MISSED'); print('DONE')
