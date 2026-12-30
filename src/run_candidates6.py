"""Soft seeding: learn the pair's table from every near-fit, not only from the listed words. FROZEN and committed before running.
Section 125: Ket's lateral, written with a letter the scorer files elsewhere, hid a third of its Russian loans, and self-seeding barely helped
because the words it learns from are the ones without that sound. In find_layer_soft.py the table is learned instead from every word whose chance
value is .2 or less, each weighted by 1 - p/.2 (SOFT=.2, one round). Development, on pairs already seen: Ket with Russian 23 of 54 plain, 27
hard-seeded, 34 soft; the Turkic layer of Hungarian (section 111's setup) 50 of 89 plain, 59 hard-seeded, 68 soft with 66 of 73 source-matched
candidates loans. Not test figures.
Checked here where it was not developed: the 79 pairs of section 89, English as known source. For each pair: the tool as published with --more
(hard seeding), the soft version with --more, and the soft version with the witness's meanings shuffled (seed 0).
CHECKS Q1 pooled, soft-seeded candidates with a loan label: at least 80 percent (hard-seeded, section 112: 84.5).
       Q2 the soft version lists at least 5 percent more loan-labelled candidates than the hard-seeded one.
       Q3 with shuffled meanings the soft version lists, over all pairs, at most 2 percent of what it lists for real.
GOAL: all three; if met, soft seeding replaces hard seeding in the tool's --more.
python run_candidates6.py <ids cldf folder> <out prefix> x x     (run where bulk_same_source.csv is)"""
import sys,os; _or=sys.argv[2]; _av=list(sys.argv)
import find_layer as FL
sys.argv=list(_av)
import find_layer_soft as FD
FD.SOFT=.2
sys.argv=list(_av)
import run_withheld as H
from run_withheld import *
if __name__=='__main__':
    P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    d=pd.read_csv('bulk_same_source.csv'); d=d[d.same_source>=20].drop_duplicates(['ranked','witness']); print(len(d),'pairs',flush=True); tmp=os.path.dirname(os.path.abspath(_or))+'/cand6_tmp/'; os.makedirs(tmp,exist_ok=True); done={}
    def csv(l):
        if l not in done:
            Wd,_,_=H.words(l,P,Wall,Ball); fn=tmp+l+'.csv'; pd.DataFrame(dict(form=Wd.Form,meaning=Wd.con,id=Wd.ID,label=Wd.label)).to_csv(fn,index=False); done[l]=fn
        return done[l]
    en=csv('English'); out=[]
    for a,b in zip(d.ranked,d.witness):
        fa,fb=csv(a),csv(b); x=pd.read_csv(fb,dtype=str); x['meaning']=x.meaning.values[np.random.default_rng(0).permutation(len(x))]; fs=tmp+'shuf.csv'; x.to_csv(fs,index=False)
        r0=FL.main(fa,fb,[en],tmp+'o',quiet=True,more=True); r1=FD.main(fa,fb,[en],tmp+'o',quiet=True,more=True); r2=FD.main(fa,fs,[en],tmp+'o',quiet=True,more=True); lab=lambda r: int((r['data'].iloc[r['candidates']].label.fillna('')!='').sum())
        out.append(dict(ranked=a,witness=b,plain=len(r0['candidates']),plain_loans=lab(r0),seeded=len(r1['candidates']),seeded_loans=lab(r1),shuffled=len(r2['candidates']))); print(out[-1],flush=True)
    o=pd.DataFrame(out); o.to_csv(_or+'_candidates6.csv',index=False); q1=o.seeded_loans.sum()/max(o.seeded.sum(),1); q2=o.seeded_loans.sum()/max(o.plain_loans.sum(),1); q3=o.shuffled.sum()/max(o.seeded.sum(),1)
    print(f"hard-seeded {o.plain_loans.sum()} of {o.plain.sum()} = {o.plain_loans.sum()/o.plain.sum():.3f} | Q1 soft-seeded {o.seeded_loans.sum()} of {o.seeded.sum()} = {q1:.3f} (needed .80) | Q2 loans listed, soft over hard {q2:.3f} (needed 1.05) | Q3 shuffled {o.shuffled.sum()} = {q3:.4f} of real (at most .02) |",'GOAL MET' if q1>=.8 and q2>=1.05 and q3<=.02 else 'GOAL MISSED'); print('DONE')
