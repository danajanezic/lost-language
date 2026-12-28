"""Rescore run_shared2.py with proper controls. Some 'different donors' sets did share a source (one language's donor was in the set, or two donors
were related, such as Latin and Sranan English). Those are dropped, and the decision level is set again from the remaining controls of the other donors.
The highest level found this way (8.1) was frozen for run_confirm.py.   python rescore_shared2.py <prefix_sets.csv> [out.csv]"""
import sys,numpy as np,pandas as pd
from run_shared import FAM
DF={'Spanish':'Romance','French':'Romance','Latin':'Romance','Portuguese':'Romance','Italian':'Romance','English':'Germanic','Dutch':'Germanic','German':'Germanic','Sranan':'Germanic','Old Norse':'Germanic','Guyanese French Creole':'Romance','Tok Pisin':'Germanic','Russian':'Slavic','Slavic':'Slavic','Ukrainian':'Slavic'}
IE={'Germanic','Greek','Romance','Slavic','Indo-European','Persian'}
def valid(ls,own):
    ls=ls.split('+'); o=[x for x in own.split('+') if x!='none']
    if any(x in ls for x in o): return False
    f=['Indo-European' if DF.get(x,x) in IE else DF.get(x,x) for x in o]; return len(set(f))==len(f) and not any(x==FAM[l] for x in f for l in ls)
if __name__=='__main__':
    R=pd.read_csv(sys.argv[1]); R['own']=R.own.fillna(''); R['valid']=[k!='different donors' or valid(l,o) for k,l,o in zip(R.kind,R.langs,R.own)]; C=R[(R.kind!='shared')&R.valid]
    R['level_proper']=[max(5.,np.quantile(C[C.donor!=d].z,.95)) for d in R.donor]; R['detected_proper']=R.z>R.level_proper
    for n,lv,v in (('proper controls','detected_proper',R.valid),('first definition','detected',R.valid|True)): print(n); print(R[v].groupby(['kind','loans_each'])[lv].agg(['sum','size']).to_string())
    print('highest level',R.level_proper.max())
    if len(sys.argv)>2: R.to_csv(sys.argv[2],index=False)
