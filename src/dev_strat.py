"""DEVELOPMENT look, no goal: why does the detector fire on pairs that list nothing? Five such runs are on record (Hawaiian with Aramaic 9.4
deviations, Latvian with Ancient Greek 6.5, Mansi with Persian 5.6, Khanty with Lithuanian 5.2, Kanuri with two far witnesses 5.7), all kept
out only by the ten-word rule. Guess: in every language frequent meanings have short words, so under the real pairing a short word meets short
counterparts more often than under a shuffle that ignores length, and short against short scores high by chance. find_layer_strat.py shuffles
meanings only among words of the same length. Here both versions on four of those false detections and on six real layers.
python dev_strat.py <ids cldf folder> <out prefix> x x"""
import sys,os; _ids,_out=sys.argv[1:3]; _av=list(sys.argv)
import find_layer as FL
sys.argv=list(_av)
import find_layer_strat as FS
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID
    tmp=os.path.dirname(os.path.abspath(_out))+'/strat_tmp/'; os.makedirs(tmp,exist_ok=True)
    def lst(name):
        d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; f=d.Form.str.replace('ʁ','ʔ') if name=='Ancient Aramaic' else d.Form; fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'; pd.DataFrame(dict(form=f,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    R=('Russian','French','Spanish'); E=('English','Spanish')
    for kind,a,b,kn in (('false',"Hawaiian",'Ancient Aramaic',()),('false','Latvian','Ancient Greek',E),('false','Mansi','Persian',R),('false','Khanty','Lithuanian',R),
                        ('real','Avar','Ancient Aramaic',()),('real','Azerbaijani','Ancient Aramaic',()),('real','Welsh','Latin',E),('real','Albanian (Tosk variety)','Latin',E),('real','Finnish','Lithuanian',R),('real','Hungarian','Old Church Slavonic',E)):
        r0=FL.main(lst(a),lst(b),[lst(x) for x in kn],tmp+'o',quiet=True); r1=FS.main(lst(a),lst(b),[lst(x) for x in kn],tmp+'o',quiet=True)
        print(f"{kind:5s} {a:24s} {b:20s} plain: {r0['z']:5.1f} sd, detected {r0['detected']}, candidates {len(r0['candidates'])} | by length: {r1['z']:5.1f} sd, detected {r1['detected']}, candidates {len(r1['candidates'])}",flush=True)
    print('DONE')
