"""DESCRIPTION after review issue #84, no goal: section 141's eight groups with each witness run ALONE. The reviewer reports that the single
runs claim 11 of the 24 case pairs, that taking any of a group's three single claims gives the same 7 of 8 as the merged list (Welsh missed by
both), and that no single control pair of 24 is claimed. If so, section 141 shows a shared signal on that panel and no gain from merging, and
the comparison "7 of 8 against 3 of 8" in the tool's header sets two different panels side by side. Same lists, known sources and claim rule
as run_merged_borrowers.py.
python run_merged_vs_single.py <ids cldf folder> <out prefix> x x"""
import sys,os; _ids,_out=sys.argv[1:3]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/mvs_tmp/'; os.makedirs(tmp,exist_ok=True)
    def lst(name):
        d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    def merged(names,tag):
        fn=tmp+tag+'.csv'; pd.concat([pd.read_csv(lst(x),dtype=str) for x in names]).drop_duplicates().to_csv(fn,index=False); return fn
    A='Armenian (Eastern variety)'; AL='Albanian (Tosk variety)'
    CASES=[('Chechen',[A,AL,'Udmurt']),('Lak',[A,AL,'Mari']),('Mari',[A,AL,'Avar']),(AL,[A,'Lezgian','Mari']),('Dargwa',[A,'Romanian','Udmurt']),('Komi',['Hungarian','Romanian',AL]),('Romanian',['Hungarian','Komi','Estonian']),('Welsh',['Basque',AL,'Hungarian'])]
    CON=['Hawaiian','Maori','Tongan','Tlingit','Seri','Mapudungun','Guaraní','Central Thai']; KN=[lst(x) for x in ('English','Spanish')]; out=[]; rows=[]
    for n,(a,ws) in enumerate(CASES):
        for kind,x in (('case',a),('control',CON[n])):
            for w in ws:
                r=FL.main(lst(x),lst(w),KN,tmp+'o',quiet=True); out.append(dict(kind=kind,ranked=x,witness=w,group=n,z=round(r['z'],1),detected=bool(r['detected']),candidates=len(r['candidates']),claimed=bool(r['claimed']))); print(out[-1],flush=True)
    o=pd.DataFrame(out); o.to_csv(_out+'_merged_vs_single.csv',index=False); c=o[o.kind=='case']; k=o[o.kind=='control']; g=c.groupby('group').claimed.any()
    print(c.to_string(index=False)); print(f"single pairs claimed: cases {int(c.claimed.sum())} of {len(c)}, controls {int(k.claimed.sum())} of {len(k)} (detector alone {int(k.detected.sum())}) | groups with any of their three single pairs claimed {int(g.sum())} of 8 (the merged list: 7 of 8) | groups claimed by the third-listed witness alone {int(c.groupby('group').claimed.last().sum())}"); print('DONE')
