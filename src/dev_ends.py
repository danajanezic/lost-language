"""DEVELOPMENT, not a test. Does a cheaper word end help the absent-source case?
Section 182's short lists pair words that differ by an ending (Armenian zhamanak with Avar zaman). The scorer charges an unmatched sound at
a word's end .6 of its cost inside the word. Here the eight cases and ten controls of section 140 are run at .6, .3 and 0. No goal.
python dev_ends.py <ids cldf folder> <out prefix> x x"""
import sys,os; _ids,_out=sys.argv[1:3]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ip=pd.read_csv(_ids+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
    tmp=os.path.dirname(os.path.abspath(_out))+'/ends_tmp/'; os.makedirs(tmp,exist_ok=True); out=[]
    def lst(name):
        d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    AR='Armenian (Eastern variety)'; AL='Albanian (Tosk variety)'
    CASES=[('Hungarian','Romanian'),('Hungarian',AL),(AR,'Avar'),(AR,'Lezgian'),(AR,'Azerbaijani'),('Basque','Welsh'),('Basque','Breton'),('Basque',AL)]
    CTRL=[('Hawaiian','Hungarian'),('Maori',AR),('Tlingit','Basque'),('Seri','Avar'),('Mapudungun','Welsh'),('Tongan',AL),('Central Thai','Lezgian'),('Guaraní','Hungarian'),('Nenets','Basque'),('Selkup',AR)]
    KN=[lst('English'),lst('Spanish')]
    for e in (.6,.3,0.):
        FL.ENDS=e
        for kind,pairs in (('case',CASES),('control',CTRL)):
            for a,b in pairs:
                r=FL.main(lst(a),lst(b),KN,tmp+'o',quiet=True); out.append(dict(ends=e,kind=kind,ranked=a,witness=b,z=round(r['z'],1),candidates=len(r['candidates']),claimed=r['claimed'])); print(out[-1],flush=True)
    o=pd.DataFrame(out); o.to_csv(_out+'_dev_ends.csv',index=False); print(o.pivot_table(index=['kind','ranked','witness'],columns='ends',values='candidates',sort=False).to_string()); print(o.groupby(['ends','kind']).claimed.sum().to_string()); print('DONE')
