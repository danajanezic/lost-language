"""Does the strict list keep its stated error rate when nothing is shared? Many shuffles per pair (review issue #58). FROZEN, committed before running.
Section 73 shuffled each pair once and found 7 listed words against 2,504. The reviewer notes that one draw per pair cannot establish the error rate.
With meanings shuffled every pair is a pair with nothing shared, and the list rule (Benjamini-Hochberg at 10 percent) promises that a list appears at
all in at most 10 percent of such cases.
RUN: 100 pairs drawn at random (seed 58) from the 841 of section 73 (results/loanfinder2_runs.csv). For each, 20 shuffles (seeds 0 to 19) of the
  witness's meanings, done so that the same ranked words have a counterpart as for real: the witness's meanings are permuted among themselves, which
  keeps the set of meanings the witness has. The search and list rule are section 65's, unchanged.
CHECKS: C1 a list (one word or more) appears in at most 10 percent of the 2,000 shuffled searches;
        C2 the words listed under the shuffles, per search, are on average at most 10 percent of the words listed for real per pair over the same
           100 pairs;
        C3 no single pair lists something in more than 6 of its 20 shuffles (a pair where the rule fails outright).
GOAL: all three.
python run_calib.py <ids cldf folder> <out prefix> x x     (run where loanfinder2_runs.csv is)"""
import sys; _oc=sys.argv[2]
import run_withheld as H
from run_withheld import *
import adapt as AD
if __name__=='__main__':
    R2.TAB[M]=R2.train_table(T.MODEL[M]); P_,g_=R2.TAB[M][0],R2.TAB[M][1]; P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    runs=pd.read_csv('loanfinder2_runs.csv').sample(n=100,random_state=58); cache={}; selfs=lambda X,lx: np.array([S2.score(X[n,:lx[n]],X[n,:lx[n]],P_,g_,.6) for n in range(len(lx))])
    def get(l):
        if l not in cache: Wd,RA,rl=H.words(l,P,Wall,Ball); cache[l]=(Wd,RA,rl,selfs(RA,rl))
        return cache[l]
    out=[]
    for a,b in zip(runs.ranked,runs.witness):
        Wd,RA,rl,sr=get(a); Wp,A,la,sb=get(b); Z=S2.simmat(RA,rl,A,la,P_,g_,.6).astype(float)/np.maximum(np.minimum(sr[:,None],sb[None,:]),1e-6); ac=Wp.con.values
        def n_listed(con):
            o=collections.defaultdict(list)
            for n,c in enumerate(con): o[c].append(n)
            p,_=AD.chance(Z,Wd.con.values,o); return len(AD.bh(p)[0])
        real=n_listed(ac); sh=[n_listed(np.random.default_rng(s).permutation(ac)) for s in range(20)]; out.append(dict(ranked=a,witness=b,real=real,shuffles_with_a_list=int(sum(x>0 for x in sh)),shuffled_words=int(sum(sh)),largest_shuffled_list=int(max(sh))))
        if out[-1]['shuffles_with_a_list']: print(f'{a} against {b}: real {real}, shuffles with a list {out[-1]["shuffles_with_a_list"]} of 20, words {sum(sh)}, largest {max(sh)}',flush=True)
    D_=pd.DataFrame(out); D_.to_csv(_oc+'_calib.csv',index=False); c1=D_.shuffles_with_a_list.sum()/2000; c2=(D_.shuffled_words.sum()/2000)/max(D_.real.mean(),1e-9); c3=int(D_.shuffles_with_a_list.max())
    print(f'C1 shuffled searches with a list: {int(D_.shuffles_with_a_list.sum())} of 2000 = {c1:.4f} (at most .10) {"yes" if c1<=.10 else "no"} | C2 words per shuffled search {D_.shuffled_words.sum()/2000:.3f} against {D_.real.mean():.2f} per real pair = {c2:.4f} (at most .10) {"yes" if c2<=.10 else "no"} | C3 worst pair {c3} of 20 (at most 6) {"yes" if c3<=6 else "no"} | GOAL {"MET" if (c1<=.10 and c2<=.10 and c3<=6) else "NOT met"}')
