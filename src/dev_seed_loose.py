"""DEVELOPMENT, not a test. A looser start for the learning step, for reshaped layers (section 203: Chinese 1 of 4).
The learning step (--more) learns a pair's own sound correspondences from the strict list and needs ten words there; the borrowers of
Chinese give it three at most, so it never starts. Switch SEED_LOOSE: when the strict list is under ten, start from all words with a
chance value of .01 or less, if there are 15 or more. Risk: in unrelated lists those words are chance pairs, and learning from them
could manufacture resemblance. So the same runs are made on controls. Printed for the 12 ordered pairs among Japanese, Vietnamese,
White Hmong and Oroqen and for 12 controls (those four against Yaqui, Imbabura Quechua and Mapudungun): plain --more and with the
switch. No goal.
python dev_seed_loose.py <tmp folder with the exported lists (w_<name>.csv)> <out prefix> x x"""
import sys,os; _t,_out=sys.argv[1:3]; sys.argv=['x','/root/claude-science-work/claude-042486f3/.cache/span/ids/cldf/',_out,'x','x']
import find_layer as FL
import pandas as pd
if __name__=='__main__':
    L=['Japanese','Vietnamese','WhiteHmong','Oroqen']; C=['Yaqui','ImbaburaQuechua','Mapudungun']; f=lambda x:_t+'/w_'+x+'.csv'; rows=[]
    P=[('case',a,b) for a in L for b in L if a!=b]+[('control',a,b) for a in L for b in C]
    for kind,a,b in P:
        row=dict(kind=kind,ranked=a,witness=b)
        for tag,sw in (('plain',False),('loose',True)):
            FL.SEED_LOOSE=sw; r=FL.main(f(a),f(b),[f('English')],_out+'_o',quiet=True,more=True); row[tag+'_z']=round(r['z'],1); row[tag+'_strict']=len(r['borrowed']); row[tag+'_candidates']=len(r['candidates']); row[tag+'_claimed']=bool(r['claimed'])
        rows.append(row); print(row,flush=True)
    o=pd.DataFrame(rows); o.to_csv(_out+'_dev_seed_loose.csv',index=False); print(o.to_string(index=False)); print('DONE')
