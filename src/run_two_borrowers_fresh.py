"""An absent source seen through two unrelated borrowers: fresh pairs. FROZEN and committed before running.
Sections 140, 178, 182 used eight pairs that are by now well known (4 of 8). This is a blind set of eight other pairs, none run before as
a pair. The common source is Arabic, with Persian and Turkic words that travelled with it; no Semitic, Iranian-as-donor or Turkic list is
given as witness or known source.
CASES (ranked, witness)
  Hausa with Kumyk, Chechen, Andi, Nogai (Arabic only; West Africa against the Caucasus, no contact).
  Ossetic with Andi, Rutul, Archi (variety 1); Armenian (Western variety) with Chechen (Arabic, Persian and Turkic words common to the
  Caucasus; the pairs are unrelated and neither is a main donor of the other).
CONTROLS Hawaiian with Kumyk; Maori with Chechen; Tlingit with Andi; Seri with Nogai; Mapudungun with Rutul; Tongan with Archi (variety 1);
  Central Thai with Hausa; Guarani with Ossetic; Nenets with Hausa; Selkup with Andi.
Known sources for every run: English and Russian (Russian because every list of the Caucasus holds recent Russian words; the source asked
about is the older one). Claim = detected and ten candidates or more.
CHECKS Q1 at least 5 of the 8 cases claimed. Q2 no control claimed. GOAL both.
Declared: the Hausa pairs are the hard half (one shared source, far apart); the Caucasus pairs may also share words by direct contact,
which would make a claim a claim of a shared layer and not of its source. Ossetic and Armenian are Indo-European but not close; the other
lists are unrelated to them.
python run_two_borrowers_fresh.py <ids cldf folder> <out prefix> x x"""
import sys,os; _ids,_out,_wd=sys.argv[1:4]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/twof_tmp/'; os.makedirs(tmp,exist_ok=True); out=[]; rows=[]
    def lst(name):
        if name=='Proto-Germanic': return _wd+'/pgmc_tmp/pgmc.csv'
        d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    CASES=[('Hausa','Kumyk'),('Hausa','Chechen'),('Hausa','Andi'),('Hausa','Nogai'),('Ossetic','Andi'),('Ossetic','Rutul'),('Ossetic','Archi (variety 1)'),('Armenian (Western variety)','Chechen')]
    CON=[('Hawaiian','Kumyk'),('Maori','Chechen'),('Tlingit','Andi'),('Seri','Nogai'),('Mapudungun','Rutul'),('Tongan','Archi (variety 1)'),('Central Thai','Hausa'),('Guaraní','Ossetic'),('Nenets','Hausa'),('Selkup','Andi')]
    RUNS=[('case',a,b) for a,b in CASES]+[('control',a,b) for a,b in CON]
    for x in sorted({n for _,a,b in RUNS for n in (a,b)}|{'English','Russian'}): assert (il.Name==x).sum()==1,x
    KN=[lst(x) for x in ('English','Russian')]
    for kind,a,b in RUNS:
        r=FL.main(lst(a),lst(b),KN,tmp+'o',quiet=True); D=r['data']; C=D.iloc[r['candidates']]; out.append(dict(kind=kind,ranked=a,witness=b,with_counterpart=int(D.chance_value.notna().sum()),detected=bool(r['detected']),z=round(r['z'],1),strict_list=len(r['borrowed']),candidates=len(C))); print(out[-1],flush=True)
        for _,c in C.iterrows(): rows.append(dict(ranked=a,witness=b,form=c.form,meaning=nm.get(str(c.meaning),c.meaning),counterpart=c.counterpart,chance_value=c.chance_value))
    o=pd.DataFrame(out); o['claimed']=o.detected&(o.candidates>=10); o.to_csv(_out+'_two_borrowers_fresh.csv',index=False); pd.DataFrame(rows).to_csv(_out+'_two_borrowers_fresh_candidates.csv',index=False)
    print(o[['kind','ranked','witness','with_counterpart','z','detected','candidates','claimed']].to_string(index=False)); q1=int(o[o.kind=='case'].claimed.sum()); q2=int(o[o.kind=='control'].claimed.sum())
    print(f"Q1 cases claimed {q1} of 8 (needed 5) | Q2 controls claimed {q2} of 10 (needed 0) |",'GOAL MET' if q1>=5 and q2==0 else 'GOAL MISSED'); print('DONE')
