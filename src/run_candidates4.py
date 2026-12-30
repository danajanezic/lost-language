"""Should the candidate list use the self-seeded table too? FROZEN and committed before running.
Development (dev_wot4_more3.py, on the Hungarian setup of section 111, already seen): with --more, also scoring the candidates with the table
learned from the strict list (a word's evidence = the better of the two tables; the shuffles scored the same way) raised the old-layer loans
listed from 50 to 59 of 89 with the list as clean as before. find_layer_dev.py is that version (ROUNDS=1).
Here it is checked where it was not developed: the 79 pairs of section 89 (loanword database, English as known source).
For each pair: published tool, plain; development version with more=True; and the development version with the witness's meanings shuffled
(seed 0), where nothing should be listed.
CHECKS Q1 pooled, candidates of the seeded version that carry a loan label: at least 80 percent (plain, section 89: 86).
       Q2 the seeded version lists at least 5 percent more loan-labelled candidates than the plain one.
       Q3 with shuffled meanings the seeded version lists, over all pairs, at most 2 percent of what it lists for real.
GOAL: all three; if met, the tool's --more will apply to the candidate list as well. If not, the tool stays as it is.
RESTART: the first start failed on the order of two import lines before anything ran; the order was swapped and the command line restored between them (a second failed start), nothing else.
python run_candidates4.py <ids cldf folder> <out prefix> x x     (run where bulk_same_source.csv is)"""
import sys,os; _or=sys.argv[2]; _av=list(sys.argv)
import find_layer as FL
sys.argv=list(_av)
import find_layer_dev as FD
sys.argv=list(_av)
import run_withheld as H
from run_withheld import *
if __name__=='__main__':
    P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    d=pd.read_csv('bulk_same_source.csv'); d=d[d.same_source>=20].drop_duplicates(['ranked','witness']); print(len(d),'pairs',flush=True); tmp=os.path.dirname(os.path.abspath(_or))+'/cand4_tmp/'; os.makedirs(tmp,exist_ok=True); done={}
    def csv(l):
        if l not in done:
            Wd,_,_=H.words(l,P,Wall,Ball); fn=tmp+l+'.csv'; pd.DataFrame(dict(form=Wd.Form,meaning=Wd.con,id=Wd.ID,label=Wd.label)).to_csv(fn,index=False); done[l]=fn
        return done[l]
    en=csv('English'); out=[]
    for a,b in zip(d.ranked,d.witness):
        fa,fb=csv(a),csv(b); x=pd.read_csv(fb,dtype=str); x['meaning']=x.meaning.values[np.random.default_rng(0).permutation(len(x))]; fs=tmp+'shuf.csv'; x.to_csv(fs,index=False)
        r0=FL.main(fa,fb,[en],tmp+'o',quiet=True); r1=FD.main(fa,fb,[en],tmp+'o',quiet=True,more=True); r2=FD.main(fa,fs,[en],tmp+'o',quiet=True,more=True); lab=lambda r: int((r['data'].iloc[r['candidates']].label.fillna('')!='').sum())
        out.append(dict(ranked=a,witness=b,plain=len(r0['candidates']),plain_loans=lab(r0),seeded=len(r1['candidates']),seeded_loans=lab(r1),shuffled=len(r2['candidates']))); print(out[-1],flush=True)
    o=pd.DataFrame(out); o.to_csv(_or+'_candidates4.csv',index=False); q1=o.seeded_loans.sum()/max(o.seeded.sum(),1); q2=o.seeded_loans.sum()/max(o.plain_loans.sum(),1); q3=o.shuffled.sum()/max(o.seeded.sum(),1)
    print(f"plain {o.plain_loans.sum()} of {o.plain.sum()} = {o.plain_loans.sum()/o.plain.sum():.3f} | Q1 seeded {o.seeded_loans.sum()} of {o.seeded.sum()} = {q1:.3f} (needed .80) | Q2 loans listed, seeded over plain {q2:.3f} (needed 1.05) | Q3 shuffled {o.shuffled.sum()} = {q3:.4f} of real (at most .02) |",'GOAL MET' if q1>=.8 and q2>=1.05 and q3<=.02 else 'GOAL MISSED'); print('DONE')
