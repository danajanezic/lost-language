"""DEVELOPMENT look, no goal, on pairs already seen in section 140: does one witness list holding SEVERAL unrelated borrowers of the same absent
source do better than each borrower alone? Armenian against Avar, Lezgian and Azerbaijani in one list; Hungarian against Romanian and Albanian;
Basque against Welsh, Breton and Albanian (French added to the known sources, the lesson of section 140). Three far languages against the
same lists for comparison.
python dev_merged_borrowers.py <ids cldf folder> <out prefix> x x"""
import sys,os; _ids,_out=sys.argv[1:3]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/devmb_tmp/'; os.makedirs(tmp,exist_ok=True)
    def lst(name):
        d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    def merged(names,tag):
        fn=tmp+tag+'.csv'; pd.concat([pd.read_csv(lst(x),dtype=str) for x in names]).drop_duplicates().to_csv(fn,index=False); return fn
    A='Armenian (Eastern variety)'; AL='Albanian (Tosk variety)'; W={'P':merged(['Avar','Lezgian','Azerbaijani'],'P'),'S':merged(['Romanian',AL],'S'),'L':merged(['Welsh','Breton',AL],'L')}
    for a,w in ((A,'P'),('Hungarian','S'),('Basque','L'),('Hawaiian','P'),('Tlingit','S'),('Nenets','L'),('Maori','L'),('Seri','P'),('Selkup','S')):
        r=FL.main(lst(a),W[w],[lst(x) for x in ('English','Spanish','French')],tmp+'o',quiet=True); D=r['data']; C=D.iloc[r['candidates']]
        print(a,w,f"z {r['z']:.1f} detected {r['detected']} candidates {len(C)} claimed {r['claimed']}",flush=True); print('   ','; '.join(f'{f}~{g}' for f,g in zip(C.form,C.counterpart))[:700],flush=True)
    print('DONE')
