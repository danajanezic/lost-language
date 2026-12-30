"""Both lists chosen by what they show: pairs of visible borrowers, source withheld. FROZEN, committed and pushed before running.
Section 195: the conditional claim has two conditions; a pair is a fair case only if BOTH lists hold a layer the tool can see with the
source in hand. Sections 192 and 193 established, with Spanish on the table, which lists of the Americas the tool claims a Spanish
layer in. Those 20 lists are the pool (family in brackets; candidates against Spanish itself):
  Panare [Cariban] 17, Nahuatl (Sierra de Zacapoaxtla variety) [Uto-Aztecan] 7, Chatino (Zacatepec variety) [Otomanguean] 42,
  Cayapa [Barbacoan] 99, Colorado [Barbacoan] 8, Epena [Chocoan] 7, Puinave [Puinave] 14, Yanomami [Yanomamic] 19, Cofan [Cofan] 53,
  Siona [Tucanoan] 16, Trinitario [Arawakan] 18, Ignaciano [Arawakan] 37, Moseten [Moseten] 76, Yaminahua [Pano-Tacanan] 48,
  Cavinena [Pano-Tacanan] 20, Tacana [Pano-Tacanan] 11, Sanapana (Enlhet dialect) [Lengua-Mascoy] 54, Paez [Paez] 64,
  Chipaya [Uru-Chipaya] 40, Cayuvava [Cayubaba] 17.
  (The four fixed witnesses of sections 189 to 193 are left out, so that no pair here has been run before.)
CASES 30 ordered pairs (ranked, witness) drawn with a fixed seed among pool lists of different families, each list ranked at most twice.
  Known source English; no Spanish or other Romance list given. Each pair is ONE run; claimed = the tool's rule (section 185).
CONTROLS the 30 ranked lists of those pairs, each against one list of the Caucasus drawn with the same seed from Chechen, Lak, Avar,
  Kumyk, Andi, Rutul, Tsakhur, Archi (variety 1); known source English.
CHECKS Q1 at least 20 of the 30 pairs claimed. Q2 no control claimed. GOAL both.
REPORTED: claims by the smaller of the two lists' candidate counts against Spanish (under 15, 15 to 39, 40 and more).
Declared: this is the pair-by-pair measure, stricter than "one of four witnesses" (sections 190 to 194); pairs that hold few Spanish
words on one side (7 or 8 against Spanish itself) are in the pool because the tool claims them, and are expected to fail more often;
neighbouring lists may share local words that are not Spanish; a list occurs in several pairs, so the 30 are not independent.
python run_both_visible.py <ids cldf folder> <out prefix> x x"""
import sys,os; _ids,_out=sys.argv[1:3]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/both_tmp/'; os.makedirs(tmp,exist_ok=True)
    def lst(name):
        assert (il.Name==name).sum()==1,name; d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    POOL={'Panare':('Cariban',17),'Nahuatl (Sierra de Zacapoaxtla variety)':('Uto-Aztecan',7),'Chatino (Zacatepec variety)':('Otomanguean',42),'Cayapa':('Barbacoan',99),'Colorado':('Barbacoan',8),'Epena':('Chocoan',7),'Puinave':('Puinave',14),'Yanomámi':('Yanomamic',19),'Cofán':('Cofán',53),'Siona':('Tucanoan',16),'Trinitario':('Arawakan',18),'Ignaciano':('Arawakan',37),'Mosetén':('Mosetén',76),'Yaminahua':('Pano-Tacanan',48),'Cavineña':('Pano-Tacanan',20),'Tacana':('Pano-Tacanan',11),'Sanapaná (Enlhet dialect)':('Lengua-Mascoy',54),'Páez':('Páez',64),'Chipaya':('Uru-Chipaya',40),'Cayuvava':('Cayubaba',17)}
    CAU=['Chechen','Lak','Avar','Kumyk','Andi','Rutul','Tsakhur','Archi (variety 1)']; EN=[lst('English')]
    rng=np.random.default_rng(20261231); names=sorted(POOL); pairs=[]; used={}
    while len(pairs)<30:
        a,b=rng.choice(names,2,replace=False); a,b=str(a),str(b)
        if POOL[a][0]==POOL[b][0] or (a,b) in pairs or (b,a) in pairs or used.get(a,0)>=2: continue
        pairs.append((a,b)); used[a]=used.get(a,0)+1
    ctrl=[(a,str(rng.choice(CAU))) for a,_ in pairs]
    out=[]; rows=[]
    for kind,P in (('case',pairs),('control',ctrl)):
        for a,b in P:
            r=FL.main(lst(a),lst(b),EN,tmp+'o',quiet=True); D=r['data']; C=D.iloc[r['candidates']]; lo=min(POOL[a][1],POOL[b][1]) if kind=='case' else np.nan
            out.append(dict(kind=kind,ranked=a,witness=b,z=round(r['z'],1),candidates=len(C),claimed=bool(r['claimed']),smaller_direct=lo)); print(out[-1],flush=True)
            if kind=='case':
                for _,c in C.iterrows(): rows.append(dict(ranked=a,witness=b,form=c.form,meaning=nm.get(str(c.meaning),c.meaning),counterpart=c.counterpart))
    o=pd.DataFrame(out); o.to_csv(_out+'_both_visible.csv',index=False); pd.DataFrame(rows).to_csv(_out+'_both_visible_candidates.csv',index=False); print(o.to_string(index=False)); c=o[o.kind=='case'].copy(); q1=int(c.claimed.sum()); q2=int(o[o.kind=='control'].claimed.sum())
    c['band']=pd.cut(c.smaller_direct,[0,14,39,1000],labels=['under 15','15 to 39','40 and more']); print(c.groupby('band',observed=True).claimed.agg(['sum','count']).to_string())
    print(f"Q1 pairs claimed {q1} of 30 (needed 20) | Q2 controls claimed {q2} of 30 (needed 0) | GOAL {'MET' if q1>=20 and q2==0 else 'MISSED'}"); print('DONE')
