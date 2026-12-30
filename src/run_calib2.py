"""Calibration of the tool's candidate list (review issue #58). FROZEN and committed before running.
find_layer.py's third answer, the candidate list, is cut where shuffled words scoring as high average a tenth of the list (20 shuffles). The tool calls
it untested. This run checks one thing about it: what it lists when nothing is shared.
RUN: the 100 pairs of run_calib.py (seed 58). For each, a 21st shuffle of the meanings (seed 100) is put in the place of the real data, and the
  candidate rule is applied to it against the usual 20 shuffles (seeds 0 to 19), exactly as find_layer.py does it (meanings shuffled among the words
  that have a counterpart). Whatever is listed is a false candidate by construction.
EXPECTATION from the rule itself: a first candidate is admitted if at most 2 shuffled words in the 20 shuffles score as high, which chance alone
  allows in roughly one case in seven; so false lists should be short and not common.
CHECKS: K1 a candidate list appears in at most 25 percent of the 100 cases; K2 the mean number of false candidates per case is at most 1;
        K3 no case lists more than 10.
GOAL: all three. Reported beside: the size of the real candidate list for the same pairs.
python run_calib2.py <ids cldf folder> <out prefix> x x     (run where loanfinder2_runs.csv is)"""
import sys; _oc=sys.argv[2]
import run_withheld as H
from run_withheld import *
import adapt as AD
def cut(sc,sh):
    idx=np.nonzero(~np.isnan(sc))[0]; od=idx[np.argsort(-sc[idx],kind='stable')]; S=np.sort(np.concatenate([x[~np.isnan(x)] for x in sh])); kb=0
    for k in range(1,len(od)+1):
        if (len(S)-np.searchsorted(S,sc[od[k-1]],side='left'))/len(sh)<=.10*k: kb=k
    return kb
if __name__=='__main__':
    R2.TAB[M]=R2.train_table(T.MODEL[M]); P_,g_=R2.TAB[M][0],R2.TAB[M][1]; P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    runs=pd.read_csv('loanfinder2_runs.csv').sample(n=100,random_state=58); cache={}; selfs=lambda X,lx: np.array([S2.score(X[n,:lx[n]],X[n,:lx[n]],P_,g_,.6) for n in range(len(lx))])
    def get(l):
        if l not in cache: Wd,RA,rl=H.words(l,P,Wall,Ball); cache[l]=(Wd,RA,rl,selfs(RA,rl))
        return cache[l]
    out=[]
    for a,b in zip(runs.ranked,runs.witness):
        Wd,RA,rl,sr=get(a); Wp,A,la,sb=get(b); Z=S2.simmat(RA,rl,A,la,P_,g_,.6).astype(float)/np.maximum(np.minimum(sr[:,None],sb[None,:]),1e-6); o=collections.defaultdict(list)
        for n,c in enumerate(Wp.con.values): o[c].append(n)
        con=Wd.con.values; p,_=AD.chance(Z,con,o); elig=np.nonzero(~np.isnan(p))[0]; lg=lambda q: -np.log10(np.clip(q,1e-300,1))
        def shuf(s): c2=con.copy(); c2[elig]=con[elig][np.random.default_rng(s).permutation(len(elig))]; return lg(AD.chance(Z,c2,o)[0])
        sh=[shuf(s) for s in range(20)]; real=cut(lg(p),sh); false=cut(shuf(100),sh); out.append(dict(ranked=a,witness=b,real_candidates=real,false_candidates=false))
    D_=pd.DataFrame(out); D_.to_csv(_oc+'_calib2.csv',index=False); k1=float((D_.false_candidates>0).mean()); k2=float(D_.false_candidates.mean()); k3=int(D_.false_candidates.max())
    print(D_.false_candidates.value_counts().sort_index().to_dict()); print(f'K1 cases with a false candidate list {k1:.2f} (at most .25) {"yes" if k1<=.25 else "no"} | K2 mean false candidates {k2:.2f} (at most 1) {"yes" if k2<=1 else "no"} | K3 largest {k3} (at most 10) {"yes" if k3<=10 else "no"} | real candidate lists on the same pairs: mean {D_.real_candidates.mean():.1f}, median {D_.real_candidates.median():.0f} | GOAL {"MET" if (k1<=.25 and k2<=1 and k3<=10) else "NOT met"}')
