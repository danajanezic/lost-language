"""Old layers on fuller word lists with the modern sources set aside. FROZEN and committed before running.
Section 133: on 1,700-word lists every case was detected, but so was a control, and most listed words were modern ones the two languages share
through Russian or the international vocabulary. The tool's known-source option removes such words: a ranked word that fits a known source's
word of the same meaning is set aside before anything is counted.
KNOWN SOURCES for every run: Russian, French and Spanish from the series (none of them Germanic, Baltic or Iranian, so that they cannot hide the
layers looked for; section 75).
CASES  the seven of section 133 and the two of section 132 (Finnish and Estonian with reconstructed Proto-Germanic): nine.
CONTROLS the six of section 133.
CHECKS Q1 the layer is DETECTED in at least five of the nine cases. Q2 in none of the six controls.
GOAL: both. Seen before: all fifteen runs without known sources (sections 132, 133).
python run_old_layers_ids2.py <ids cldf folder> <out prefix> <folder with pgmc_tmp/pgmc.csv> x"""
import sys,os; _ids,_out,_wd=sys.argv[1:4]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/oldids2_tmp/'; os.makedirs(tmp,exist_ok=True); out=[]; rows=[]
    def lst(name):
        if name=='Proto-Germanic': return _wd+'/pgmc_tmp/pgmc.csv'
        d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+name.replace(' ','_')+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    RUNS=[('case','Finnish','Lithuanian'),('case','Estonian','Latvian'),('case','Erzya Mordvin','Lithuanian'),('case','Northern Saami','Proto-Germanic'),('case','Udmurt','Ossetic'),('case','Komi','Ossetic'),('case','Hungarian','Ossetic')]+[('control',a,b) for a in ('Nenets','Selkup') for b in ('Lithuanian','Ossetic')]+[('control','Khanty','Lithuanian'),('control','Mansi','Lithuanian')]
    KN=[lst(x) for x in ('Russian','French','Spanish')]
    RUNS=[('case','Finnish','Proto-Germanic'),('case','Estonian','Proto-Germanic')]+RUNS
    for kind,a,b in RUNS:
        r=FL.main(lst(a),lst(b),KN,tmp+'o',quiet=True); D=r['data']; C=D.iloc[r['candidates']]; out.append(dict(kind=kind,ranked=a,witness=b,with_counterpart=int(D.chance_value.notna().sum()),detected=bool(r['detected']),z=round(r['z'],1),strict_list=len(r['borrowed']),candidates=len(C))); print(out[-1],flush=True)
        for _,c in C.iterrows(): rows.append(dict(ranked=a,witness=b,form=c.form,meaning=nm.get(str(c.meaning),c.meaning),counterpart=c.counterpart,chance_value=c.chance_value))
    o=pd.DataFrame(out); o.to_csv(_out+'_old_layers_ids2.csv',index=False); pd.DataFrame(rows).to_csv(_out+'_old_layers_ids2_candidates.csv',index=False); q1=int(o[o.kind=='case'].detected.sum()); q2=int(o[o.kind=='control'].detected.sum())
    print(f"Q1 cases detected {q1} of 9 (needed 5) | Q2 controls detected {q2} of 6 (needed 0) | candidates: cases {int(o[o.kind=='case'].candidates.sum())}, controls {int(o[o.kind=='control'].candidates.sum())} |",'GOAL MET' if q1>=5 and q2==0 else 'GOAL MISSED'); print('DONE')
