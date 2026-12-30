"""An absent source and SEVERAL unrelated borrowers in one witness list, on configurations never run. FROZEN and committed before running.
Section 140: two borrowers compared one to one reach an old absent source in 3 of 8 cases. Development (dev_merged_borrowers.py): with three
borrowers in one witness list Armenian went from 4.0, 2.5 and 4.5 deviations to 9.0 and a claim, Hungarian from 6.0 to 12.6. Here the same
on fresh configurations: a ranked language against one list holding three other borrowers of the same source, none related to the ranked
language except as declared, the source and its family withheld.
CASES (ranked: witnesses; the absent source by the handbooks)
  Chechen: Armenian, Albanian, Udmurt.  Lak: Armenian, Albanian, Mari.  Mari: Armenian, Albanian, Avar.  Dargwa: Armenian, Romanian, Udmurt.
  Albanian: Armenian, Lezgian, Mari.     (all five: Persian, Arabic and Turkic words of the Islamic world)
  Komi: Hungarian, Romanian, Albanian.   Romanian: Hungarian, Komi, Estonian.   (Slavic)
  Welsh: Basque, Albanian, Hungarian.    (Latin)
  Declared: Albanian is distantly related to Armenian and to Welsh (section 138: such pairs were not claimed, one exception); Romanian and
  Hungarian are in direct contact.
CONTROLS one far language against each of the eight witness lists: Hawaiian, Maori, Tongan, Tlingit, Seri, Mapudungun, Guarani, Central Thai.
Known sources English and Spanish. Claim = detected and ten candidates or more.
CHECKS Q1 at least 5 of the 8 cases claimed. Q2 no control claimed. GOAL both. The lists are then read by eye for whether the absent source,
and not direct contact, is what they hold; that reading is reported, not counted.
python run_merged_borrowers.py <ids cldf folder> <out prefix> x x"""
import sys,os; _ids,_out=sys.argv[1:3]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/mb_tmp/'; os.makedirs(tmp,exist_ok=True)
    def lst(name):
        d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    def merged(names,tag):
        fn=tmp+tag+'.csv'; pd.concat([pd.read_csv(lst(x),dtype=str) for x in names]).drop_duplicates().to_csv(fn,index=False); return fn
    A='Armenian (Eastern variety)'; AL='Albanian (Tosk variety)'
    CASES=[('Chechen',[A,AL,'Udmurt']),('Lak',[A,AL,'Mari']),('Mari',[A,AL,'Avar']),(AL,[A,'Lezgian','Mari']),('Dargwa',[A,'Romanian','Udmurt']),('Komi',['Hungarian','Romanian',AL]),('Romanian',['Hungarian','Komi','Estonian']),('Welsh',['Basque',AL,'Hungarian'])]
    CON=['Hawaiian','Maori','Tongan','Tlingit','Seri','Mapudungun','Guaraní','Central Thai']; KN=[lst(x) for x in ('English','Spanish')]; out=[]; rows=[]
    for n,(a,ws) in enumerate(CASES):
        w=merged(ws,f'W{n}')
        for kind,x in (('case',a),('control',CON[n])):
            r=FL.main(lst(x),w,KN,tmp+'o',quiet=True); D=r['data']; C=D.iloc[r['candidates']]; out.append(dict(kind=kind,ranked=x,witness=' + '.join(ws),z=round(r['z'],1),detected=bool(r['detected']),candidates=len(C),claimed=bool(r['claimed']))); print(out[-1],flush=True)
            for _,c in C.iterrows(): rows.append(dict(ranked=x,witness=' + '.join(ws),form=c.form,meaning=nm.get(str(c.meaning),c.meaning),counterpart=c.counterpart,chance_value=c.chance_value))
    o=pd.DataFrame(out); o.to_csv(_out+'_merged_borrowers.csv',index=False); pd.DataFrame(rows).to_csv(_out+'_merged_borrowers_candidates.csv',index=False); print(o.to_string(index=False)); q1=int(o[o.kind=='case'].claimed.sum()); q2=int(o[o.kind=='control'].claimed.sum())
    print(f"Q1 cases claimed {q1} of 8 (needed 5) | Q2 controls claimed {q2} of 8 (needed 0) |",'GOAL MET' if q1>=5 and q2==0 else 'GOAL MISSED'); print('DONE')
