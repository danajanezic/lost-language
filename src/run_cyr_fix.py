"""A fault in how Cyrillic lists were read, and its repair, tested. FROZEN and committed before running.
FOUND while asking why Azerbaijani against Aramaic listed one word (section 155): the shared cleaning step reads the palochka of the
Daghestanian and Chechen orthographies (typed in the series as the Cyrillic letter І, a Latin capital I, or the palochka itself: 52,028
times in 93 lists) mostly as the VOWEL i, so that гІадат "custom" became "giadat"; and it drops seven letters of Azerbaijani Cyrillic
(ә, ү, ҹ, һ, ғ, ө, ҝ: 1,869 letters in a list of 1,761 words), so that ҹәннәт "paradise" became "nt". Every earlier run with such a list
compared damaged words. Between two Cyrillic lists the damage is the same on both sides and partly cancels; against any other witness it
only hurts.
REPAIR, in find_layer.py (CYR_FIX): the palochka is no sound of its own; the seven letters get their sounds.
TEST, every pair with the repair off and on, --more, no known source:
  CASES not claimed before or never run: Azerbaijani and Avar with Ancient Aramaic (section 155: 1 and 9 candidates); Azerbaijani, Lak,
    Lezgian and Chechen with Persian (their Persian and Arabic words; never run).
  CASES claimed before, which must stay: Lezgian with Azerbaijani; Avar with Persian (section 138).
  CONTROLS Mapudungun and Shipibo-Conibo with Azerbaijani; Cayapa with Khinalug; Yagua with Ingush; Seri with Avar; Central Thai with
    Lezgian; Hawaiian with Lak; Maori with Chechen.
CHECKS with the repair on: Q1 at least 5 of the 6 first cases claimed; Q2 both of the two others still claimed; Q3 no control claimed.
GOAL all three. The fault and the repair were found by looking at the letters, not at results of these pairs with the repair on.
python run_cyr_fix.py <ids cldf folder> <out prefix> x x"""
import sys,os; _ids,_out=sys.argv[1:3]
import find_layer as FL
import numpy as np,pandas as pd
A='Ancient Aramaic'
NEW=[('Azerbaijani',A),('Avar',A),('Azerbaijani','Persian'),('Lak','Persian'),('Lezgian','Persian'),('Chechen','Persian')]; KEPT=[('Lezgian','Azerbaijani'),('Avar','Persian')]
CON=[('Mapudungun','Azerbaijani'),('Shipibo-Conibo','Azerbaijani'),('Cayapa','Khinalug'),('Yagua','Ingush'),('Seri','Avar'),('Central Thai','Lezgian'),('Hawaiian','Lak'),('Maori','Chechen')]
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/cyr_tmp/'; os.makedirs(tmp,exist_ok=True); out=[]; rows=[]
    def lst(name):
        d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; f=d.Form.str.replace('ʁ','ʔ') if name==A else d.Form; fn=tmp+name.replace(' ','_')+'.csv'; pd.DataFrame(dict(form=f,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    for kind,runs in (('new case',NEW),('kept case',KEPT),('control',CON)):
        for a,b in runs:
            row=dict(kind=kind,ranked=a,witness=b)
            for name,on in (('off',False),('on',True)):
                FL.CYR_FIX=on; r=FL.main(lst(a),lst(b),[],tmp+'o',quiet=True,more=True); D=r['data']; C=D.iloc[r['candidates']]; row.update({name+'_compared':int(D.chance_value.notna().sum()),name+'_z':round(r['z'],1),name+'_candidates':len(C),name+'_claimed':bool(r['claimed'])})
                if on:
                    for _,c in C.iterrows():
                        sd=str(c.winning_pass).startswith('seed'); rows.append(dict(ranked=a,witness=b,form=c.form,meaning=nm.get(str(c.meaning),c.meaning),counterpart=c.counterpart_seeded if sd else c.counterpart))
            out.append(row); print(row,flush=True)
    o=pd.DataFrame(out); o.to_csv(_out+'_cyr_fix.csv',index=False); pd.DataFrame(rows).to_csv(_out+'_cyr_fix_candidates.csv',index=False); print(o.to_string(index=False)); q=lambda k,c: int(o[o.kind==k][c].sum())
    print(f"Q1 new cases claimed with the repair {q('new case','on_claimed')} of 6 (needed 5; without it {q('new case','off_claimed')}) | Q2 kept cases {q('kept case','on_claimed')} of 2 (needed 2) | Q3 controls claimed {q('control','on_claimed')} of 8 (needed 0; without it {q('control','off_claimed')}) |",'GOAL MET' if q('new case','on_claimed')>=5 and q('kept case','on_claimed')==2 and q('control','on_claimed')==0 else 'GOAL MISSED'); print('DONE')
