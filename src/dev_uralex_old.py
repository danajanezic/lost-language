"""DEVELOPMENT look, not a test: old Germanic layer in Finnic only (the Baltic and Indo-Iranian layers are left untouched for a later test).
Which witness, and does setting aside words that distant Uralic relatives explain, help? Prints detection z and candidate counts."""
import sys,os; _ids,_out,_ur=sys.argv[1],sys.argv[2],sys.argv[3]
import find_layer as FL
import numpy as np,pandas as pd
f=pd.read_csv(_ur+'/forms.csv',dtype=str); b=pd.read_csv(_ur+'/borrowings.csv',dtype=str); l=pd.read_csv(_ur+'/languages.csv',dtype=str).set_index('ID').Name; p=pd.read_csv(_ur+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
f['form']=f.item_IPA.fillna(f.item_UPA).fillna(f.Form).str.strip(); f['meaning']=f.Parameter_ID.map(p); f['id']=f.ID; f=f.dropna(subset=['form','meaning']); don=b.groupby('Target_Form_ID').SourceLanguoid.apply(lambda x:'|'.join(sorted(set(map(str,x))))).to_dict()
I=pd.read_csv(_ids+'/forms.csv',dtype=str); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ip=pd.read_csv(_ids+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID; tmp=os.path.dirname(os.path.abspath(_out))+'/uralex_tmp/'
def wit(name):
    i=il[il.Name==name].ID.iloc[0]; d=I[I.Language_ID==i]; d=pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna(); fn=tmp+name.replace(' ','_')+'.csv'; d.to_csv(fn,index=False); return fn
def rank(a):
    fn=tmp+'U'+a+'.csv'; f[f.Language_ID==a][['form','meaning','id']].to_csv(fn,index=False); return fn
known=[rank(a) for a in ['601','701','902','807']]  # Hungarian, Mansi, Nenets, Khanty
for a in ['203','204','207','208','209','210','211','212']:
    for w in ['Old Norse','Gothic','Old High German','Swedish','German']:
        for kn,k in (('none',[]),('relatives',known)):
            r=FL.main(rank(a),wit(w),k,tmp+'d',quiet=True); Da=r['data']; C=Da.iloc[r['candidates']]; lab=C.id.map(lambda x: don.get(x,'')) if len(C) else []
            print(l[a],'|',w,'|',kn,'| z',round(r['z'],1),'det',r['detected'],'cand',len(C),'loans',sum(1 for x in lab if x),'germanic',sum(1 for x in lab if 'Germanic' in x),flush=True)
print('DONE')
