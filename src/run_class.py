"""Repair 3 for the lost-donor search: compare like with like. FROZEN and committed before running.
Section 63's lists held many unlabelled native words, yet shuffling meanings listed nothing. One cause that fits both facts: a verb is compared with the
witness's verb for the same meaning, but its chance value was taken against ALL the witness's words, mostly nouns. If the verbs of two languages each
carry their own citation ending or prefix (Malagasy mi-/man-, Mapudungun -n, Quechua -na), verb-to-verb scores run higher than verb-to-noun scores for
reasons that have nothing to do with borrowing, and shuffling across all words hides that.
REPAIR, fixed now: the chance value of a word is taken against the witness's words of other meanings IN THE SAME WORD CLASS (the database's classes:
  Noun; Verb; all others together). The calibration shuffle also stays inside the class. Everything else is the single-witness search of section 61:
  finer chance value, list = Benjamini-Hochberg at 10 percent.
CHECKS per run: L1 at least 10 words; L2 at least 80 percent carry the withheld donor's label; C shuffled list at most 5 words.
COUNTED RUNS: pairings of unrelated borrowers never scored in any section, both directions, 12 runs:
  English withheld: Hawaiian-Japanese, Hawaiian-Hausa, Hawaiian-Swahili, Japanese-Swahili
  Russian withheld: Archi-Sakha, Archi-KildinSaami
GOAL: at least 9 of the 12 runs meet all three checks.
Printed beside each, not counted: the same list with the old chance value (all words), to show what the repair changes.
python run_class.py <ids cldf folder> <out prefix> x x"""
import sys; _ok=sys.argv[2]
import run_withheld as H
from run_withheld import *
import adapt as AD
PAIRS=[('Hawaiian','Japanese','English'),('Hawaiian','Hausa','English'),('Hawaiian','Swahili','English'),('Japanese','Swahili','English'),('Archi','Sakha','Russian'),('Archi','KildinSaami','Russian')]
def chance_class(Z,cons,o,rcl,acl):
    p=np.full(Z.shape[0],np.nan); masks={c:(acl==c) for c in set(acl)}
    for n,c in enumerate(cons):
        js=o.get(c)
        if not js: continue
        obs=Z[n,js].max(); rest=masks.get(rcl[n],np.zeros(Z.shape[1],bool)).copy(); rest[js]=False
        if rest.sum()<50: continue
        z=Z[n,rest]; u=np.quantile(z,.9); ex=z[z>u]-u
        q=.1*np.exp(-(obs-u)/max(ex.mean(),1e-9)) if (obs>u and len(ex)>=20) else ((z>=obs).sum()+1)/(len(z)+1); p[n]=1-(1-min(q,1.))**len(js)
    return p
def run(rec,wit,target,P_,g_,P,Wall,Ball):
    Wd,RA,rl=H.words(rec,P,Wall,Ball); Wp,A,la=H.words(wit,P,Wall,Ball); t=Wd.label.str.contains(target).values; lab=Wd.label.values; cl=lambda W: np.array([x if x in ('Noun','Verb') else 'Other' for x in W.Parameter_ID.map(P.Semantic_category)]); rcl,acl=cl(Wd),cl(Wp)
    selfs=lambda X,lx: np.array([S2.score(X[n,:lx[n]],X[n,:lx[n]],P_,g_,.6) for n in range(len(lx))]); Z=S2.simmat(RA,rl,A,la,P_,g_,.6).astype(float)/np.maximum(np.minimum(selfs(RA,rl)[:,None],selfs(A,la)[None,:]),1e-6)
    def omap(con):
        o=collections.defaultdict(list)
        for n,c in enumerate(con): o[c].append(n)
        return o
    ac=Wp.con.values.copy(); p=chance_class(Z,Wd.con.values,omap(ac),rcl,acl); L,m=AD.bh(p); sh=ac.copy(); r=np.random.default_rng(0)
    for c in set(acl): ix=np.nonzero(acl==c)[0]; sh[ix]=ac[r.permutation(ix)]
    Ls,_=AD.bh(chance_class(Z,Wd.con.values,omap(sh),rcl,acl)); pold,_=AD.chance(Z,Wd.con.values,omap(ac)); Lo,_=AD.bh(pold)
    k=len(L); s=float(t[L].mean()) if k else 0.; L1=k>=10; L2=s>=.8; Cc=len(Ls)<=5
    print(f'{rec} against {wit}, {target} withheld: ranked {m}, {target}-labelled {int(t[~np.isnan(p)].sum())} | list {k}, from the donor {int(t[L].sum())} ({s:.2f}), other loan label {int(((~t[L])&(lab[L]!="")).sum())} | shuffled list {len(Ls)} | L1 {"yes" if L1 else "no"} L2 {"yes" if L2 else "no"} C {"yes" if Cc else "no"} | old chance value (not counted): list {len(Lo)}, {t[Lo].mean() if len(Lo) else 0:.2f}'); print('   not from the donor:','; '.join(f'{Wd.Form[i]} [{lab[i] or "-"}]' for i in L[~t[L]][:10]),flush=True)
    return dict(recipient=rec,witness=wit,withheld=target,ranked=m,listed=k,listed_target=int(t[L].sum()),share=round(s,3),shuffled_list=len(Ls),old_listed=len(Lo),old_share=round(float(t[Lo].mean()) if len(Lo) else 0.,3),L1=L1,L2=L2,C=Cc)
if __name__=='__main__':
    R2.TAB[M]=R2.train_table(T.MODEL[M]); P_,g_=R2.TAB[M][0],R2.TAB[M][1]; P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    out=[run(x,y,d,P_,g_,P,Wall,Ball) for a,b,d in PAIRS for x,y in ((a,b),(b,a))]; n=sum(r['L1'] and r['L2'] and r['C'] for r in out); print(f'COUNTED RUNS: {n} of 12 meet all three checks; goal (at least 9) {"MET" if n>=9 else "NOT met"}'); pd.DataFrame(out).to_csv(_ok+'_class.csv',index=False)
