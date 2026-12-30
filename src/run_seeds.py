"""A few known pairs as seeds: can the search then find the rest of an old layer? FROZEN and committed before running.
Sections 61 to 69: the words of an old layer cannot be named, because the general table does not know the sound changes that separate them, and
learning those changes from the two vocabularies alone drowned in noise (section 62). A lost-language study rarely starts from nothing: a specialist
has a handful of pairs believed to belong together. Tested here with known answers: give the search 40 true pairs as seeds, let it learn the pair's own
correspondences from them, and ask it for the rest.
PROCEDURE: English removed as the known source (section 68). TRUE PAIRS: kept words of the ranked language labelled with the withheld donor whose meaning
  has a donor-labelled word in the witness (the best-fitting such word is its partner). 40 of them are drawn at random (seed 0) as SEEDS. The table is
  adjusted from the seeds as in adapt.py (aligned sound pairs counted, table moved towards them, 50 pseudo-counts of the general table, three rounds).
  The seed words are then taken out and every other kept word is searched against the witness with the adjusted table (finer chance value,
  Benjamini-Hochberg at 10 percent).
RUNS (ranked, witness | withheld): Swahili, Hausa | Arabic; Hausa, Swahili | Arabic; Kanuri, Swahili | Arabic; Swahili, Kanuri | Arabic;
  Vietnamese, Japanese | Chinese; Japanese, Vietnamese | Chinese; WhiteHmong, Vietnamese | Chinese; Vietnamese, WhiteHmong | Chinese.
CHECKS per run: G1 at least 20 words listed (seeds not counted); G2 at least 80 percent of them carry the withheld donor's label.
GOAL: at least 5 of the 8 runs meet both.
Printed beside, not counted: the same list with NO seeds (general table), and an upper bound with ALL true pairs used as seeds and kept in the ranking
(the table has then seen the answers; if even that fails, no table of this kind can do it).
python run_seeds.py <ids cldf folder> <out prefix> x x"""
import sys; _os=sys.argv[2]
import run_withheld as H
from run_withheld import *
import adapt as AD
RUNS=[('Swahili','Hausa','Arabic'),('Hausa','Swahili','Arabic'),('Kanuri','Swahili','Arabic'),('Swahili','Kanuri','Arabic'),('Vietnamese','Japanese','Chinese'),('Japanese','Vietnamese','Chinese'),('WhiteHmong','Vietnamese','Chinese'),('Vietnamese','WhiteHmong','Chinese')]
if __name__=='__main__':
    R2.TAB[M]=R2.train_table(T.MODEL[M]); P0,g_=R2.TAB[M][0],R2.TAB[M][1]; P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    We,EA,el=H.words('English',P,Wall,Ball); eo=collections.defaultdict(list)
    for n,c in enumerate(We.con.values): eo[c].append(n)
    out=[]
    for rec,wit,target in RUNS:
        Wd,RA,rl=H.words(rec,P,Wall,Ball); Wp,A,la=H.words(wit,P,Wall,Ball); t=Wd.label.str.contains(target).values; tp=Wp.label.str.contains(target).values; con=Wd.con.values
        selfs=lambda X,lx: np.array([S2.score(X[n,:lx[n]],X[n,:lx[n]],P0,g_,.6) for n in range(len(lx))]); sr=selfs(RA,rl); den=np.maximum(np.minimum(sr[:,None],selfs(A,la)[None,:]),1e-6); zm=lambda Pm: S2.simmat(RA,rl,A,la,Pm,g_,.6).astype(float)/den
        Ze=S2.simmat(RA,rl,EA,el,P0,g_,.6).astype(float)/np.maximum(np.minimum(sr[:,None],selfs(EA,el)[None,:]),1e-6); keep=np.zeros(len(rl),bool)
        for n,c in enumerate(con):
            js=eo.get(c)
            if js: obs=Ze[n,js].max(); rest=np.ones(Ze.shape[1],bool); rest[js]=False; q=((Ze[n,rest]>=obs).sum()+1)/(rest.sum()+1); keep[n]=(1-(1-q)**len(js))>.05
        o=collections.defaultdict(list)
        for n,c in enumerate(Wp.con.values): o[c].append(n)
        Z0=zm(P0); true=[]
        for n in np.nonzero(keep&t)[0]:
            js=[j for j in o.get(con[n],()) if tp[j]]
            if js: true.append((n,js[int(np.argmax(Z0[n,js]))]))
        r=np.random.default_rng(0); seeds=[true[i] for i in r.permutation(len(true))[:40]]
        fa=np.bincount(np.concatenate([RA[n,:rl[n]] for n in range(len(rl))]),minlength=S2.K0)+1.; fb=np.bincount(np.concatenate([A[n,:la[n]] for n in range(len(la))]),minlength=S2.K0)+1.; E=np.outer(fa/fa.sum(),fb/fb.sum()); e0=E*np.exp(P0); e0/=e0.sum()
        def table(pairs,w=50.):
            Pm=P0.copy()
            for _ in range(3):
                C=np.zeros((S2.K0,S2.K0))
                for i,j in pairs:
                    for x,y in S2.align(RA[i,:rl[i]],A[j,:la[j]],Pm,g_):
                        if x>=0 and y>=0: C[x,y]+=1
                q=(C+w*e0)/(C.sum()+w); Pm=np.clip(P0+np.log(q/e0),-4,5)
            return Pm
        def lst(Pm,drop):
            p,_=AD.chance(zm(Pm),con,o); p[~keep]=np.nan; p[list(drop)]=np.nan; L,m=AD.bh(p); return L
        L0=lst(P0,[i for i,_ in seeds]); L=lst(table(seeds),[i for i,_ in seeds]); Lu=lst(table(true),[]); k=len(L); s=float(t[L].mean()) if k else 0.; G1=k>=20; G2=s>=.8
        print(f'{rec} against {wit}, {target} withheld: true pairs {len(true)}, seeds {len(seeds)}, true pairs left to find {len(true)-len(seeds)} | with seeds: list {k}, from the donor {int(t[L].sum())} ({s:.2f}) | G1 {"yes" if G1 else "no"} G2 {"yes" if G2 else "no"} | no seeds: {len(L0)}, {t[L0].mean() if len(L0) else 0:.2f} | upper bound, all true pairs as seeds: {len(Lu)}, {t[Lu].mean() if len(Lu) else 0:.2f}',flush=True)
        out.append(dict(recipient=rec,witness=wit,withheld=target,true_pairs=len(true),left_to_find=len(true)-len(seeds),listed=k,listed_target=int(t[L].sum()),share=round(s,3),noseed_listed=len(L0),noseed_target=int(t[L0].sum()),upper_listed=len(Lu),upper_target=int(t[Lu].sum()),G1=G1,G2=G2))
    n=sum(x['G1'] and x['G2'] for x in out); print(f'RUNS: {n} of 8 meet both checks; goal (at least 5) {"MET" if n>=5 else "NOT met"}'); pd.DataFrame(out).to_csv(_os+'_seeds.csv',index=False)
