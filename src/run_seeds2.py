"""The seed experiment again, with pairs that really are the same word. FROZEN and committed before running.
Section 78 is withdrawn (section 80): its seeds were pairs that share a donor label, three in four of which are different words. Here a TRUE PAIR is
a kept word of the ranked language and a witness word of the same meaning, both labelled with the withheld donor, whose recorded source words agree
(spellings stripped of marks, similarity .75 or more by difflib's ratio), as in section 80.
PROCEDURE as in run_seeds.py otherwise: English removed; a random half of the true pairs (seed 0) are SEEDS; the table is adjusted from them (50
pseudo-counts, three rounds); the seed words are taken out; the rest is searched (finer chance value, Benjamini-Hochberg 10 percent). The unseeded
search is run on the same words (seed words taken out too), so the two lists differ only by the table.
RUNS: Swahili and Hausa both ways, Kanuri and Swahili both ways (Arabic); Vietnamese and Japanese both ways (Chinese). White Hmong and Vietnamese
are left out: they have five true pairs.
CHECKS: H1 in at least 4 of the 6 runs the seeded list holds MORE of the held-out true pairs than the unseeded list;
        H2 every seeded list of 10 words or more is at least 80 percent donor-labelled.
GOAL: both. Printed, not counted: the in-sample upper bound (table adjusted on all true pairs, none removed).
python run_seeds2.py <ids cldf folder> <out prefix> x x"""
import sys; _os=sys.argv[2]
import run_withheld as H
from run_withheld import *
import adapt as AD, unicodedata as U, difflib
RUNS=[('Swahili','Hausa','Arabic'),('Hausa','Swahili','Arabic'),('Kanuri','Swahili','Arabic'),('Swahili','Kanuri','Arabic'),('Vietnamese','Japanese','Chinese'),('Japanese','Vietnamese','Chinese')]
norm=lambda w: ''.join(c for c in U.normalize('NFD',str(w).lower()) if c.isalpha() and not U.combining(c))
def same(a,b):
    A_=[norm(x) for x in a.split(' | ') if norm(x)]; B_=[norm(x) for x in b.split(' | ') if norm(x)]
    return any(difflib.SequenceMatcher(None,x,y).ratio()>=.75 for x in A_ for y in B_)
if __name__=='__main__':
    R2.TAB[M]=R2.train_table(T.MODEL[M]); P0,g_=R2.TAB[M][0],R2.TAB[M][1]; P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    Bi=Ball[Ball.Source_relation=='immediate']; sw=Bi.groupby('Target_Form_ID').Source_word.apply(lambda x:' | '.join(sorted(set(str(v) for v in x if isinstance(v,str))))).to_dict()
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
            a_=sw.get(Wd.ID[n],''); js=[j for j in o.get(con[n],()) if tp[j] and a_ and sw.get(Wp.ID[j],'') and same(a_,sw.get(Wp.ID[j],''))]
            if js: true.append((n,js[int(np.argmax(Z0[n,js]))]))
        r=np.random.default_rng(0); perm=r.permutation(len(true)); seeds=[true[i] for i in perm[:len(true)//2]]; held=set(true[i][0] for i in perm[len(true)//2:])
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
        drop=[i for i,_ in seeds]; L0=lst(P0,drop); L=lst(table(seeds),drop); Lu=lst(table(true),[]); h0=len(set(L0)&held); h1=len(set(L)&held); k=len(L); s=float(t[L].mean()) if k else 0.
        print(f'{rec} against {wit}, {target} withheld: true pairs {len(true)}, seeds {len(seeds)}, held out {len(held)} | unseeded list {len(L0)}, held-out true pairs on it {h0} | seeded list {k}, held-out true pairs on it {h1}, donor-labelled {s:.2f} | in-sample upper bound: list {len(Lu)}, true pairs on it {len(set(Lu)&set(i for i,_ in true))} of {len(true)}',flush=True)
        out.append(dict(recipient=rec,witness=wit,withheld=target,true_pairs=len(true),seeds=len(seeds),held_out=len(held),unseeded_listed=len(L0),unseeded_held=h0,seeded_listed=k,seeded_held=h1,seeded_share=round(s,3),upper_listed=len(Lu),upper_true=len(set(Lu)&set(i for i,_ in true)),more=h1>h0,H2=(k<10 or s>=.8)))
    n=sum(x['more'] for x in out); h2=all(x['H2'] for x in out); print(f'seeded list holds more held-out true pairs in {n} of 6 runs (needed 4) | H2 {"yes" if h2 else "no"} | GOAL {"MET" if (n>=4 and h2) else "NOT met"}'); pd.DataFrame(out).to_csv(_os+'_seeds2.csv',index=False)
