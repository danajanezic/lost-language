"""A length-matched shuffle for the detector, tested on the controls and cases on record. FROZEN and committed before running.
Five times the detector fired on a pair that listed nothing; only the ten-word rule kept those out. Development (dev_strat.py): frequent
meanings have short words in every language, so the real pairing puts short words against short ones more often than a shuffle that ignores
length, and the plain null is too low. Shuffling meanings only among ranked words of the same length lowered every deviation by a fifth to a
half, removed 3 of 4 false detections, and cost one borderline real detection (Finnish with Lithuanian, 5.7 to 4.6).
Here find_layer_strat.py (that one change) on every unrelated control pair of single witnesses run from the series' lists so far (59: sections
134, 136, 138, 150, 155) and every case the plain tool claimed there without --more (19: sections 134, 138, 150), known sources as in each.
The plain detector fired on 3 of these 59 controls (Khanty with Lithuanian, Mansi with Persian, Hawaiian with Aramaic).
CHECKS Q1 the detector alone fires on at most 1 of the 59 controls. Q2 at least 18 of the 19 cases are still claimed. GOAL both.
Not blind: three of the controls and four of the cases were in the development look.
python run_strat.py <ids cldf folder> <out prefix> <folder with pgmc_tmp/pgmc.csv> x"""
import sys,os; _ids,_out,_wd=sys.argv[1:4]
import find_layer_strat as FS
import numpy as np,pandas as pd
K1=('English','Spanish'); K2=('Russian','French','Spanish'); K0=()
CASES=[(a,b,K1) for a,b in (('Armenian (Eastern variety)','Persian'),('Welsh','Latin'),('Breton','Latin'),('Romanian','Old Church Slavonic'),('Hungarian','Old Church Slavonic'),('Lezgian','Azerbaijani'),('Avar','Persian'),('Romani','Modern Greek'))]+[(a,b,K2) for a,b in (('Finnish','Proto-Germanic'),('Estonian','Proto-Germanic'),('Northern Saami','Proto-Germanic'),('Estonian','Latvian'))]+[(a,b,K0) for a,b in (('Middle English','French'),('Yiddish','Ancient Aramaic'),('Rutul','Kumyk'),('Nahuatl (Sierra de Zacapoaxtla variety)','Catalan'),('Irish','Old English'),('Polish','Middle High German'),('Serbo-Croatian','Italian'))]
CON=[(a,b,K2) for a,b in (('Nenets','Lithuanian'),('Nenets','Ossetic'),('Selkup','Lithuanian'),('Selkup','Ossetic'),('Khanty','Lithuanian'),('Mansi','Lithuanian'))]+[(a,b,K2) for a in ('Nenets','Selkup','Khanty','Mansi') for b in ('Latvian','Sanskrit','Avestan','Persian','Proto-Germanic','Old Norse','Gothic')]+[(a,b,K1) for a,b in (('Hawaiian','Persian'),('Maori','Latin'),('Tongan','Old Church Slavonic'),('Mapudungun','Azerbaijani'),('Seri','Persian'),('Tlingit','Latin'),('Central Thai','Old Church Slavonic'),('Guaraní','Modern Greek'),('Shipibo-Conibo','Azerbaijani'))]+[(a,b,K0) for a,b in (('Páez','Tai Lü'),('Cayapa','Khinalug'),('Waorani','Marquesan'),('Aguaruna','Shan'),('Yagua','Ingush'),('Kaingáng','Rotuman'),('Ayoreo','Uncunwee'),('Pilagá','Sui'))]+[(a,'Ancient Aramaic',K0) for a in ('Hawaiian','Maori','Tlingit','Seri','Guaraní','Mapudungun','Central Thai','Nenets')]
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID
    tmp=os.path.dirname(os.path.abspath(_out))+'/runstrat_tmp/'; os.makedirs(tmp,exist_ok=True); out=[]
    def lst(name):
        if name=='Proto-Germanic': return _wd+'/pgmc_tmp/pgmc.csv'
        d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; f=d.Form.str.replace('ʁ','ʔ') if name=='Ancient Aramaic' else d.Form; fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'; pd.DataFrame(dict(form=f,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    assert len(CASES)==19 and len(CON)==59
    for kind,runs in (('control',CON),('case',CASES)):
        for a,b,kn in runs:
            r=FS.main(lst(a),lst(b),[lst(x) for x in kn],tmp+'o',quiet=True); out.append(dict(kind=kind,ranked=a,witness=b,z=round(r['z'],1),detected=bool(r['detected']),candidates=len(r['candidates']),claimed=bool(r['claimed']))); print(out[-1],flush=True)
    o=pd.DataFrame(out); o.to_csv(_out+'_strat.csv',index=False); c=o[o.kind=='control']; k=o[o.kind=='case']
    print(c[c.detected|(c.z>=4)].to_string(index=False)); print(k.to_string(index=False)); print(f"Q1 controls on which the detector fires {int(c.detected.sum())} of {len(c)} (at most 1; claimed {int(c.claimed.sum())}) | Q2 cases still claimed {int(k.claimed.sum())} of {len(k)} (at least 18) |",'GOAL MET' if c.detected.sum()<=1 and k.claimed.sum()>=18 else 'GOAL MISSED'); print('DONE')
