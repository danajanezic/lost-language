"""Does the seeded table give chance words an advantage? A planted layer in shuffled data (review issue #70). FROZEN and committed before running.
Section 128: under plain permutation the seeding never starts, so the stronger-of-two score is never tested against a null. Here a null is
built in which it does start. For the first 20 of the 79 pairs of section 89 and seeds 1 to 3: the witness's meanings are shuffled; then, for 40
meanings drawn at random among those both lists have, the witness's entries are replaced by one entry, the ranked language's own word with three
regular changes (p to b, s to ʃ, l to r, on the written form). The 40 planted words are a true layer with its own regularities; every other
word is chance. find_layer.py is run plain and with --more, English as known source.
CHECKS Q1 with --more, the candidates that are NOT planted are at most 10 percent of all candidates, pooled.
       Q2 with --more there are at most 1.5 times as many not-planted candidates as plain, plus five.
GOAL: both. Also reported: planted words found plain and seeded, and in how many runs the seeding started.
python run_calib4.py <ids cldf folder> <out prefix> x x     (run where bulk_same_source.csv is)"""
import sys,os; _or=sys.argv[2]; _av=list(sys.argv)
import find_layer as FL
sys.argv=list(_av)
import run_withheld as H
from run_withheld import *
if __name__=='__main__':
    P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    d=pd.read_csv('bulk_same_source.csv'); d=d[d.same_source>=20].drop_duplicates(['ranked','witness']).head(20); tmp=os.path.dirname(os.path.abspath(_or))+'/calib4_tmp/'; os.makedirs(tmp,exist_ok=True); done={}
    def csv(l):
        if l not in done:
            Wd,_,_=H.words(l,P,Wall,Ball); fn=tmp+l+'.csv'; pd.DataFrame(dict(form=Wd.Form,meaning=Wd.con)).to_csv(fn,index=False); done[l]=fn
        return done[l]
    en=csv('English'); out=[]; chg=lambda w: str(w).replace('p','b').replace('s','ʃ').replace('l','r')
    for a,b in zip(d.ranked,d.witness):
        fa,fb=csv(a),csv(b); A0=pd.read_csv(fa,dtype=str); B0=pd.read_csv(fb,dtype=str)
        for s in (1,2,3):
            rg=np.random.default_rng(s); x=B0.copy(); x['meaning']=B0.meaning.values[rg.permutation(len(B0))]; both=sorted(set(A0.meaning)&set(x.meaning)); pl=set(rg.choice(both,40,replace=False)); first=A0.drop_duplicates('meaning').set_index('meaning').form
            x=pd.concat([x[~x.meaning.isin(pl)],pd.DataFrame(dict(form=[chg(first[m]) for m in sorted(pl)],meaning=sorted(pl)))],ignore_index=True); fs=tmp+'planted.csv'; x.to_csv(fs,index=False); row=dict(ranked=a,witness=b,seed=s)
            for name,more in (('plain',False),('seeded',True)):
                r=FL.main(fa,fs,[en],tmp+'o',quiet=True,more=more); C=r['data'].iloc[r['candidates']]; isp=C.meaning.astype(str).isin(pl); row[name+'_planted']=int(isp.sum()); row[name+'_other']=int((~isp).sum())
                if more: row['started']=int(r['data'].chance_value_seeded.notna().any())
            out.append(row); print(row,flush=True)
    o=pd.DataFrame(out); o.to_csv(_or+'_calib4.csv',index=False); q1=o.seeded_other.sum()/max(o.seeded_other.sum()+o.seeded_planted.sum(),1); lim=1.5*o.plain_other.sum()+5
    print(f"Q1 not-planted share of seeded candidates {int(o.seeded_other.sum())} of {int(o.seeded_other.sum()+o.seeded_planted.sum())} = {q1:.3f} (at most .10) | Q2 not-planted candidates seeded {int(o.seeded_other.sum())} against plain {int(o.plain_other.sum())} (limit {lim:.0f}) | planted found plain {int(o.plain_planted.sum())}, seeded {int(o.seeded_planted.sum())} of {40*len(o)} | seeding started in {int(o.started.sum())} of {len(o)} runs |",'GOAL MET' if q1<=.10 and o.seeded_other.sum()<=lim else 'GOAL MISSED'); print('DONE')
