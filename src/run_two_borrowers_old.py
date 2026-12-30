"""An old source that is on no list: two unrelated borrowers compared with each other. FROZEN and committed before running.
This is the lost-language case proper. Section 137 showed it for recent sources (two borrowers of Spanish, Arabic, Russian: 64 of 79 claimed
with the source absent). Here the common source is old and neither it nor any relative of it is given to the tool.
CASES (ranked, witness; the common source by the handbooks)
  Hungarian with Romanian, Hungarian with Albanian: Slavic. Armenian with Avar, Lezgian, Azerbaijani: Persian, and Arabic through it.
  Basque with Welsh, Breton, Albanian: Latin.
CONTROLS Hawaiian with Hungarian; Maori, Selkup with Armenian; Tlingit, Nenets with Basque; Seri with Avar; Mapudungun with Welsh; Tongan with
  Albanian; Central Thai with Lezgian; Guarani with Hungarian.
Known sources for every run: English and Spanish only (no Russian, French, Latin or Persian: the source counts as lost). Claim = detected and
ten candidates or more.
CHECKS Q1 at least 5 of the 8 cases claimed. Q2 no control claimed. GOAL both.
Weakness declared: Spanish as a known source removes part of Basque's Latin layer, and the Albanian pairs share part of the Balkans' common
vocabulary whatever its source; both make the claim a claim of a shared layer, not of its source.
python run_two_borrowers_old.py <ids cldf folder> <out prefix> x x"""
import sys,os; _ids,_out,_wd=sys.argv[1:4]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/twob_tmp/'; os.makedirs(tmp,exist_ok=True); out=[]; rows=[]
    def lst(name):
        if name=='Proto-Germanic': return _wd+'/pgmc_tmp/pgmc.csv'
        d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    CASES=[('Hungarian','Romanian'),('Hungarian','Albanian (Tosk variety)'),('Armenian (Eastern variety)','Avar'),('Armenian (Eastern variety)','Lezgian'),('Armenian (Eastern variety)','Azerbaijani'),('Basque','Welsh'),('Basque','Breton'),('Basque','Albanian (Tosk variety)')]
    CON=[('Hawaiian','Hungarian'),('Maori','Armenian (Eastern variety)'),('Tlingit','Basque'),('Seri','Avar'),('Mapudungun','Welsh'),('Tongan','Albanian (Tosk variety)'),('Central Thai','Lezgian'),('Guaraní','Hungarian'),('Nenets','Basque'),('Selkup','Armenian (Eastern variety)')]
    RUNS=[('case',a,b) for a,b in CASES]+[('control',a,b) for a,b in CON]
    KN=[lst(x) for x in ('English','Spanish')]
    for kind,a,b in RUNS:
        r=FL.main(lst(a),lst(b),KN,tmp+'o',quiet=True); D=r['data']; C=D.iloc[r['candidates']]; out.append(dict(kind=kind,ranked=a,witness=b,with_counterpart=int(D.chance_value.notna().sum()),detected=bool(r['detected']),z=round(r['z'],1),strict_list=len(r['borrowed']),candidates=len(C))); print(out[-1],flush=True)
        for _,c in C.iterrows(): rows.append(dict(ranked=a,witness=b,form=c.form,meaning=nm.get(str(c.meaning),c.meaning),counterpart=c.counterpart,chance_value=c.chance_value))
    o=pd.DataFrame(out); o['claimed']=o.detected&(o.candidates>=10); o.to_csv(_out+'_two_borrowers_old.csv',index=False); pd.DataFrame(rows).to_csv(_out+'_two_borrowers_old_candidates.csv',index=False)
    print(o[['kind','ranked','witness','with_counterpart','z','detected','candidates','claimed']].to_string(index=False)); q1=int(o[o.kind=='case'].claimed.sum()); q2=int(o[o.kind=='control'].claimed.sum())
    print(f"Q1 cases claimed {q1} of 8 (needed 5) | Q2 controls claimed {q2} of 10 (needed 0) |",'GOAL MET' if q1>=5 and q2==0 else 'GOAL MISSED'); print('DONE')
