"""Inheritance set aside by a close relative of the ranked language given as known source. FROZEN and committed before running.
Between related languages the tool claims common inheritance as readily as a borrowed layer (sections 138, 149, 150), and the share of basic
meanings does not separate them (section 149). Idea: the tool already has the means. A word the ranked language INHERITED it shares with its
own closest relatives; a word it BORROWED from the witness it does not (unless they borrowed it too). So give a close relative of the ranked
language (a sister, its ancestor or its descendant, closer to it than the witness is) as the known source. Its words are set aside, and
what the tool then claims against the witness should be borrowed.
INHERITED pairs, where no claim should remain (ranked, witness [known]):
  Lithuanian, Sanskrit [Latvian]; Old Norse, Gothic [Old English]; Avestan, Sanskrit [Persian]; Latin, Sanskrit [Italian];
  Ancient Greek, Sanskrit [Modern Greek]; Hawaiian, Maori [Marquesan]; Maori, Rapa Nui [Tuamotuan]; Finnish, Hungarian [Estonian];
  Finnish, Mansi [Estonian].
BORROWED layers between related languages, where the claim should remain:
  Middle English, French [Old English]; Irish, Old English [Old Irish]; Polish, Middle High German [Old Church Slavonic];
  Serbo-Croatian, Italian [Old Church Slavonic]; Romanian, Old Church Slavonic [Latin]; Romani, Modern Greek [Sanskrit];
  Welsh, Latin [Old Irish]; Breton, Latin [Old Irish].
Plain tool, that one known source. Claim = detected and ten candidates or more. Each pair also run with no known source, for comparison.
CHECKS Q1 at most 1 of the 9 inherited pairs claimed. Q2 at least 6 of the 8 borrowed layers claimed. GOAL both.
Declared: Old Irish took many of the Latin words that Welsh and Breton took, so those two may lose their layer to the known source; several
inherited pairs were not claimed even plain (section 149) and prove nothing either way; they are counted all the same.
python run_sister_known.py <ids cldf folder> <out prefix> x x"""
import sys,os; _ids,_out=sys.argv[1:3]
import find_layer as FL
import numpy as np,pandas as pd
O='Old Church Slavonic'
INH=[('Lithuanian','Sanskrit','Latvian'),('Old Norse','Gothic','Old English'),('Avestan','Sanskrit','Persian'),('Latin','Sanskrit','Italian'),('Ancient Greek','Sanskrit','Modern Greek'),('Hawaiian','Maori','Marquesan'),('Maori','Rapa Nui','Tuamotuan'),('Finnish','Hungarian','Estonian'),('Finnish','Mansi','Estonian')]
BOR=[('Middle English','French','Old English'),('Irish','Old English','Old Irish'),('Polish','Middle High German',O),('Serbo-Croatian','Italian',O),('Romanian',O,'Latin'),('Romani','Modern Greek','Sanskrit'),('Welsh','Latin','Old Irish'),('Breton','Latin','Old Irish')]
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/sister_tmp/'; os.makedirs(tmp,exist_ok=True); out=[]; rows=[]
    def lst(name):
        d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    for kind,runs in (('inherited',INH),('borrowed',BOR)):
        for a,b,k in runs:
            p=FL.main(lst(a),lst(b),[],tmp+'o',quiet=True); r=FL.main(lst(a),lst(b),[lst(k)],tmp+'o',quiet=True); D=r['data']; C=D.iloc[r['candidates']]
            out.append(dict(kind=kind,ranked=a,witness=b,known=k,plain_z=round(p['z'],1),plain_candidates=len(p['candidates']),plain_claimed=bool(p['claimed']),z=round(r['z'],1),candidates=len(C),claimed=bool(r['claimed']))); print(out[-1],flush=True)
            for _,c in C.iterrows(): rows.append(dict(kind=kind,ranked=a,witness=b,form=c.form,meaning=nm.get(str(c.meaning),c.meaning),counterpart=c.counterpart))
    o=pd.DataFrame(out); o.to_csv(_out+'_sister_known.csv',index=False); pd.DataFrame(rows).to_csv(_out+'_sister_known_candidates.csv',index=False); print(o.to_string(index=False)); q1=int(o[o.kind=='inherited'].claimed.sum()); q2=int(o[o.kind=='borrowed'].claimed.sum())
    print(f"Q1 inherited pairs claimed with the relative known {q1} of 9 (at most 1; plain {int(o[o.kind=='inherited'].plain_claimed.sum())}) | Q2 borrowed layers claimed {q2} of 8 (at least 6; plain {int(o[o.kind=='borrowed'].plain_claimed.sum())}) |",'GOAL MET' if q1<=1 and q2>=6 else 'GOAL MISSED'); print('DONE')
