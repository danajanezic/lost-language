"""More dropped letters, and whether they explain the Permic failures. FROZEN and committed before running.
After section 176 every large list of the series was searched for letters the shared cleaning step drops. Besides marks of aspiration,
glottalisation and palatalisation, which are dropped by design, it drops real sounds: the vowel written ɩ (1,227 times in the Udmurt list,
1,055 in Komi, 746 in Jamaican Creole), the Greek letters φ δ ϑ ι and the thorn þ in several old lists, ß, λ and prenasalisation marks.
Udmurt *vakɩt* was compared as "vakt". Udmurt and Komi are the languages whose old Iranian words the tool never found (sections 134, 139).
REPAIR in find_layer.py (SYM_FIX): each of those letters gets a sound.
TEST, each pair with the repair off and on, --more:
  IRANIAN pairs, never claimed: Udmurt and Komi with Ossetic (section 134), and with Persian (never run); Russian, French, Spanish known.
  KEPT: Udmurt and Komi with Russian (claimed in section 149), no known source.
  CONTROLS Hawaiian, Tlingit, Mapudungun with Udmurt; Maori, Seri, Guarani with Komi.
PREDICTION and CHECKS with the repair on: Q1 more candidates than without it in at least 3 of the 4 Iranian pairs, and at least 1 of them
claimed; Q2 both kept cases still claimed; Q3 no control claimed. GOAL all three.
Stated beforehand: if Q1 fails, the damaged vowel was not the reason for sections 134 and 139, and that is worth knowing.
python run_sym_fix.py <ids cldf folder> <out prefix> x x"""
import sys,os; _ids,_out=sys.argv[1:3]
import find_layer as FL
import numpy as np,pandas as pd
A='Ancient Aramaic'; K2=('Russian','French','Spanish')
NEW=[('Udmurt','Ossetic',K2),('Komi','Ossetic',K2),('Udmurt','Persian',K2),('Komi','Persian',K2)]; KEPT=[('Udmurt','Russian',()),('Komi','Russian',())]
CON=[('Hawaiian','Udmurt',()),('Maori','Komi',()),('Tlingit','Udmurt',()),('Seri','Komi',()),('Guaraní','Komi',()),('Mapudungun','Udmurt',())]
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/sym_tmp/'; os.makedirs(tmp,exist_ok=True); out=[]; rows=[]
    def lst(name):
        d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; f=d.Form.str.replace('ʁ','ʔ') if name==A else d.Form; fn=tmp+name.replace(' ','_')+'.csv'; pd.DataFrame(dict(form=f,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    for kind,runs in (('new case',NEW),('kept case',KEPT),('control',CON)):
        for a,b,kn in runs:
            row=dict(kind=kind,ranked=a,witness=b)
            for name,on in (('off',False),('on',True)):
                FL.SYM_FIX=on; r=FL.main(lst(a),lst(b),[lst(x) for x in kn],tmp+'o',quiet=True,more=True); D=r['data']; C=D.iloc[r['candidates']]; row.update({name+'_compared':int(D.chance_value.notna().sum()),name+'_z':round(r['z'],1),name+'_candidates':len(C),name+'_claimed':bool(r['claimed'])})
                if on:
                    for _,c in C.iterrows():
                        sd=str(c.winning_pass).startswith('seed'); rows.append(dict(ranked=a,witness=b,form=c.form,meaning=nm.get(str(c.meaning),c.meaning),counterpart=c.counterpart_seeded if sd else c.counterpart))
            out.append(row); print(row,flush=True)
    o=pd.DataFrame(out); o.to_csv(_out+'_sym_fix.csv',index=False); pd.DataFrame(rows).to_csv(_out+'_sym_fix_candidates.csv',index=False); print(o.to_string(index=False)); n=o[o.kind=='new case']; up=int((n.on_candidates>n.off_candidates).sum()); cl=int(n.on_claimed.sum()); kp=int(o[o.kind=='kept case'].on_claimed.sum()); cc=int(o[o.kind=='control'].on_claimed.sum())
    print(f"Q1 Iranian pairs with more candidates under the repair {up} of 4 (needed 3), claimed {cl} (needed 1; without it {int(n.off_claimed.sum())}) | Q2 kept cases {kp} of 2 | Q3 controls claimed {cc} of 6 (needed 0) |",'GOAL MET' if up>=3 and cl>=1 and kp==2 and cc==0 else 'GOAL MISSED'); print('DONE')
