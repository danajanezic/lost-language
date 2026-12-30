"""The adopted claim rule on a blind set of absent-source pairs. FROZEN and committed before running.
Section 185 adopted the rule "more than 4 deviations and seven candidates or more" after it claimed none of 60 fresh controls; its gain on
cases was counted after the fact only. This is the blind case test owed there: eight pairs never run before as pairs, same design as
section 184 (common source Arabic with the Persian and Turkic words that travelled with it; no Semitic, Persian or Turkic list given).
CASES (ranked, witness)
  Hausa with Rutul, Tsakhur, Budukh, Lak (Arabic only; no contact).
  Ossetic with Lak, Tsakhur; Armenian (Eastern variety) with Rutul, Andi (words common to the Caucasus; unrelated pairs).
CONTROLS Hawaiian with Rutul; Maori with Tsakhur; Tlingit with Budukh; Seri with Lak; Mapudungun with Andi; Tongan with Kumyk; Central Thai
  with Ossetic; Guarani with Hausa; Nenets with Rutul; Selkup with Lak.
Known sources for every run: English and Russian. Claim = the tool's rule as adopted (r['claimed']); the old rule is reported beside it.
CHECKS Q1 at least 5 of the 8 cases claimed. Q2 no control claimed. GOAL both.
Declared: the lists of Hausa, Ossetic and Armenian were seen in sections 178 and 184 with other partners, so the kind of result is
foreseeable for the Ossetic pairs; the Hausa pairs are the open half.
python run_two_borrowers_fresh22.py <ids cldf folder> <out prefix> x x"""
import sys,os; _ids,_out,_wd=sys.argv[1:4]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/twof2_tmp/'; os.makedirs(tmp,exist_ok=True); out=[]; rows=[]
    def lst(name):
        if name=='Proto-Germanic': return _wd+'/pgmc_tmp/pgmc.csv'
        d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    CASES=[('Hausa','Rutul'),('Hausa','Tsakhur'),('Hausa','Budukh'),('Hausa','Lak'),('Ossetic','Lak'),('Ossetic','Tsakhur'),('Armenian (Eastern variety)','Rutul'),('Armenian (Eastern variety)','Andi')]
    CON=[('Hawaiian','Rutul'),('Maori','Tsakhur'),('Tlingit','Budukh'),('Seri','Lak'),('Mapudungun','Andi'),('Tongan','Kumyk'),('Central Thai','Ossetic'),('Guaraní','Hausa'),('Nenets','Rutul'),('Selkup','Lak')]
    RUNS=[('case',a,b) for a,b in CASES]+[('control',a,b) for a,b in CON]
    for x in sorted({n for _,a,b in RUNS for n in (a,b)}|{'English','Russian'}): assert (il.Name==x).sum()==1,x
    KN=[lst(x) for x in ('English','Russian')]
    for kind,a,b in RUNS:
        r=FL.main(lst(a),lst(b),KN,tmp+'o',quiet=True); D=r['data']; C=D.iloc[r['candidates']]; out.append(dict(kind=kind,ranked=a,witness=b,with_counterpart=int(D.chance_value.notna().sum()),detected=bool(r['detected']),z=round(r['z'],1),strict_list=len(r['borrowed']),candidates=len(C),claimed=bool(r['claimed']),claimed_strict=bool(r['claimed_strict']))); print(out[-1],flush=True)
        for _,c in C.iterrows(): rows.append(dict(ranked=a,witness=b,form=c.form,meaning=nm.get(str(c.meaning),c.meaning),counterpart=c.counterpart,chance_value=c.chance_value))
    o=pd.DataFrame(out); o.to_csv(_out+'_two_borrowers_fresh2.csv',index=False); pd.DataFrame(rows).to_csv(_out+'_two_borrowers_fresh2_candidates.csv',index=False)
    print(o[['kind','ranked','witness','with_counterpart','z','detected','candidates','claimed','claimed_strict']].to_string(index=False)); q1=int(o[o.kind=='case'].claimed.sum()); q2=int(o[o.kind=='control'].claimed.sum())
    print(f"Q1 cases claimed {q1} of 8 (needed 5) | Q2 controls claimed {q2} of 10 (needed 0) |",'GOAL MET' if q1>=5 and q2==0 else 'GOAL MISSED'); print('DONE')
