"""A layer counts only with a list: the rule, tested on fresh controls. FROZEN and committed before running.
Section 134: one control passed the detector at 5.2 deviations while its candidate list was empty. The tool already says that a strict list
under ten words is no finding. The same is now asked of answer 2: a layer is claimed only if the detector fires AND the candidate list has ten
words or more. On section 134 that keeps Finnish, Estonian and Northern Saami with Proto-Germanic and Estonian with Latvian (42, 77, 23, 43
candidates), drops Finnish with Lithuanian (6) and the false alarm (0).
CONTROLS, 28 runs, none run before: Nenets, Selkup, Khanty, Mansi (the series' lists) each with Latvian, Sanskrit, Avestan, Persian, the
reconstructed Proto-Germanic list, Old Norse and Gothic. Known sources Russian, French, Spanish, as in section 134.
CHECK no control is claimed by the rule. Reported: how many pass the detector alone.
(Mansi and Khanty have a few old Iranian loans by the handbooks, so a claim against an Iranian witness would not be a clean false alarm; none
is expected to reach ten words.)
python run_old_layers_ids3.py <ids cldf folder> <out prefix> <folder with pgmc_tmp/pgmc.csv> x"""
import sys,os; _ids,_out,_wd=sys.argv[1:4]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/oldids3_tmp/'; os.makedirs(tmp,exist_ok=True); out=[]; rows=[]
    def lst(name):
        if name=='Proto-Germanic': return _wd+'/pgmc_tmp/pgmc.csv'
        d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+name.replace(' ','_')+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    RUNS=[('control',x,y) for x in ('Nenets','Selkup','Khanty','Mansi') for y in ('Latvian','Sanskrit','Avestan','Persian','Proto-Germanic','Old Norse','Gothic')]
    KN=[lst(x) for x in ('Russian','French','Spanish')]
    for kind,a,b in RUNS:
        r=FL.main(lst(a),lst(b),KN,tmp+'o',quiet=True); D=r['data']; C=D.iloc[r['candidates']]; out.append(dict(kind=kind,ranked=a,witness=b,with_counterpart=int(D.chance_value.notna().sum()),detected=bool(r['detected']),z=round(r['z'],1),strict_list=len(r['borrowed']),candidates=len(C))); print(out[-1],flush=True)
        for _,c in C.iterrows(): rows.append(dict(ranked=a,witness=b,form=c.form,meaning=nm.get(str(c.meaning),c.meaning),counterpart=c.counterpart,chance_value=c.chance_value))
    o=pd.DataFrame(out); o['by_rule']=o.detected&(o.candidates>=10); o.to_csv(_out+'_old_layers_ids3.csv',index=False); pd.DataFrame(rows).to_csv(_out+'_old_layers_ids3_candidates.csv',index=False)
    print(o[['ranked','witness','z','detected','candidates','by_rule']].to_string(index=False)); print(f"controls detected by the rule {int(o.by_rule.sum())} of {len(o)} (needed 0); by the detector alone {int(o.detected.sum())}; candidates in all {int(o.candidates.sum())} |",'GOAL MET' if o.by_rule.sum()==0 else 'GOAL MISSED'); print('DONE')
