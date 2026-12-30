"""Section 65 recounted the way review issue #52 asks. FROZEN and committed before running.
The reviewer reproduced section 65 (2,317 of 2,504 listed words labelled, 92.5 percent) and pointed out: the same word of a ranked language can be
listed against many witnesses and is then counted many times; an equal-weight average over ranked languages gives 86.5 percent; the exponential tail
of the chance value was never checked against matched shuffles; and the rule that keeps a donor from being ranked against its borrower matches names
by their first five letters. This script reruns the same 841 pairings with the same search and adds what was missing. Nothing in the search changes.
SAVED: for every listed word its form ID, the witness, its label, its chance value (results file <out>_words.csv).
COUNTS, fixed now:
  U1 UNIQUE words: each (ranked language, form ID) once, however many witnesses list it. Share with a loan label. Needed: at least 85 percent.
  U2 PER LANGUAGE: that share for each ranked language with 10 or more unique listed words, averaged with equal weight. Needed: at least 80 percent.
     Reported with it: a 95 percent interval from 2,000 resamples of the ranked languages, and each language's own figure.
  U3 CALIBRATION: the whole search repeated once with each witness's meanings shuffled (seed 0). Words listed under the shuffle, summed over the 841
     runs, as a share of the words listed for real. Needed: at most 10 percent, the level the list rule names.
GOAL: all three.
REPORTED, not counted: coverage (unique listed labelled loans as a share of all labelled loans of the ranked language); and an audit of the five-letter
name rule: every pair it excluded, with the witness labels that triggered it, so that a false match can be seen.
An absent label is not proof that a word is native; unlabelled words still count against U1 and U2.
python run_loanfinder2.py <ids cldf folder> <out prefix> x x     (run in the folder that holds reliable_reliable.csv, as run_loanfinder.py)"""
import sys; _o2=sys.argv[2]
import run_reliable as RR
from run_reliable import *
if __name__=='__main__':
    R2.TAB[M]=R2.train_table(T.MODEL[M]); P_,g_=R2.TAB[M][0],R2.TAB[M][1]; P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    langs=sorted(set(Wall.Language_ID)); cache={l:H.words(l,P,Wall,Ball) for l in langs if FAM.get(l) not in ('IE','creole')}; prev=pd.read_csv('reliable_reliable.csv'); seen=RR.DONE|{frozenset((a,b)) for a,b in zip(prev.recipient,prev.witness)}
    selfs=lambda X,lx: np.array([S2.score(X[n,:lx[n]],X[n,:lx[n]],P_,g_,.6) for n in range(len(lx))]); sf={l:selfs(cache[l][1],cache[l][2]) for l in cache}; rows=[]; runs=[]; audit=[]
    for rec,wit in itertools.permutations(sorted(cache),2):
        if frozenset((rec,wit)) in seen or FAM.get(rec,rec)==FAM.get(wit,wit): continue
        hit=cache[wit][0].label[cache[wit][0].label.str.contains(rec[:5])]
        if rec in ('MandarinChinese','Indonesian') or len(hit)>=5:
            audit.append(dict(ranked=rec,witness=wit,labels_matched='; '.join(f'{k} x{v}' for k,v in hit.value_counts().head(4).items()) or 'fixed rule (Mandarin, Indonesian)')); continue
        Wd,RA,rl=cache[rec]; Wp,A,la=cache[wit]
        def omap(con):
            o=collections.defaultdict(list)
            for n,c in enumerate(con): o[c].append(n)
            return o
        Z=S2.simmat(RA,rl,A,la,P_,g_,.6).astype(float)/np.maximum(np.minimum(sf[rec][:,None],sf[wit][None,:]),1e-6); p,_=AD.chance(Z,Wd.con.values,omap(Wp.con.values)); L,m=AD.bh(p)
        ps,_=AD.chance(Z,Wd.con.values,omap(np.random.default_rng(0).permutation(Wp.con.values))); Ls,_=AD.bh(ps); runs.append(dict(ranked=rec,witness=wit,listed=len(L),shuffled_listed=len(Ls)))
        rows+=[dict(ranked=rec,witness=wit,form_id=Wd.ID[i],form=Wd.Form[i],label=Wd.label[i],chance_value=p[i]) for i in L]
    Wd_=pd.DataFrame(rows); Wd_.to_csv(_o2+'_words.csv',index=False); R_=pd.DataFrame(runs); R_.to_csv(_o2+'_runs.csv',index=False); pd.DataFrame(audit).to_csv(_o2+'_audit.csv',index=False)
    U=Wd_.drop_duplicates(['ranked','form_id']).copy(); U['loan']=U.label.fillna('')!=''; u1=float(U.loan.mean()); per=U.groupby('ranked').agg(unique_listed=('loan','size'),labelled=('loan','sum')); per['share']=per.labelled/per.unique_listed
    per['all_labelled_loans']=[int((cache[l][0].label!='').sum()) for l in per.index]; per['coverage']=per.labelled/per.all_labelled_loans; big=per[per.unique_listed>=10]; u2=float(big.share.mean()); r=np.random.default_rng(1); bs=[big.share.values[r.integers(0,len(big),len(big))].mean() for _ in range(2000)]; lo,hi=np.percentile(bs,[2.5,97.5])
    u3=R_.shuffled_listed.sum()/max(R_.listed.sum(),1); per.round(3).to_csv(_o2+'_per_language.csv')
    print(f'runs {len(R_)} | listed in all {len(Wd_)} | UNIQUE words {len(U)}, labelled {int(U.loan.sum())} ({u1:.3f})'); print(per.round(2).to_string()); print(f'ranked languages with no listed word: {sorted(set(R_.ranked)-set(per.index))}')
    print(f'U1 unique words labelled {u1:.3f} (needed .85) {"yes" if u1>=.85 else "no"} | U2 equal-weight mean over {len(big)} languages with 10 or more: {u2:.3f}, 95% interval {lo:.3f} to {hi:.3f} (needed .80) {"yes" if u2>=.8 else "no"} | U3 shuffled {int(R_.shuffled_listed.sum())} against real {int(R_.listed.sum())}: {u3:.3f} (at most .10) {"yes" if u3<=.10 else "no"} | GOAL {"MET" if (u1>=.85 and u2>=.8 and u3<=.10) else "NOT met"}')
    print('pairs excluded by the name rule:',len(audit)); print(pd.DataFrame(audit).to_string())
