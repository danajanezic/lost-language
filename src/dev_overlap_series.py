"""DEVELOPMENT, not a test. The overlap rule of section 208 in the other collection, without labels.
The series' lists carry no loan labels. A stand-in for "both lists hold a same-source loan under this meaning": the meaning is one
under which each list's word is a candidate against the source itself (Spanish given as the other list, known source English).
OVERLAP-S of a pair = the number of such meanings the two lists have in common. Computed for the 20 lists of section 196's pool and
set beside the outcomes of the 60 pairs already run there and in section 197 (source withheld). Printed: the pairs by OVERLAP-S and
the agreement of "claimed if and only if OVERLAP-S is K or more" for several K. No goal.
python dev_overlap_series.py <ids cldf folder> <out prefix> <results folder> x"""
import sys,os; _ids,_out,_res=sys.argv[1:4]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ip=pd.read_csv(_ids+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
    tmp=os.path.dirname(os.path.abspath(_out))+'/ovs_tmp/'; os.makedirs(tmp,exist_ok=True)
    def lst(name):
        assert (il.Name==name).sum()==1,name; d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    a=pd.read_csv(_res+'/both_visible.csv'); b=pd.read_csv(_res+'/claim_list.csv'); P=pd.concat([a[a.kind=='case'],b[b.kind=='case']])[['ranked','witness','candidates','claimed']]
    names=sorted(set(P.ranked)|set(P.witness)); EN=[lst('English')]; M={}
    for n in names:
        r=FL.main(lst(n),lst('Spanish'),EN,tmp+'o',quiet=True); D=r['data']; M[n]=set(D.iloc[r['candidates']].meaning.astype(str)); print(n,len(M[n]),flush=True)
    pd.DataFrame([dict(list=n,meaning=m) for n in names for m in sorted(M[n])]).to_csv(_out+'_dev_overlap_series_meanings.csv',index=False)
    P['overlap_s']=[len(M[x]&M[y]) for x,y in zip(P.ranked,P.witness)]; P.to_csv(_out+'_dev_overlap_series.csv',index=False); print(P.sort_values('overlap_s').to_string(index=False))
    for K in (3,4,5,6,7,8,10,12,15):
        pr=P.overlap_s>=K; print(K,'agree',int((pr==P.claimed).sum()),'of',len(P),'| at or above: claimed',int((pr&P.claimed).sum()),'of',int(pr.sum()),'| below: claimed',int((~pr&P.claimed).sum()),'of',int((~pr).sum()))
    print('DONE')
