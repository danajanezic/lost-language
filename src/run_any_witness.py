"""An absent source: several other borrowers tried ONE BY ONE. FROZEN, committed and pushed before running.
Section 189: pooling four borrowers did worse than the best single one, and "some single witness claims" stood at 6 of 8 as a reported
count without its own controls. This tests that procedure as a rule, on ranked lists not used before as ranked lists:
RULE a ranked list is said to hold a layer from an absent source if at least one of four unrelated witnesses gives a claim (the tool's
rule of section 185, each witness run alone).
CASES (ranked; absent source; witnesses; known sources)
  Tacana, Chipaya, Itonama, Cayuvava, Paez, Ayoreo; Spanish; Mapudungun, Yagua, Toba, Guarani; English.
  Mansi, Erzya Mordvin; Russian; Chechen, Lak, Avar, Kumyk; English and Spanish.
  No witness is related to its ranked list.
CONTROLS the same eight ranked lists, each against the four witnesses of the OTHER group one by one (32 runs), known source English only.
CHECKS Q1 at least 6 of the 8 ranked lists claimed by at least one witness. Q2 none of the 8 control lists claimed by any of its four
  witnesses. GOAL both.
REPORTED: single runs claimed among the 32 case runs and the 32 control runs.
Declared: four tries per list raise the chance of a false claim fourfold, which is why the controls are run the same way; the witness
lists were seen as witnesses in section 189; a claim says the ranked list shares a layer with that witness, not what the source is.
python run_any_witness.py <ids cldf folder> <out prefix> x x"""
import sys,os; _ids,_out=sys.argv[1:3]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/anyw_tmp/'; os.makedirs(tmp,exist_ok=True); out=[]; rows=[]
    def frame(name):
        assert (il.Name==name).sum()==1,name; d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; return pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna()
    def lst(names,tag=None):
        names=[names] if isinstance(names,str) else list(names); fn=tmp+(tag or names[0]).replace(' ','_')+'.csv'; pd.concat([frame(n) for n in names]).to_csv(fn,index=False); return fn
    SA=['Mapudungun','Yagua','Toba','Guaraní']; CA=['Chechen','Lak','Avar','Kumyk']
    G1=['Tacana','Chipaya','Itonama','Cayuvava','Páez','Ayoreo']; G2=['Mansi','Erzya Mordvin']
    EN=[lst('English')]; ES=[lst('English'),lst('Spanish')]
    RUNS=[('case',a,w,[w],EN) for a in G1 for w in SA]+[('case',a,w,[w],ES) for a in G2 for w in CA]+[('control',a,w,[w],EN) for a in G1 for w in CA]+[('control',a,w,[w],EN) for a in G2 for w in SA]
    for kind,a,wn,ws,KN in RUNS:
        r=FL.main(lst(a),lst(ws,tag=('pool_'+ws[0]) if wn=='pool' else None),KN,tmp+'o',quiet=True); D=r['data']; C=D.iloc[r['candidates']]
        out.append(dict(kind=kind,ranked=a,witness='+'.join(ws),z=round(r['z'],1),candidates=len(C),claimed=bool(r['claimed']),claimed_strict=bool(r['claimed_strict']))); print(out[-1],flush=True)
        for _,c in C.iterrows(): rows.append(dict(kind=kind,ranked=a,witness=wn,form=c.form,meaning=nm.get(str(c.meaning),c.meaning),counterpart=c.counterpart,chance_value=c.chance_value))
    o=pd.DataFrame(out); o.to_csv(_out+'_any_witness.csv',index=False); pd.DataFrame(rows).to_csv(_out+'_any_witness_candidates.csv',index=False)
    g=o.groupby(['kind','ranked'],sort=False).agg(witnesses_claiming=('claimed','sum'),most_candidates=('candidates','max'),largest_z=('z','max')).reset_index(); print(o.to_string(index=False)); print(g.to_string(index=False))
    q1=int((g[g.kind=='case'].witnesses_claiming>0).sum()); q2=int((g[g.kind=='control'].witnesses_claiming>0).sum())
    print(f"Q1 ranked lists claimed by some witness {q1} of 8 (needed 6) | Q2 control lists claimed by some witness {q2} of 8 (needed 0) | GOAL {'MET' if q1>=6 and q2==0 else 'MISSED'} | reported: single runs claimed, cases {int(o[o.kind=='case'].claimed.sum())} of 32, controls {int(o[o.kind=='control'].claimed.sum())} of 32"); print('DONE')
