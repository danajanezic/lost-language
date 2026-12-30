"""DEVELOPMENT, not a test. Words confirmed by two witnesses.
Section 190: with four witnesses tried one by one, half of the ranked lists stay under the claim. A different use of several witnesses:
a ranked word whose chance value is small against TWO unrelated witnesses at once is far less likely by chance than one small value.
The 64 runs of section 190 are repeated and each ranked word's chance value against each witness is kept. Printed per ranked list, cases
and controls: the number of words with a chance value of .01 or less (and .02, .05) against at least two of the four witnesses. No goal.
python dev_two_witness.py <ids cldf folder> <out prefix> x x"""
import sys,os; _ids,_out=sys.argv[1:3]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/twow_tmp/'; os.makedirs(tmp,exist_ok=True); out=[]; rows=[]
    def frame(name):
        assert (il.Name==name).sum()==1,name; d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; return pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna()
    def lst(names,tag=None):
        names=[names] if isinstance(names,str) else list(names); fn=tmp+(tag or names[0]).replace(' ','_')+'.csv'; pd.concat([frame(n) for n in names]).to_csv(fn,index=False); return fn
    SA=['Mapudungun','Yagua','Toba','Guaraní']; CA=['Chechen','Lak','Avar','Kumyk']
    G1=['Tacana','Chipaya','Itonama','Cayuvava','Páez','Ayoreo']; G2=['Mansi','Erzya Mordvin']
    EN=[lst('English')]; ES=[lst('English'),lst('Spanish')]
    RUNS=[('case',a,w,[w],EN) for a in G1 for w in SA]+[('case',a,w,[w],ES) for a in G2 for w in CA]+[('control',a,w,[w],EN) for a in G1 for w in CA]+[('control',a,w,[w],EN) for a in G2 for w in SA]
    keep={}
    for kind,a,wn,ws,KN in RUNS:
        r=FL.main(lst(a),lst(ws),KN,tmp+'o',quiet=True); D=r['data']; keep.setdefault((kind,a),{})[wn]=D.chance_value.values; keep[(kind,a)]['_form']=D.form.values; keep[(kind,a)]['_meaning']=D.meaning.values; print(kind,a,wn,round(r['z'],1),len(r['candidates']),flush=True)
    res=[]; rows=[]
    for (kind,a),d in keep.items():
        P=np.array([d[w] for w in d if not w.startswith('_')],float); row=dict(kind=kind,ranked=a,words=P.shape[1])
        for lv in (.01,.02,.05): row[f'two_at_{lv}']=int(((P<=lv).sum(0)>=2).sum())
        row['three_at_.05']=int(((P<=.05).sum(0)>=3).sum()); res.append(row)
        for j in np.where((P<=.02).sum(0)>=2)[0]: rows.append(dict(kind=kind,ranked=a,form=d['_form'][j],meaning=nm.get(str(d['_meaning'][j]),d['_meaning'][j]),values=' '.join(f'{x:.3f}' for x in P[:,j])))
    o=pd.DataFrame(res); o.to_csv(_out+'_dev_two_witness.csv',index=False); pd.DataFrame(rows).to_csv(_out+'_dev_two_witness_words.csv',index=False); print(o.to_string(index=False)); print('DONE')
