"""DEVELOPMENT, not a test. A null of its own for the union count (section 198).
Section 198's union of candidate words flagged a control on chance pairs. Idea: give each ranked list its own null. The ranked list's
meanings are shuffled among its words (the words stay, their meanings are permuted), the four witnesses are run again, and the union is
counted; three shuffles. A list whose words resemble many things by chance (long forms with prefixes) should then show a high union
under shuffling too. Run here for three controls of section 198 (union 10, 7, 7) and five of its cases with the smallest unions that
passed (8 to 11). Printed: the real union and the three shuffled ones. No goal.
python dev_union_null.py <ids cldf folder> <out prefix> <results folder> x"""
import sys,os; _ids,_out,_res=sys.argv[1:4]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ip=pd.read_csv(_ids+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
    tmp=os.path.dirname(os.path.abspath(_out))+'/unull_tmp/'; os.makedirs(tmp,exist_ok=True)
    def frame(name):
        assert (il.Name==name).sum()==1,name; d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; return pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().reset_index(drop=True)
    def lst(name,shuffle=None):
        d=frame(name); fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+('' if shuffle is None else f'_s{shuffle}')+'.csv'
        if shuffle is not None: d['meaning']=np.random.default_rng(1000+shuffle).permutation(d.meaning.values)
        d.to_csv(fn,index=False); return fn
    U=pd.read_csv(_res+'/union.csv'); EN=[lst('English')]
    PICK=[('control','Nahuatl (Sierra de Zacapoaxtla variety)'),('control','Mosetén'),('control','Yanomámi'),('case','Puinave'),('case','Trinitario'),('case','Chatino (Zacatepec variety)'),('case','Epena'),('case','Colorado')]
    def union(a,ws,shuffle=None):
        words=set(); fa=lst(a,shuffle)
        for b in ws:
            r=FL.main(fa,lst(b),EN,tmp+'o',quiet=True); D=r['data']
            for _,c in D.iloc[r['candidates']].iterrows(): words.add((c.form,str(c.meaning)))
        return len(words)
    out=[]
    for kind,a in PICK:
        ws=U[(U.kind==kind)&(U.ranked==a)].witnesses.iloc[0].split('; '); row=dict(kind=kind,ranked=a,real=union(a,ws)); 
        for s in range(3): row[f'shuffled_{s+1}']=union(a,ws,s)
        out.append(row); print(row,flush=True)
    pd.DataFrame(out).to_csv(_out+'_dev_union_null.csv',index=False); print(pd.DataFrame(out).to_string(index=False)); print('DONE')
