"""Distinct candidate words across four SMALL witnesses. FROZEN, committed and pushed before running.
Sections 196 and 197: through one other borrower a middle-sized layer is found less than half the time, because one pair shares only
a few of its words; pooling the witnesses into one list made it worse (section 189). A third way to use several witnesses: run each
alone, then count the DISTINCT ranked words that are candidates against any of them. Each candidate list is cut where chance words
would make up a tenth of it, so the union stays mostly true words, and different witnesses show different words of the layer.
Development on the saved lists of section 190 (8 cases, 8 controls, four witnesses each): cases 10 to 53 distinct words, controls 0 to 4.
RULE UNION a layer is said to be there if the four candidate lists together hold EIGHT or more distinct ranked words.
The hard regime is tested on purpose: small witnesses.
RANKED the 20 lists of section 196's pool (each claimed against Spanish itself).
WITNESSES for each ranked list, four drawn with a fixed seed from the 11 pool lists that show only 7 to 20 candidates against Spanish
  itself (Panare, Nahuatl, Colorado, Epena, Puinave, Yanomami, Siona, Trinitario, Cavinena, Tacana, Cayuvava), of families other than
  the ranked list's and than each other's. Spanish withheld; known source English.
CONTROLS each ranked list against four lists drawn with the same seed from Chechen, Lak, Avar, Kumyk, Andi, Rutul, Tsakhur, Archi
  (variety 1), Komi, Mari, Khanty, Erzya Mordvin; UNION by the same rule.
CHECKS Q1 UNION says a layer for at least 14 of the 20 ranked lists. Q2 for no control. GOAL both.
REPORTED: how many ranked lists get a claim from some single witness (sections 190 to 194's rule), expected to be few here.
Declared: some pairs were run in sections 196 and 197 and the lists are all known; what is new is the count and the small witnesses.
The four control witnesses may be neighbours of each other; distinct ranked words are counted, so a resemblance repeated across them
counts once.
python run_union.py <ids cldf folder> <out prefix> x x"""
import sys,os; _ids,_out=sys.argv[1:3]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/union_tmp/'; os.makedirs(tmp,exist_ok=True)
    def lst(name):
        assert (il.Name==name).sum()==1,name; d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    POOL={'Panare':('Cariban',17),'Nahuatl (Sierra de Zacapoaxtla variety)':('Uto-Aztecan',7),'Chatino (Zacatepec variety)':('Otomanguean',42),'Cayapa':('Barbacoan',99),'Colorado':('Barbacoan',8),'Epena':('Chocoan',7),'Puinave':('Puinave',14),'Yanomámi':('Yanomamic',19),'Cofán':('Cofán',53),'Siona':('Tucanoan',16),'Trinitario':('Arawakan',18),'Ignaciano':('Arawakan',37),'Mosetén':('Mosetén',76),'Yaminahua':('Pano-Tacanan',48),'Cavineña':('Pano-Tacanan',20),'Tacana':('Pano-Tacanan',11),'Sanapaná (Enlhet dialect)':('Lengua-Mascoy',54),'Páez':('Páez',64),'Chipaya':('Uru-Chipaya',40),'Cayuvava':('Cayubaba',17)}
    CAU=['Chechen','Lak','Avar','Kumyk','Andi','Rutul','Tsakhur','Archi (variety 1)','Komi','Mari','Khanty','Erzya Mordvin']; EN=[lst('English')]
    rng=np.random.default_rng(20270102); names=sorted(POOL); small=sorted(n for n in POOL if 7<=POOL[n][1]<=20); assert len(small)==11
    def draw(a):
        while True:
            w=[str(x) for x in rng.choice(small,4,replace=False)]; fam=[POOL[x][0] for x in w]
            if a not in w and POOL[a][0] not in fam and len(set(fam))==4: return w
    WIT={a:draw(a) for a in names}; CON={a:[str(x) for x in rng.choice(CAU,4,replace=False)] for a in names}
    out=[]; rows=[]
    for kind,W in (('case',WIT),('control',CON)):
        for a in names:
            words=set(); single=0; per=[]
            for b in W[a]:
                r=FL.main(lst(a),lst(b),EN,tmp+'o',quiet=True); D=r['data']; C=D.iloc[r['candidates']]; single+=int(r['claimed']); per.append(len(C))
                for _,c in C.iterrows(): words.add((c.form,str(c.meaning))); rows.append(dict(kind=kind,ranked=a,witness=b,form=c.form,meaning=nm.get(str(c.meaning),c.meaning),counterpart=c.counterpart))
            out.append(dict(kind=kind,ranked=a,witnesses='; '.join(W[a]),per_witness=' '.join(map(str,per)),single_claims=single,union=len(words),said=len(words)>=8,direct=POOL[a][1])); print(out[-1],flush=True)
    o=pd.DataFrame(out); o.to_csv(_out+'_union.csv',index=False); pd.DataFrame(rows).to_csv(_out+'_union_candidates.csv',index=False); print(o.drop(columns='witnesses').to_string(index=False)); c=o[o.kind=='case']; k=o[o.kind=='control']; q1=int(c.said.sum()); q2=int(k.said.sum())
    print(f"Q1 UNION says {q1} of 20 (needed 14) | Q2 controls said {q2} of 20 (needed 0) | GOAL {'MET' if q1>=14 and q2==0 else 'MISSED'} | reported: ranked lists with a single-witness claim {int((c.single_claims>0).sum())} of 20, controls {int((k.single_claims>0).sum())}; controls largest union {int(k.union.max())}"); print('DONE')
