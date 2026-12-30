"""DEVELOPMENT look, not a test: the two-borrowers design inside a family. A = a Finnic language, B = a Saami language (both took Germanic and
Baltic words), KNOWN = distant Uralic relatives, which should remove what the two inherited. Are the remaining shared words the loans?"""

import sys,os; _ids,_out,_ur=sys.argv[1:4]
import find_layer as FL
import numpy as np,pandas as pd
f=pd.read_csv(_ur+'/forms.csv',dtype=str); b=pd.read_csv(_ur+'/borrowings.csv',dtype=str); l=pd.read_csv(_ur+'/languages.csv',dtype=str).set_index('ID').Name
f['form']=f.item_IPA.fillna(f.item_UPA).fillna(f.Form).str.strip(); f['meaning']=f.Parameter_ID; f['id']=f.ID; f=f.dropna(subset=['form']); don=b.groupby('Target_Form_ID').SourceLanguoid.apply(lambda x:'|'.join(sorted(set(map(str,x))))).to_dict(); tmp=os.path.dirname(os.path.abspath(_out))+'/uralex_tmp/'
def rank(a):
    fn=tmp+'T'+a+'.csv'; f[f.Language_ID==a][['form','meaning','id']].to_csv(fn,index=False); return fn
KN=[rank(a) for a in ['401','501','504','601','701','807','902']]; tot=collections=None; rows=[]
for a in ['203','204','207','208','209','210','211','212']:
    for s in ['105','101']:
        for kn,K in (('no set-aside',[]),('relatives set aside',KN)):
            r=FL.main(rank(a),rank(s),K,tmp+'t',quiet=True); D=r['data']; C=D.iloc[r['candidates']]; lab=[don.get(x,'') for x in C.id]; base=np.mean([bool(don.get(x,'')) for x in D.id]); old=lambda z: ('Germanic' in z) or ('Baltic' in z)
            rows.append(dict(A=l[a],B=l[s],mode=kn,detected=r['detected'],z=round(r['z'],1),cand=len(C),loans=sum(1 for z in lab if z),old=sum(1 for z in lab if old(z)),base_loan=round(base,2)))
o=pd.DataFrame(rows); print(o.groupby(['B','mode'])[['cand','loans','old']].sum().assign(share_loans=lambda d:(d.loans/d.cand).round(3),share_old=lambda d:(d.old/d.cand).round(3))); print('base loan share',o.base_loan.mean().round(3)); print(o[o.B=='North Saami'].to_string(index=False)); print('DONE')
