"""Old and middle-aged layers outside Uralic, with the claim rule, on pairs never run. FROZEN and committed before running.
Every counted success with an old layer so far is Uralic (sections 132 to 136). Here: nine pairs from other families where the handbooks
describe a large layer and a list of the donor or a close relative is in the series; nine unrelated pairs with no contact; six pairs of
distantly related Indo-European languages with no notable layer between them, where inherited words could be mistaken for a layer.
CASES Armenian with Persian; Albanian, Welsh, Breton with Latin; Romanian and Hungarian with Old Church Slavonic; Lezgian with Azerbaijani;
      Avar with Persian; Romani with Modern Greek.
UNRELATED Hawaiian, Seri with Persian; Maori, Tlingit with Latin; Tongan, Central Thai with Old Church Slavonic; Mapudungun, Shipibo-Conibo
      with Azerbaijani; Guarani with Modern Greek.
RELATED Lithuanian, Old Irish, Welsh, Albanian with Sanskrit; Latvian with Ancient Greek; Armenian with Old Irish.
Known sources for every run: English and Spanish. Claim = detected and ten candidates or more (section 136). A run in which fewer than 300
ranked words have a counterpart is void (unreadable spelling or too little overlap) and leaves the counts.
CHECKS Q1 at least two thirds of the valid cases claimed (and at least six valid). Q2 no unrelated control claimed. Q3 at most one related
control claimed. GOAL all three. Five of the nine cases pair two Indo-European languages, so Q3 says how far Q1 can be trusted there.
python run_old_layers_ids4.py <ids cldf folder> <out prefix> x x"""
import sys,os; _ids,_out,_wd=sys.argv[1:4]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/oldids4_tmp/'; os.makedirs(tmp,exist_ok=True); out=[]; rows=[]
    def lst(name):
        if name=='Proto-Germanic': return _wd+'/pgmc_tmp/pgmc.csv'
        d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    CASES=[('Armenian (Eastern variety)','Persian'),('Albanian (Tosk variety)','Latin'),('Welsh','Latin'),('Breton','Latin'),('Romanian','Old Church Slavonic'),('Hungarian','Old Church Slavonic'),('Lezgian','Azerbaijani'),('Avar','Persian'),('Romani','Modern Greek')]
    UNREL=[('Hawaiian','Persian'),('Maori','Latin'),('Tongan','Old Church Slavonic'),('Mapudungun','Azerbaijani'),('Seri','Persian'),('Tlingit','Latin'),('Central Thai','Old Church Slavonic'),('Guaraní','Modern Greek'),('Shipibo-Conibo','Azerbaijani')]
    REL=[('Lithuanian','Sanskrit'),('Old Irish','Sanskrit'),('Welsh','Sanskrit'),('Albanian (Tosk variety)','Sanskrit'),('Latvian','Ancient Greek'),('Armenian (Eastern variety)','Old Irish')]
    RUNS=[('case',a,b) for a,b in CASES]+[('unrelated',a,b) for a,b in UNREL]+[('related',a,b) for a,b in REL]
    KN=[lst(x) for x in ('English','Spanish')]
    for kind,a,b in RUNS:
        r=FL.main(lst(a),lst(b),KN,tmp+'o',quiet=True); D=r['data']; C=D.iloc[r['candidates']]; out.append(dict(kind=kind,ranked=a,witness=b,with_counterpart=int(D.chance_value.notna().sum()),detected=bool(r['detected']),z=round(r['z'],1),strict_list=len(r['borrowed']),candidates=len(C))); print(out[-1],flush=True)
        for _,c in C.iterrows(): rows.append(dict(ranked=a,witness=b,form=c.form,meaning=nm.get(str(c.meaning),c.meaning),counterpart=c.counterpart,chance_value=c.chance_value))
    o=pd.DataFrame(out); o['claimed']=o.detected&(o.candidates>=10); o['void']=o.with_counterpart<300; o.to_csv(_out+'_old_layers_ids4.csv',index=False); pd.DataFrame(rows).to_csv(_out+'_old_layers_ids4_candidates.csv',index=False)
    print(o[['kind','ranked','witness','with_counterpart','z','detected','candidates','claimed','void']].to_string(index=False)); v=o[~o.void]; q=lambda k: (int(v[v.kind==k].claimed.sum()),int((v.kind==k).sum())); q1,q2,q3=q('case'),q('unrelated'),q('related')
    print(f"Q1 cases claimed {q1[0]} of {q1[1]} (needed two thirds) | Q2 unrelated controls claimed {q2[0]} of {q2[1]} (needed 0) | Q3 related controls claimed {q3[0]} of {q3[1]} (at most 1) | void runs {int(o.void.sum())} |",'GOAL MET' if q1[0]*3>=q1[1]*2 and q1[1]>=6 and q2[0]==0 and q3[0]<=1 else 'GOAL MISSED'); print('DONE')
