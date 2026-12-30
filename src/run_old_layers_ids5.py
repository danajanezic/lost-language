"""A worn layer against several relatives of its source at once. FROZEN and committed before running.
Sections 133, 134: the Iranian words of Udmurt, Komi and Hungarian were not detected against Ossetic alone. The source of those words is no
single attested language; four relatives are in the series. Here the witness is ONE list holding all four (Sanskrit, Avestan, Persian,
Ossetic: the tool takes several counterparts for a meaning and its chance value allows for their number).
CASES Udmurt, Komi, Mari, Hungarian, Erzya Mordvin (handbooks: Indo-Iranian loans in all five, of several ages; some came through Turkic).
CONTROLS Nenets, Selkup, Basque, Hawaiian, Maori, Seri, Tlingit, Central Thai. REPORTED, not counted: Khanty, Mansi (a few old Iranian loans).
Known sources Russian, English, Spanish. Claim = detected and ten candidates or more.
CHECKS Q1 at least 3 of the 5 cases claimed. Q2 no control claimed. GOAL both.
python run_old_layers_ids5.py <ids cldf folder> <out prefix> x x"""
import sys,os; _ids,_out,_wd=sys.argv[1:4]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/oldids5_tmp/'; os.makedirs(tmp,exist_ok=True); out=[]; rows=[]
    def lst(name):
        if name=='Proto-Germanic': return _wd+'/pgmc_tmp/pgmc.csv'
        d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    def merged(names,tag):
        fn=tmp+tag+'.csv'; pd.concat([pd.read_csv(lst(x),dtype=str) for x in names]).drop_duplicates().to_csv(fn,index=False); return fn
    II=merged(['Sanskrit','Avestan','Persian','Ossetic'],'Indo-Iranian'); _l=lst; lst=lambda n: II if n=='Indo-Iranian' else _l(n)
    RUNS=[('case',a,'Indo-Iranian') for a in ('Udmurt','Komi','Mari','Hungarian','Erzya Mordvin')]+[('control',a,'Indo-Iranian') for a in ('Nenets','Selkup','Basque','Hawaiian','Maori','Seri','Tlingit','Central Thai')]+[('reported',a,'Indo-Iranian') for a in ('Khanty','Mansi')]
    KN=[_l(x) for x in ('Russian','English','Spanish')]
    for kind,a,b in RUNS:
        r=FL.main(lst(a),lst(b),KN,tmp+'o',quiet=True); D=r['data']; C=D.iloc[r['candidates']]; out.append(dict(kind=kind,ranked=a,witness=b,with_counterpart=int(D.chance_value.notna().sum()),detected=bool(r['detected']),z=round(r['z'],1),strict_list=len(r['borrowed']),candidates=len(C))); print(out[-1],flush=True)
        for _,c in C.iterrows(): rows.append(dict(ranked=a,witness=b,form=c.form,meaning=nm.get(str(c.meaning),c.meaning),counterpart=c.counterpart,chance_value=c.chance_value))
    o=pd.DataFrame(out); o['claimed']=o.detected&(o.candidates>=10); o.to_csv(_out+'_old_layers_ids5.csv',index=False); pd.DataFrame(rows).to_csv(_out+'_old_layers_ids5_candidates.csv',index=False)
    print(o[['kind','ranked','witness','with_counterpart','z','detected','candidates','claimed']].to_string(index=False)); q1=int(o[o.kind=='case'].claimed.sum()); q2=int(o[o.kind=='control'].claimed.sum())
    print(f"Q1 cases claimed {q1} of 5 (needed 3) | Q2 controls claimed {q2} of 8 (needed 0) |",'GOAL MET' if q1>=3 and q2==0 else 'GOAL MISSED'); print('DONE')
