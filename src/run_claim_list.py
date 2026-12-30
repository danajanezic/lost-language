"""A claim by the candidate list alone, on fresh pairs and fresh controls. FROZEN, committed and pushed before running.
Section 196: pairs whose smaller layer is 15 words or more are found about two times in three less often than they should be, and
several misses list 8 to 12 right words but stand under 4 deviations (Panare with Cofan: 12 candidates at 3.9). The candidate list is
itself cut where chance words would make up a tenth of it, and across this report's controls its length has been the cleaner mark:
no control of sections 185 to 196 (187 pairs) holds more than five candidates, while the deviation alone reached 6.2 on a control.
RULE NEW a layer is claimed if the present rule claims it (more than 4 deviations and seven candidates) OR the list holds EIGHT
candidates or more, whatever the deviation.
Counted after the fact on section 196: NEW claims 16 of 30 against 11, and 14 of the 18 pairs whose smaller side is 15 or more.
CASES 30 ordered pairs drawn with a fixed seed among the 15 lists of section 196's pool that show 15 candidates or more against Spanish
  itself, different families, not run in section 196 in either order, each list ranked at most twice; Spanish withheld, known source
  English.
CONTROLS 60 pairs: each of those 15 lists against four lists drawn with the same seed from Chechen, Lak, Avar, Kumyk, Andi, Rutul,
  Tsakhur, Archi (variety 1), Komi, Mari, Khanty, Erzya Mordvin; known source English.
CHECKS Q1 NEW claims at least 20 of the 30 pairs (two thirds). Q2 NEW claims no control. GOAL both; only then does NEW become the
  tool's rule.
REPORTED: what the present rule claims on the same runs.
Declared: the pool lists were seen in section 196 in other pairs; the rule was shaped on those; lists recur across pairs.
python run_claim_list.py <ids cldf folder> <out prefix> x x"""
import sys,os; _ids,_out=sys.argv[1:3]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/clist_tmp/'; os.makedirs(tmp,exist_ok=True)
    def lst(name):
        assert (il.Name==name).sum()==1,name; d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    POOL={'Panare':('Cariban',17),'Nahuatl (Sierra de Zacapoaxtla variety)':('Uto-Aztecan',7),'Chatino (Zacatepec variety)':('Otomanguean',42),'Cayapa':('Barbacoan',99),'Colorado':('Barbacoan',8),'Epena':('Chocoan',7),'Puinave':('Puinave',14),'Yanomámi':('Yanomamic',19),'Cofán':('Cofán',53),'Siona':('Tucanoan',16),'Trinitario':('Arawakan',18),'Ignaciano':('Arawakan',37),'Mosetén':('Mosetén',76),'Yaminahua':('Pano-Tacanan',48),'Cavineña':('Pano-Tacanan',20),'Tacana':('Pano-Tacanan',11),'Sanapaná (Enlhet dialect)':('Lengua-Mascoy',54),'Páez':('Páez',64),'Chipaya':('Uru-Chipaya',40),'Cayuvava':('Cayubaba',17)}
    CAU=['Chechen','Lak','Avar','Kumyk','Andi','Rutul','Tsakhur','Archi (variety 1)','Komi','Mari','Khanty','Erzya Mordvin']; EN=[lst('English')]
    DONE=[('Nahuatl (Sierra de Zacapoaxtla variety)', 'Puinave'), ('Chipaya', 'Cayapa'), ('Cavineña', 'Chipaya'), ('Cofán', 'Nahuatl (Sierra de Zacapoaxtla variety)'), ('Sanapaná (Enlhet dialect)', 'Cofán'), ('Cayuvava', 'Puinave'), ('Ignaciano', 'Chipaya'), ('Chipaya', 'Cofán'), ('Páez', 'Chipaya'), ('Chatino (Zacatepec variety)', 'Nahuatl (Sierra de Zacapoaxtla variety)'), ('Mosetén', 'Yaminahua'), ('Siona', 'Chipaya'), ('Puinave', 'Epena'), ('Colorado', 'Sanapaná (Enlhet dialect)'), ('Páez', 'Yanomámi'), ('Ignaciano', 'Nahuatl (Sierra de Zacapoaxtla variety)'), ('Cofán', 'Epena'), ('Trinitario', 'Cayapa'), ('Yanomámi', 'Colorado'), ('Sanapaná (Enlhet dialect)', 'Puinave'), ('Cayapa', 'Cofán'), ('Siona', 'Trinitario'), ('Cavineña', 'Nahuatl (Sierra de Zacapoaxtla variety)'), ('Panare', 'Chipaya'), ('Panare', 'Cofán'), ('Cayuvava', 'Cavineña'), ('Yanomámi', 'Sanapaná (Enlhet dialect)'), ('Epena', 'Chipaya'), ('Trinitario', 'Chipaya'), ('Chatino (Zacatepec variety)', 'Mosetén')]
    rng=np.random.default_rng(20270101); names=sorted(n for n in POOL if POOL[n][1]>=15); assert len(names)==15; pairs=[]; used={}
    while len(pairs)<30:
        a,b=rng.choice(names,2,replace=False); a,b=str(a),str(b)
        if POOL[a][0]==POOL[b][0] or (a,b) in pairs or (b,a) in pairs or (a,b) in DONE or (b,a) in DONE or used.get(a,0)>=2: continue
        pairs.append((a,b)); used[a]=used.get(a,0)+1
    ctrl=[(a,str(w)) for a in names for w in rng.choice(CAU,4,replace=False)]
    out=[]; rows=[]
    for kind,P in (('case',pairs),('control',ctrl)):
        for a,b in P:
            r=FL.main(lst(a),lst(b),EN,tmp+'o',quiet=True); D=r['data']; C=D.iloc[r['candidates']]; lo=min(POOL[a][1],POOL[b][1]) if kind=='case' else np.nan
            out.append(dict(kind=kind,ranked=a,witness=b,z=round(r['z'],1),candidates=len(C),claimed=bool(r['claimed']),new=bool(r['claimed'] or len(C)>=8),smaller_direct=lo)); print(out[-1],flush=True)
            if kind=='case':
                for _,c in C.iterrows(): rows.append(dict(ranked=a,witness=b,form=c.form,meaning=nm.get(str(c.meaning),c.meaning),counterpart=c.counterpart))
    o=pd.DataFrame(out); o.to_csv(_out+'_claim_list.csv',index=False); pd.DataFrame(rows).to_csv(_out+'_claim_list_candidates.csv',index=False); print(o.to_string(index=False)); c=o[o.kind=='case']; k=o[o.kind=='control']; q1=int(c.new.sum()); q2=int(k.new.sum())
    print(f"Q1 NEW claims {q1} of {len(c)} pairs (needed 20) | Q2 NEW claims {q2} of {len(k)} controls (needed 0) | GOAL {'MET' if q1>=20 and q2==0 else 'MISSED'} | reported: present rule claims {int(c.claimed.sum())} pairs and {int(k.claimed.sum())} controls; controls most candidates {int(k.candidates.max())}, largest deviation {k.z.max()}"); print('DONE')
