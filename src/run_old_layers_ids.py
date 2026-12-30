"""Other old layers on fuller word lists. FROZEN and committed before running.
Section 132: on 1,700-word lists the Germanic layer of Finnish and Estonian is detected and listed, where 313 basic meanings showed nothing.
Does that hold for other old layers of Uralic languages? Ranked lists from the Intercontinental Dictionary Series, never used for this.
CASES  Baltic layer:       Finnish with Lithuanian; Estonian with Latvian; Erzya Mordvin with Lithuanian
       Germanic layer:     Northern Saami with the reconstructed Proto-Germanic list (section 102)
       Iranian layer:      Udmurt with Ossetic; Komi with Ossetic; Hungarian with Ossetic
CONTROLS Nenets and Selkup with Lithuanian and with Ossetic; Khanty and Mansi with Lithuanian (six runs).
find_layer.py as published, plain, no known-source list. Witness lists as they stand in the series (column Form).
CHECKS Q1 the layer is DETECTED in at least four of the seven cases.
       Q2 in none of the six controls.
GOAL: both. Candidates are written out with their counterparts; the lists have no loan labels.
python run_old_layers_ids.py <ids cldf folder> <out prefix> <folder with pgmc_tmp/pgmc.csv> x"""
import sys,os; _ids,_out,_wd=sys.argv[1:4]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/oldids_tmp/'; os.makedirs(tmp,exist_ok=True); out=[]; rows=[]
    def lst(name):
        if name=='Proto-Germanic': return _wd+'/pgmc_tmp/pgmc.csv'
        d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+name.replace(' ','_')+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    RUNS=[('case','Finnish','Lithuanian'),('case','Estonian','Latvian'),('case','Erzya Mordvin','Lithuanian'),('case','Northern Saami','Proto-Germanic'),('case','Udmurt','Ossetic'),('case','Komi','Ossetic'),('case','Hungarian','Ossetic')]+[('control',a,b) for a in ('Nenets','Selkup') for b in ('Lithuanian','Ossetic')]+[('control','Khanty','Lithuanian'),('control','Mansi','Lithuanian')]
    for kind,a,b in RUNS:
        r=FL.main(lst(a),lst(b),[],tmp+'o',quiet=True); D=r['data']; C=D.iloc[r['candidates']]; out.append(dict(kind=kind,ranked=a,witness=b,with_counterpart=int(D.chance_value.notna().sum()),detected=bool(r['detected']),z=round(r['z'],1),strict_list=len(r['borrowed']),candidates=len(C))); print(out[-1],flush=True)
        for _,c in C.iterrows(): rows.append(dict(ranked=a,witness=b,form=c.form,meaning=nm.get(str(c.meaning),c.meaning),counterpart=c.counterpart,chance_value=c.chance_value))
    o=pd.DataFrame(out); o.to_csv(_out+'_old_layers_ids.csv',index=False); pd.DataFrame(rows).to_csv(_out+'_old_layers_ids_candidates.csv',index=False); q1=int(o[o.kind=='case'].detected.sum()); q2=int(o[o.kind=='control'].detected.sum())
    print(f"Q1 cases detected {q1} of 7 (needed 4) | Q2 controls detected {q2} of 6 (needed 0) | candidates: cases {int(o[o.kind=='case'].candidates.sum())}, controls {int(o[o.kind=='control'].candidates.sum())} |",'GOAL MET' if q1>=4 and q2==0 else 'GOAL MISSED'); print('DONE')
