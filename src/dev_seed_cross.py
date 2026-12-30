"""DEVELOPMENT, not a test. The looser start again, with the circle cut (section 204).
Section 204's switch let the learning step start from words that are only probably pairs, and then scored those same words with the
table learned from them; on controls it learned accidents and found them again. Switch SEED_CROSS: the meanings are split in two
halves by a fixed hash; each half is scored with a table learned from the seed words of the OTHER half only. An accident learned in one
half has no reason to recur in the other; a real correspondence does. Printed for the 12 ordered pairs among Japanese, Vietnamese,
White Hmong and Oroqen and for 12 controls: plain --more and with the switch. No goal.
python dev_seed_cross.py <tmp folder with the exported lists (w_<name>.csv)> <out prefix> x x"""
import sys,os; _t,_out=sys.argv[1:3]; _ids=sys.argv[5] if len(sys.argv)>5 else os.environ.get('IDS_CLDF','/root/claude-science-work/claude-042486f3/.cache/span/ids/cldf/'); sys.argv=['x',_ids,_out,'x','x']  # IDS folder: fifth argument or IDS_CLDF (review #112)
import find_layer as FL
import pandas as pd
if __name__=='__main__':
    L=['Japanese','Vietnamese','WhiteHmong','Oroqen']; C=['Yaqui','ImbaburaQuechua','Mapudungun']; f=lambda x:_t+'/w_'+x+'.csv'; rows=[]
    P=[('case',a,b) for a in L for b in L if a!=b]+[('control',a,b) for a in L for b in C]
    for kind,a,b in P:
        row=dict(kind=kind,ranked=a,witness=b)
        for tag,sw in (('plain',False),('cross',True)):
            FL.SEED_CROSS=sw; r=FL.main(f(a),f(b),[f('English')],_out+'_o',quiet=True,more=True); row[tag+'_z']=round(r['z'],1); row[tag+'_strict']=len(r['borrowed']); row[tag+'_candidates']=len(r['candidates']); row[tag+'_claimed']=bool(r['claimed'])
        rows.append(row); print(row,flush=True)
    o=pd.DataFrame(rows); o.to_csv(_out+'_dev_seed_cross.csv',index=False); print(o.to_string(index=False)); print('DONE')
