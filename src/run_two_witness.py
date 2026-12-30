"""Words confirmed by two witnesses, as a rule. FROZEN, committed and pushed before running.
Development (dev_two_witness.py, the eight ranked lists of section 190 with their four witnesses and their four control witnesses): the
number of ranked words whose chance value is .01 or less against AT LEAST TWO of the four witnesses was 8 to 48 in the eight cases and
1 to 7 in the eight controls, where single-witness claims had found 4 of the 8 cases. Rule fixed from that:
RULE a ranked list is said to hold a layer from an absent source if TEN or more of its words have a chance value of .01 or less against
at least two of four unrelated witnesses (each witness run alone; the tool's chance values as exported).
On the development lists that is 7 of 8 cases and no control (highest control 7).
CASES (ranked; absent source; witnesses; known sources), none used as a ranked list with these witnesses before except as declared:
  Cavinena, Ese Ejja, Catuquina, Ignaciano, Chorote, Araona; Spanish; Mapudungun, Yagua, Toba, Guarani; English.
  Komi, Nenets; Russian; Chechen, Lak, Avar, Kumyk; English and Spanish.
CONTROLS the same eight lists against the four witnesses of the other group, known source English only.
CHECKS Q1 at least 6 of the 8 cases reach ten. Q2 no control reaches ten. GOAL both.
REPORTED: how many witnesses give a single claim (the rule of section 190), for comparison.
Declared: Cavinena, Ese Ejja and Araona are related to each other (and to Tacana of the development set), so they are three lists but
not three independent cases; Nenets was a ranked list in section 189 with these witnesses (no single claim, pooled not claimed); the
threshold was set on eight cases and eight controls only; international words reaching both sides (sugar, school) count toward a control.
python run_two_witness.py <ids cldf folder> <out prefix> x x"""
import sys,os; _ids,_out=sys.argv[1:3]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/twow2_tmp/'; os.makedirs(tmp,exist_ok=True); out=[]; rows=[]
    def frame(name):
        assert (il.Name==name).sum()==1,name; d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; return pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna()
    def lst(names,tag=None):
        names=[names] if isinstance(names,str) else list(names); fn=tmp+(tag or names[0]).replace(' ','_')+'.csv'; pd.concat([frame(n) for n in names]).to_csv(fn,index=False); return fn
    SA=['Mapudungun','Yagua','Toba','Guaraní']; CA=['Chechen','Lak','Avar','Kumyk']
    G1=['Cavineña','Ese Ejja','Catuquina','Ignaciano','Chorote','Araona']; G2=['Komi','Nenets']
    EN=[lst('English')]; ES=[lst('English'),lst('Spanish')]
    RUNS=[('case',a,w,[w],EN) for a in G1 for w in SA]+[('case',a,w,[w],ES) for a in G2 for w in CA]+[('control',a,w,[w],EN) for a in G1 for w in CA]+[('control',a,w,[w],EN) for a in G2 for w in SA]
    keep={}; single={}
    for kind,a,wn,ws,KN in RUNS:
        r=FL.main(lst(a),lst(ws),KN,tmp+'o',quiet=True); D=r['data']; keep.setdefault((kind,a),{})[wn]=D.chance_value.values; keep[(kind,a)]['_form']=D.form.values; keep[(kind,a)]['_meaning']=D.meaning.values; single[(kind,a)]=single.get((kind,a),0)+int(r['claimed']); print(kind,a,wn,round(r['z'],1),len(r['candidates']),flush=True)
    res=[]; rows=[]
    for (kind,a),d in keep.items():
        P=np.array([d[w] for w in d if not w.startswith('_')],float); n=int(((P<=.01).sum(0)>=2).sum()); res.append(dict(kind=kind,ranked=a,words=P.shape[1],confirmed_by_two=n,said=n>=10,single_claims=single[(kind,a)]))
        for j in np.where((P<=.01).sum(0)>=2)[0]: rows.append(dict(kind=kind,ranked=a,form=d['_form'][j],meaning=nm.get(str(d['_meaning'][j]),d['_meaning'][j]),values=' '.join(f'{x:.3f}' for x in P[:,j])))
    o=pd.DataFrame(res); o.to_csv(_out+'_two_witness.csv',index=False); pd.DataFrame(rows).to_csv(_out+'_two_witness_words.csv',index=False); print(o.to_string(index=False)); c=o[o.kind=='case']; k=o[o.kind=='control']; q1=int(c.said.sum()); q2=int(k.said.sum())
    print(f"Q1 cases reaching ten {q1} of 8 (needed 6) | Q2 controls reaching ten {q2} of 8 (needed 0) | GOAL {'MET' if q1>=6 and q2==0 else 'MISSED'} | reported: cases with a single-witness claim {int((c.single_claims>0).sum())} of 8, controls {int((k.single_claims>0).sum())} of 8"); print('DONE')
