"""DEVELOPMENT look, no goal, on section 168's pairs: how strictly should a known source set words aside when it is the ranked language's own
close relative? The tool sets a word aside only at a chance value of .05 against the known list. For taking inheritance out, a looser level
might serve: .2, .5, and 1.0 (every word with any counterpart in the relative's list at all that is its best... i.e. everything comparable).
SECOND LOOK: the same with words whose meaning the relative lacks set aside as well (KNOWN_COVER), levels .2 and .5.
python dev_known_level.py <ids cldf folder> <out prefix> x x"""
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
            row=dict(kind=kind,ranked=a,witness=b,known=k)
            for lv in (.2,.5):
                FL.KNOWN_LEVEL=lv; FL.KNOWN_COVER=True; r=FL.main(lst(a),lst(b),[lst(k)],tmp+'o',quiet=True); row[f'z_{lv}']=round(r['z'],1); row[f'cand_{lv}']=len(r['candidates']); row[f'claimed_{lv}']=bool(r['claimed'])
            out.append(row); print(row,flush=True)
    o=pd.DataFrame(out); o.to_csv(_out+'_known_level_cover.csv',index=False)
    for lv in (.2,.5): print(f"level {lv}: inherited pairs claimed {int(o[o.kind=='inherited'][f'claimed_{lv}'].sum())} of 9 | borrowed layers claimed {int(o[o.kind=='borrowed'][f'claimed_{lv}'].sum())} of 8 | candidates inherited {int(o[o.kind=='inherited'][f'cand_{lv}'].sum())}, borrowed {int(o[o.kind=='borrowed'][f'cand_{lv}'].sum())}")
    print(o[['ranked','witness']+[f'cand_{lv}' for lv in (.2,.5)]].to_string(index=False)); print('DONE')
