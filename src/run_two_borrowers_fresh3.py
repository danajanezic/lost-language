"""The absent-source case in two other regions, third blind set. FROZEN, committed AND PUSHED before running (the push is checked).
Sections 184 and 186 used one source (Arabic) and one region for the witnesses (the Caucasus), and section 186's rules reached the remote
only after its run. This set changes the source and the regions and repeats the procedure properly. Eight pairs never run before as pairs.
CASES (ranked, witness)
  Spanish absent, unrelated languages of South America far apart: Aymara with Wichi; Mapudungun with Yagua; Moseten with Toba;
  Shipibo-Conibo with Guarani. Known source: English only (no Spanish, Portuguese or other Romance list).
  Russian absent, unrelated languages of Siberia and the Caucasus: Khanty with Chechen; Nenets with Lak; Mari with Kumyk; Selkup with Avar.
  Known sources: English and Spanish (no Russian or other Slavic list).
CONTROLS one list of South America with one of Siberia or the Caucasus, known source English only: Aymara with Chechen; Mapudungun with Lak;
  Moseten with Kumyk; Shipibo-Conibo with Avar; Guarani with Khanty; Wichi with Nenets; Yagua with Mari; Toba with Selkup; Tacana with Rutul;
  Aguaruna with Andi. These are harder controls than before: the international words that reached one side through Spanish and the other
  through Russian are not removed by any known list.
Claim = the tool's rule (more than 4 deviations and seven candidates; section 185); the old rule is reported beside it.
CHECKS Q1 at least 6 of the 8 cases claimed. Q2 no control claimed. GOAL both.
Declared: these sources are recent, the easier kind (section 137 found 64 of 79 such pairs in another collection); Mari and Kumyk may
also share Turkic words by way of Tatar, which would still be a shared layer with its source absent.
python run_two_borrowers_fresh3.py <ids cldf folder> <out prefix> x x"""
import sys,os; _ids,_out,_wd=sys.argv[1:4]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/twof3_tmp/'; os.makedirs(tmp,exist_ok=True); out=[]; rows=[]
    def lst(name):
        if name=='Proto-Germanic': return _wd+'/pgmc_tmp/pgmc.csv'
        d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    SP=[('Aymara','Wichí'),('Mapudungun','Yagua'),('Mosetén','Toba'),('Shipibo-Conibo','Guaraní')]; RU=[('Khanty','Chechen'),('Nenets','Lak'),('Mari','Kumyk'),('Selkup','Avar')]
    CON=[('Aymara','Chechen'),('Mapudungun','Lak'),('Mosetén','Kumyk'),('Shipibo-Conibo','Avar'),('Guaraní','Khanty'),('Wichí','Nenets'),('Yagua','Mari'),('Toba','Selkup'),('Tacana','Rutul'),('Aguaruna','Andi')]
    EN=[lst('English')]; ES=[lst('English'),lst('Spanish')]
    RUNS=[('case',a,b,EN) for a,b in SP]+[('case',a,b,ES) for a,b in RU]+[('control',a,b,EN) for a,b in CON]
    for x in sorted({n for _,a,b,_k in RUNS for n in (a,b)}): assert (il.Name==x).sum()==1,x
    for kind,a,b,KN in RUNS:
        r=FL.main(lst(a),lst(b),KN,tmp+'o',quiet=True); D=r['data']; C=D.iloc[r['candidates']]; out.append(dict(kind=kind,ranked=a,witness=b,with_counterpart=int(D.chance_value.notna().sum()),detected=bool(r['detected']),z=round(r['z'],1),strict_list=len(r['borrowed']),candidates=len(C),claimed=bool(r['claimed']),claimed_strict=bool(r['claimed_strict']))); print(out[-1],flush=True)
        for _,c in C.iterrows(): rows.append(dict(ranked=a,witness=b,form=c.form,meaning=nm.get(str(c.meaning),c.meaning),counterpart=c.counterpart,chance_value=c.chance_value))
    o=pd.DataFrame(out); o.to_csv(_out+'_two_borrowers_fresh3.csv',index=False); pd.DataFrame(rows).to_csv(_out+'_two_borrowers_fresh3_candidates.csv',index=False)
    print(o[['kind','ranked','witness','with_counterpart','z','detected','candidates','claimed','claimed_strict']].to_string(index=False)); q1=int(o[o.kind=='case'].claimed.sum()); q2=int(o[o.kind=='control'].claimed.sum())
    print(f"Q1 cases claimed {q1} of 8 (needed 6) | Q2 controls claimed {q2} of 10 (needed 0) |",'GOAL MET' if q1>=6 and q2==0 else 'GOAL MISSED'); print('DONE')
