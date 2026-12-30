"""DEVELOPMENT, not a test. Inherited or borrowed, second try: the words OUTSIDE the candidate list.
Idea: a borrowed layer between unrelated languages is a sharp set and the rest of the list compares at chance; between related languages the
rest still holds weaker cognates. TAIL = among compared words that are not candidates, the share with chance value .10 or less (chance gives
about .10); TAILB the same over basic meanings only. Printed for the 24 pairs of section 149, whose truth is known. No goal.
python dev_tail.py <ids cldf folder> <out prefix> <uralex cldf folder> x"""
import sys,os; _ids,_out,_ur=sys.argv[1:4]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID
    up=pd.read_csv(_ur+'/parameters.csv',dtype=str); basic=set(up[(up.Swadesh207=='yes')|(up.Leipzig_Jakarta=='yes')].Concepticon_ID.dropna().astype(str))
    tmp=os.path.dirname(os.path.abspath(_out))+'/tail_tmp/'; os.makedirs(tmp,exist_ok=True); out=[]
    def lst(name):
        d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    B=[('Finnish','Swedish'),('Estonian','Latvian'),('Komi','Russian'),('Mari','Russian'),('Udmurt','Russian'),('Chechen','Russian'),('Hungarian','German'),('Northern Saami','Swedish'),('Basque','Spanish'),('Basque','Latin'),('Central Thai','Sanskrit'),('Hungarian','Latin')]
    H=[('Latin','Sanskrit'),('Ancient Greek','Sanskrit'),('Gothic','Sanskrit'),('Avestan','Sanskrit'),('Old Norse','Gothic'),('Hawaiian','Maori'),('Tongan','Rapa Nui'),('Finnish','Hungarian'),('Finnish','Mansi'),('Lithuanian','Latin'),('Gothic','Ancient Greek'),('Lithuanian','Ancient Greek')]
    en=lst('English')
    for truth,pairs in (('borrowed',B),('inherited',H)):
        for a,b in pairs:
            r=FL.main(lst(a),lst(b),[en],tmp+'o',quiet=True); D=r['data'].reset_index(drop=True); E=D[D.chance_value.notna()]; R=E[~E.index.isin(set(r['candidates']))]; Rb=R[R.meaning.astype(str).isin(basic)]
            out.append(dict(truth=truth,ranked=a,witness=b,claimed=r['claimed'],cand=len(r['candidates']),rest=len(R),tail10=round((R.chance_value<=.10).mean(),3),tail02=round((R.chance_value<=.02).mean(),3),nbasic=len(Rb),tailb10=round((Rb.chance_value<=.10).mean(),3))); print(out[-1],flush=True)
    o=pd.DataFrame(out); o.to_csv(_out+'_dev_tail.csv',index=False); print(o.to_string(index=False)); print('DONE')
