"""Is the search a reliable finder of LOANWORDS, whatever their source? FROZEN and committed before running.
run_reliable.py missed its goal: only 7 of 14 lists were 80 percent "right", where right meant a donor the witness is labelled with. A count made
afterwards showed what the "wrong" words were: 286 of the 299 listed words carry a loan label of some kind (French plastik, Russian radio). The lists
are lists of borrowed words; what failed was naming their source. That count was made after the fact on runs already seen, so it proves nothing. Here
it is the counted claim, on every pairing not yet scored.
SEARCH, unchanged: one witness, general table, finer chance value against all the witness's words, list = Benjamini-Hochberg 10 percent.
RUNS by rule: every ordered pair (ranked language, witness) of the World Loanword Database with
  - neither Indo-European nor a creole, and the two in different families (FAM of run_reliable.py);
  - the ranked language not itself a donor of the witness (its name in 5 or more of the witness's labels; Mandarin and Indonesian are also never
    ranked, since "Chinese" and "Malay" label them as donors): its native words would rightly match and carry no label;
  - not scored by any earlier section (DONE of run_reliable.py plus the 36 runs of run_reliable.py itself).
No shared donor is required: most pairs share nothing, and there the right answer is an empty list.
CHECKS:
  W1 of all listed words pooled over the runs, at least 90 percent carry a loan label in the database
  W2 of the runs that list 10 words or more, at least 80 percent have 80 percent or more labelled loans
  W3 at least 20 runs list 10 words or more
GOAL: all three. Unlabelled words count against the claim even where the database may simply lack the label.
The shuffled check is not repeated here (it passed in 130 of 131 earlier runs at this list level).
python run_loanfinder.py <ids cldf folder> <out prefix> x x"""
import sys; _ol=sys.argv[2]
import run_reliable as RR
from run_reliable import *
if __name__=='__main__':
    R2.TAB[M]=R2.train_table(T.MODEL[M]); P_,g_=R2.TAB[M][0],R2.TAB[M][1]; P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    langs=sorted(set(Wall.Language_ID)); cache={l:H.words(l,P,Wall,Ball) for l in langs if FAM.get(l) not in ('IE','creole')}; prev=pd.read_csv('reliable_reliable.csv'); seen=RR.DONE|{frozenset((a,b)) for a,b in zip(prev.recipient,prev.witness)}; out=[]
    selfs=lambda X,lx: np.array([S2.score(X[n,:lx[n]],X[n,:lx[n]],P_,g_,.6) for n in range(len(lx))]); sf={l:selfs(cache[l][1],cache[l][2]) for l in cache}
    for rec,wit in itertools.permutations(sorted(cache),2):
        if frozenset((rec,wit)) in seen or FAM.get(rec,rec)==FAM.get(wit,wit) or rec in ('MandarinChinese','Indonesian') or cache[wit][0].label.str.contains(rec[:5]).sum()>=5: continue
        Wd,RA,rl=cache[rec]; Wp,A,la=cache[wit]; o=collections.defaultdict(list)
        for n,c in enumerate(Wp.con.values): o[c].append(n)
        Z=S2.simmat(RA,rl,A,la,P_,g_,.6).astype(float)/np.maximum(np.minimum(sf[rec][:,None],sf[wit][None,:]),1e-6); p,_=AD.chance(Z,Wd.con.values,o); L,m=AD.bh(p); lab=Wd.label.values; k=len(L); a=int((lab[L]!='').sum())
        out.append(dict(recipient=rec,witness=wit,ranked=m,listed=k,labelled=a,base=round(float((lab!='').mean()),3),unlabelled_words='; '.join(Wd.Form[i] for i in L[lab[L]==''][:8])))
        if k>=10: print(f'{rec} against {wit}: list {k}, labelled loans {a} ({a/k:.2f}) | not labelled: {out[-1]["unlabelled_words"]}',flush=True)
    D_=pd.DataFrame(out); D_.to_csv(_ol+'_loanfinder.csv',index=False); sp=D_[D_.listed>=10]; w1=D_.labelled.sum()/max(D_.listed.sum(),1); w2=float((sp.labelled/sp.listed>=.8).mean()) if len(sp) else 0.
    print(f'RUNS {len(D_)} | runs listing nothing {int((D_.listed==0).sum())} | words listed in all {int(D_.listed.sum())}, labelled loans {int(D_.labelled.sum())} ({w1:.3f}) | runs with 10 or more: {len(sp)}, of those 80% or more labelled: {int((sp.labelled/sp.listed>=.8).sum())} ({w2:.2f})'); print(f'W1 {"yes" if w1>=.9 else "no"} | W2 {"yes" if w2>=.8 else "no"} | W3 {"yes" if len(sp)>=20 else "no"} | GOAL {"MET" if (w1>=.9 and w2>=.8 and len(sp)>=20) else "NOT met"}')
