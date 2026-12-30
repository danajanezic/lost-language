"""DEVELOPMENT look, not a test: soft seeding on the Germanic layer of Finnic, with reconstructed Proto-Germanic (section 102) and Gothic
(section 114) as witness."""

import sys
import find_layer_soft as FL
FL.ANY=True
import pandas as pd
b=pd.read_csv('/home/claude/fresh/data/external/uralex/repo/cldf/borrowings.csv',dtype=str); don=b.groupby('Target_Form_ID').SourceLanguoid.apply(lambda x:'|'.join(sorted(set(map(str,x))))).to_dict(); ing=lambda s: ('Germanic' in s) or ('Swedish' in s)
for name,wf,t in (('Proto-Germanic','/home/claude/fresh/try/pgmc_tmp/pgmc.csv','/home/claude/fresh/try/pgmc_tmp/'),('Gothic','/home/claude/fresh/try/got_tmp/got.csv','/home/claude/fresh/try/got_tmp/')):
    wm=set(pd.read_csv(wf,dtype=str).meaning)
    for more,FL.SOFT,FL.ROUNDS in ((False,0,1),(True,.2,1),(True,.2,3)):
        tot=dict(det=0,cand=0,loan=0,grp=0,own=0,found=0)
        for a in ['203','204','207','208','209','210','211','212','901','902','907']:
            r=FL.main(t+'U'+a+'.csv',wf,[],t+'s',quiet=True,more=more); D=r['data']; C=D.iloc[r['candidates']]; lab=[don.get(x,'') for x in C.id]
            if a in ('901','902','907'): tot['ctl']=tot.get('ctl',0)+len(C); continue
            own=D[D.id.map(lambda x: ing(don.get(x,''))) & D.meaning.isin(wm)]; tot['det']+=r['detected']; tot['cand']+=len(C); tot['loan']+=sum(1 for x in lab if x); tot['grp']+=sum(1 for x in lab if ing(x)); tot['own']+=len(own); tot['found']+=int(own.id.isin(set(C.id)).sum())
        print(name,'| soft',FL.SOFT,'rounds',FL.ROUNDS if more else 0,'|',tot,flush=True)
