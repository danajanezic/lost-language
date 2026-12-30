"""Does --more (the tool learning the pair's own sound correspondences from its strict list) reach the old layers the plain run misses?
FROZEN and committed before running.
Plain runs claimed 12 of 18 old layers: 8 of 9 outside Uralic (section 138; Albanian with Latin missed with 3 candidates) and 4 of 9 Uralic
(section 134 under the claim rule; Finnish with Lithuanian missed with 6 candidates, the Iranian cases and Erzya not detected). The same 39
pairs are run again with --more, known sources as in their sections.
CHECKS Q1 with --more at least 13 of the 18 cases are claimed (one more than plain), and no case claimed plain is lost.
       Q2 with --more no unrelated control is claimed (9 of section 138, 6 of section 134).
       Q3 with --more at most 1 of the 6 related controls is claimed (plain: Lithuanian with Sanskrit).
GOAL all three. Not blind to the plain results; the --more runs are new. --more starts only where the strict list has ten words.
python run_old_layers_more.py <ids cldf folder> <out prefix> <folder with pgmc_tmp/pgmc.csv> x"""
import sys,os; _ids,_out,_wd=sys.argv[1:4]
import find_layer as FL
import numpy as np,pandas as pd
CASES1=[('Armenian (Eastern variety)','Persian'),('Albanian (Tosk variety)','Latin'),('Welsh','Latin'),('Breton','Latin'),('Romanian','Old Church Slavonic'),('Hungarian','Old Church Slavonic'),('Lezgian','Azerbaijani'),('Avar','Persian'),('Romani','Modern Greek')]
UNREL1=[('Hawaiian','Persian'),('Maori','Latin'),('Tongan','Old Church Slavonic'),('Mapudungun','Azerbaijani'),('Seri','Persian'),('Tlingit','Latin'),('Central Thai','Old Church Slavonic'),('Guaraní','Modern Greek'),('Shipibo-Conibo','Azerbaijani')]
REL1=[('Lithuanian','Sanskrit'),('Old Irish','Sanskrit'),('Welsh','Sanskrit'),('Albanian (Tosk variety)','Sanskrit'),('Latvian','Ancient Greek'),('Armenian (Eastern variety)','Old Irish')]
CASES2=[('Finnish','Proto-Germanic'),('Estonian','Proto-Germanic'),('Finnish','Lithuanian'),('Estonian','Latvian'),('Erzya Mordvin','Lithuanian'),('Northern Saami','Proto-Germanic'),('Udmurt','Ossetic'),('Komi','Ossetic'),('Hungarian','Ossetic')]
CON2=[('Nenets','Lithuanian'),('Nenets','Ossetic'),('Selkup','Lithuanian'),('Selkup','Ossetic'),('Khanty','Lithuanian'),('Mansi','Lithuanian')]
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID
    tmp=os.path.dirname(os.path.abspath(_out))+'/olmore_tmp/'; os.makedirs(tmp,exist_ok=True); out=[]
    def lst(name):
        if name=='Proto-Germanic': return _wd+'/pgmc_tmp/pgmc.csv'
        d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    K1=('English','Spanish'); K2=('Russian','French','Spanish')
    RUNS=[('case',a,b,K1) for a,b in CASES1]+[('unrelated',a,b,K1) for a,b in UNREL1]+[('related',a,b,K1) for a,b in REL1]+[('case',a,b,K2) for a,b in CASES2]+[('unrelated',a,b,K2) for a,b in CON2]
    for kind,a,b,kn in RUNS:
        row=dict(kind=kind,ranked=a,witness=b)
        for name,more in (('plain',False),('more',True)):
            r=FL.main(lst(a),lst(b),[lst(x) for x in kn],tmp+'o',quiet=True,more=more); row[name+'_z']=round(r['z'],1); row[name+'_candidates']=len(r['candidates']); row[name+'_claimed']=bool(r['claimed'])
            if more: row['strict_list']=len(r['borrowed']); row['seeded']=bool(r['data'].chance_value_seeded.notna().any())
        out.append(row); print(row,flush=True)
    o=pd.DataFrame(out); o.to_csv(_out+'_old_layers_more.csv',index=False); c=o[o.kind=='case']; q1=int(c.more_claimed.sum()); lost=int((c.plain_claimed&~c.more_claimed).sum()); q2=int(o[o.kind=='unrelated'].more_claimed.sum()); q3=int(o[o.kind=='related'].more_claimed.sum())
    print(o.to_string(index=False)); print(f"Q1 cases claimed with --more {q1} of {len(c)} (plain {int(c.plain_claimed.sum())}; needed 13, none lost: lost {lost}) | Q2 unrelated controls claimed {q2} of {int((o.kind=='unrelated').sum())} (needed 0) | Q3 related controls claimed {q3} of 6 (at most 1) | runs that seeded {int(o.seeded.sum())} of {len(o)} |",'GOAL MET' if q1>=13 and lost==0 and q2==0 and q3<=1 else 'GOAL MISSED'); print('DONE')
