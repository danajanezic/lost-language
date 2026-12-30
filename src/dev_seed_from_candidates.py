"""DEVELOPMENT look, not a test: when the strict list is too short to seed from, seed from the candidate list instead (Chinese layer)."""

import sys,os; _av=list(sys.argv)
import find_layer as FL
sys.argv=list(_av)
import run_withheld as H
from run_withheld import *
tmp='/home/claude/fresh/try/cand4_tmp/'; en=tmp+'English.csv'; real_bh=FL.AD.bh
def seeded(fa,fb,rounds):
    r0=FL.main(fa,fb,[en],tmp+'x',quiet=True); Cd=np.array(r0['candidates'],dtype=int)
    if len(r0['borrowed'])>=10 or len(Cd)<10: return r0,FL.main(fa,fb,[en],tmp+'x',quiet=True,more=True)
    st={'n':0}
    def bh(p,level=.10):
        st['n']+=1
        return (Cd,len(Cd)) if st['n']==1 else real_bh(p,level)
    FL.AD.bh=bh; FL.ROUNDS=rounds
    try: r1=FL.main(fa,fb,[en],tmp+'x',quiet=True,more=True)
    finally: FL.AD.bh=real_bh; FL.ROUNDS=1
    return r0,r1
ch=lambda D,ix: int(D.iloc[ix].label.fillna('').str.contains('Chinese').sum())
for a,b in [('Japanese','MandarinChinese'),('Vietnamese','MandarinChinese'),('WhiteHmong','MandarinChinese'),('Vietnamese','Japanese'),('Japanese','Vietnamese'),('WhiteHmong','Vietnamese')]:
    fa,fb=tmp+a+'.csv',tmp+b+'.csv'; x=pd.read_csv(fb,dtype=str); x['meaning']=x.meaning.values[np.random.default_rng(0).permutation(len(x))]; fs=tmp+'shuf2.csv'; x.to_csv(fs,index=False)
    for rounds in (1,3):
        r0,r1=seeded(fa,fb,rounds); _,rs=seeded(fa,fs,rounds); D=r1['data']
        print(a,'with',b,'| rounds',rounds,'| plain candidates',len(r0['candidates']),'(',ch(r0['data'],r0['candidates']),'Chinese ) | seeded from candidates',len(r1['candidates']),'(',ch(D,r1['candidates']),'Chinese ) | shuffled witness, seeded',len(rs['candidates']),flush=True)
