"""The conditional claim, stated in full and tested in the Americas. FROZEN, committed and pushed before running.
THE CLAIM (sections 194 to 196): if a ranked list holds a layer of at least 15 words that the tool lists against the source itself, and
four unrelated lists that each hold a LARGE layer of the same source (40 words or more against the source) are tried one by one with the
source withheld, then at least one of them gives a claim; and lists that share no source get no claim.
Section 193 found 11 of 14 this way in the Americas but with witnesses and a case definition that were not these, and after the fact;
section 194 tested it on Russian in the Caucasus (22 of 22, one family). This is the test in the second region.
WITNESSES fixed beforehand from section 196's pool by their size against Spanish itself and their families: Cayapa [Barbacoan] 99,
  Moseten [Moseten] 76, Paez [Paez] 64, Sanapana (Enlhet dialect) [Lengua-Mascoy] 54.
POOL 27 other lists of the Americas, none related to a witness except as declared: Panare, Chatino (Zacatepec variety), Yanomami, Cofan,
  Siona, Trinitario, Ignaciano, Yaminahua, Cavinena, Chipaya, Cayuvava, Mapudungun, Toba, Yagua, Guarani, Aymara, Shipibo-Conibo, Wichi,
  Movima, Aguaruna, Itonama, Catuquina, Tacana, Epena, Nahuatl (Sierra de Zacapoaxtla variety), Puinave, Ayoreo.
STAGE 1 each pool list against Spanish itself, known source English. CASE = the tool claims a layer AND lists 15 candidates or more.
STAGE 2 each case against the four witnesses one by one, Spanish withheld, known source English. SAID = at least one claim.
CONTROLS every pool list against Chechen, Komi, Kumyk and Archi (variety 1) one by one, known source English; SAID by the same rule.
CHECKS Q1 at least 10 cases. Q2 at least 80 percent of the cases SAID. Q3 no control list SAID. GOAL all three.
Declared: the lists are known from sections 188 to 198 and about a third of the case pairs were run there in one direction or the
other (their outcomes vary, which is why four witnesses are tried); what is new is the rule fixed in advance, the witness choice by
size, and the case definition by size. Lists of one family recur in the pool (Pano-Tacanan four times, Arawakan twice), so cases are
not all independent. The two-witness count is printed and plays no part.
python run_conditional.py <ids cldf folder> <out prefix> x x"""
import sys,os; _ids,_out=sys.argv[1:3]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/cond_tmp/'; os.makedirs(tmp,exist_ok=True)
    def lst(name):
        assert (il.Name==name).sum()==1,name; d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    POOL=['Panare','Chatino (Zacatepec variety)','Yanomámi','Cofán','Siona','Trinitario','Ignaciano','Yaminahua','Cavineña','Chipaya','Cayuvava','Mapudungun','Toba','Yagua','Guaraní','Aymara','Shipibo-Conibo','Wichí','Movima','Aguaruna','Itonama','Catuquina','Tacana','Epena','Nahuatl (Sierra de Zacapoaxtla variety)','Puinave','Ayoreo']
    SA=['Cayapa','Mosetén','Páez','Sanapaná (Enlhet dialect)']; CA=['Chechen','Komi','Kumyk','Archi (variety 1)']; EN=[lst('English')]; SRC='Spanish'
    for x in POOL+SA+CA+[SRC]: lst(x)
    st1=[]
    for a in POOL:
        r=FL.main(lst(a),lst(SRC),EN,tmp+'o',quiet=True); st1.append(dict(ranked=a,z=round(r['z'],1),candidates_against_source=len(r['candidates']),case=bool(r['claimed'] and len(r['candidates'])>=15))); print('stage1',st1[-1],flush=True)
    s1=pd.DataFrame(st1); s1.to_csv(_out+'_conditional_stage1.csv',index=False); CASES=list(s1[s1.case].ranked)
    def four(a,ws,kind):
        P=[]; single=0; best=0
        for w in ws:
            r=FL.main(lst(a),lst(w),EN,tmp+'o',quiet=True); P.append(r['data'].chance_value.values.astype(float)); single+=int(r['claimed']); best=max(best,len(r['candidates']))
        n=int(((np.array(P)<=.01).sum(0)>=2).sum()); row=dict(kind=kind,ranked=a,single_claims=single,most_candidates=best,confirmed_by_two=n,said=bool(single>0)); print(row,flush=True); return row
    res=[four(a,SA,'case') for a in CASES]+[four(a,CA,'control') for a in POOL]
    o=pd.DataFrame(res); o.to_csv(_out+'_conditional.csv',index=False); print(s1.to_string(index=False)); print(o.to_string(index=False)); c=o[o.kind=='case']; k=o[o.kind=='control']; n=len(c); q2=int(c.said.sum()); q3=int(k.said.sum())
    print(f"Q1 cases {n} (needed 10) | Q2 cases said {q2} of {n} = {q2/max(n,1):.2f} (needed .80) | Q3 controls said {q3} of {len(k)} (needed 0) | GOAL {'MET' if n>=10 and q2/max(n,1)/1>=.80 and q3==0 else 'MISSED'} | for the record: cases with ten words confirmed by two witnesses {int((c.confirmed_by_two>=10).sum())}, controls {int((k.confirmed_by_two>=10).sum())}, controls most candidates {int(k.most_candidates.max())}"); print('DONE')
