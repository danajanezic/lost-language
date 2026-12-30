"""The absent-source case with cases chosen by what the lists show. FROZEN, committed and pushed before running.
Section 192: sections 188 to 191 took history as the ground truth and counted as cases lists that show no layer even against the source
itself. Here a case is defined by the list, in a first stage that the second stage cannot influence.
POOL 23 lists of the Americas with 900 forms or more where Spanish is the colonial language, never used as ranked lists with these
  witnesses, none related to a witness: Panare, Nahuatl (Sierra de Zacapoaxtla variety), Chatino (Zacatepec variety), Seri, Cayapa,
  Colorado, Epena, Puinave, Yaruro, Yanomami, Cofan, Waorani, Siona, Tuyuca, Goajiro, Trinitario, Moseten, Chacobo, Yaminahua,
  Sanapana (Enlhet dialect), Lengua, Maca, Nivacle.
STAGE 1 each pool list against Spanish itself, known source English. A list is a CASE if the tool claims a layer (section 185's rule).
STAGE 2 each case against Mapudungun, Yagua, Toba and Guarani one by one, known source English, Spanish not given.
  SAID = at least one witness gives a claim (section 190) OR ten or more words have a chance value of .01 or less against at least two
  witnesses (section 191).
CONTROLS every pool list, case or not, against Chechen, Lak, Avar and Kumyk one by one, known source English; SAID by the same rule.
CHECKS Q1 at least 8 cases. Q2 at least three quarters of the cases SAID. Q3 no control list SAID. GOAL all three.
Declared: the two parts of SAID were each tested alone before (4 of 8 each, no control in 16 lists each); joined they have two ways to
fire on a control, which is why all 23 lists are controls. Moseten was a ranked list of one pair in section 188 (with Toba, claimed).
Some lists are related to each other (Cayapa and Colorado; Siona and Tuyuca; Chacobo and Yaminahua; Sanapana and Lengua; Maca and Nivacle),
so the cases are not all independent. A case by this definition is one the tool can see with the source in hand; lists it cannot see
even then are outside what is tested.
python run_visible_cases.py <ids cldf folder> <out prefix> x x"""
import sys,os; _ids,_out=sys.argv[1:3]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/vis_tmp/'; os.makedirs(tmp,exist_ok=True)
    def lst(name):
        assert (il.Name==name).sum()==1,name; d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    POOL=['Panare','Nahuatl (Sierra de Zacapoaxtla variety)','Chatino (Zacatepec variety)','Seri','Cayapa','Colorado','Epena','Puinave','Yaruro','Yanomámi','Cofán','Waorani','Siona','Tuyuca','Goajiro','Trinitario','Mosetén','Chácobo','Yaminahua','Sanapaná (Enlhet dialect)','Lengua','Maca','Nivaclé']
    SA=['Mapudungun','Yagua','Toba','Guaraní']; CA=['Chechen','Lak','Avar','Kumyk']; EN=[lst('English')]
    for x in POOL+SA+CA+['Spanish']: lst(x)
    st1=[]
    for a in POOL:
        r=FL.main(lst(a),lst('Spanish'),EN,tmp+'o',quiet=True); st1.append(dict(ranked=a,z=round(r['z'],1),candidates_against_source=len(r['candidates']),case=bool(r['claimed']))); print('stage1',st1[-1],flush=True)
    s1=pd.DataFrame(st1); s1.to_csv(_out+'_visible_stage1.csv',index=False); CASES=list(s1[s1.case].ranked)
    def four(a,ws,kind):
        P=[]; single=0; best=0
        for w in ws:
            r=FL.main(lst(a),lst(w),EN,tmp+'o',quiet=True); P.append(r['data'].chance_value.values.astype(float)); single+=int(r['claimed']); best=max(best,len(r['candidates']))
        n=int(((np.array(P)<=.01).sum(0)>=2).sum()); row=dict(kind=kind,ranked=a,single_claims=single,most_candidates=best,confirmed_by_two=n,said=bool(single>0 or n>=10)); print(row,flush=True); return row
    res=[four(a,SA,'case') for a in CASES]+[four(a,CA,'control') for a in POOL]
    o=pd.DataFrame(res); o.to_csv(_out+'_visible_cases.csv',index=False); print(s1.to_string(index=False)); print(o.to_string(index=False)); c=o[o.kind=='case']; k=o[o.kind=='control']; n=len(c); q2=int(c.said.sum()); q3=int(k.said.sum())
    print(f"Q1 cases {n} (needed 8) | Q2 cases said {q2} of {n} = {q2/max(n,1):.2f} (needed .75) | Q3 controls said {q3} of {len(k)} (needed 0) | GOAL {'MET' if n>=8 and q2/max(n,1)>=.75 and q3==0 else 'MISSED'} | reported: by single claim {int((c.single_claims>0).sum())}, by two witnesses {int((c.confirmed_by_two>=10).sum())}; controls highest two-witness count {int(k.confirmed_by_two.max())}"); print('DONE')
