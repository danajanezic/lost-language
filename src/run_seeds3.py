"""The seed experiment with the reviewer's corrections (issue #61). FROZEN and committed before running.
The reviewer reproduced section 81 (29 of 124 held-out pairs with seeds, 13 without) and asked for: donor and source word kept together by row; a hit
to count only if the search picked the right partner; repeated splits; precision of the short lists too.
CHANGES, fixed now:
  - TRUE PAIR: a kept word of the ranked language and a witness word of the same meaning such that some source row of the one and some source row of
    the other BOTH name the withheld donor and their source words agree (spellings stripped of marks, difflib ratio .75 or more). Source words from
    rows naming another donor are not used.
  - A held-out true pair counts as FOUND only if its word is listed AND the search's best same-meaning partner for it is the true partner.
  - 20 random splits into seeds and held-out halves (seeds 0 to 19) for each of the six runs.
  Everything else as run_seeds2.py (English removed; 50 pseudo-counts, three rounds; Benjamini-Hochberg 10 percent; seed words removed in both arms).
CHECKS: R1 in at least 5 of the 6 runs the seeded search finds more held-out pairs than the unseeded one, summed over the 20 splits;
        R2 summed over all runs and splits, the seeded search finds at least 1.5 times as many;
        R3 of all words on the seeded lists, summed over runs and splits, at least 85 percent carry the withheld donor's label (short lists included).
GOAL: all three. Reported: per run, the spread over splits.
python run_seeds3.py <ids cldf folder> <out prefix> x x"""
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
    Bi=Ball[(Ball.Source_relation=='immediate')&Ball.Source_word.notna()]; rowsrc=collections.defaultdict(list)
    for fid,lg_,w_ in zip(Bi.Target_Form_ID,Bi.Source_languoid.fillna(''),Bi.Source_word):
        if norm(w_): rowsrc[fid].append((lg_,norm(w_)))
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
        Z0=zm(P0); true=[]; tw=lambda fid: [w for lg_,w in rowsrc.get(fid,()) if target in lg_]
        for n in np.nonzero(keep&t)[0]:
            xs=tw(Wd.ID[n]); js=[j for j in o.get(con[n],()) if tp[j] and xs and any(difflib.SequenceMatcher(None,x,y).ratio()>=.75 for x in xs for y in tw(Wp.ID[j]))]
            if js: true.append((n,js[int(np.argmax(Z0[n,js]))]))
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
            p,best=AD.chance(zm(Pm),con,o); p[~keep]=np.nan; p[list(drop)]=np.nan; L,m=AD.bh(p); return L,best
        partner=dict(true); f0=f1=n1=l1=0; sp=[]
        for split in range(20):
            perm=np.random.default_rng(split).permutation(len(true)); seeds=[true[i] for i in perm[:len(true)//2]]; held=[true[i][0] for i in perm[len(true)//2:]]; drop=[i for i,_ in seeds]
            L0,b0=lst(P0,drop); L,b1=lst(table(seeds),drop); s0=set(L0); s1=set(L); h0=sum(1 for n in held if n in s0 and b0[n]==partner[n]); h1=sum(1 for n in held if n in s1 and b1[n]==partner[n]); f0+=h0; f1+=h1; n1+=len(L); l1+=int(t[L].sum()); sp.append((h0,h1,len(held)))
        a_=np.array(sp); print(f'{rec} against {wit}, {target} withheld: true pairs {len(true)} | held-out pairs found over 20 splits: unseeded {f0}, seeded {f1} of {int(a_[:,2].sum())} | per split, seeded minus unseeded: min {int((a_[:,1]-a_[:,0]).min())}, median {np.median(a_[:,1]-a_[:,0]):.1f}, max {int((a_[:,1]-a_[:,0]).max())}; splits where seeded is ahead {int((a_[:,1]>a_[:,0]).sum())}, behind {int((a_[:,1]<a_[:,0]).sum())} | seeded lists: {n1} words, donor-labelled {l1}',flush=True)
        out.append(dict(recipient=rec,witness=wit,withheld=target,true_pairs=len(true),held_total=int(a_[:,2].sum()),unseeded_found=f0,seeded_found=f1,splits_ahead=int((a_[:,1]>a_[:,0]).sum()),splits_behind=int((a_[:,1]<a_[:,0]).sum()),seeded_words=n1,seeded_donor=l1))
    D_=pd.DataFrame(out); D_.to_csv(_os+'_seeds3.csv',index=False); r1=int((D_.seeded_found>D_.unseeded_found).sum()); r2=D_.seeded_found.sum()/max(D_.unseeded_found.sum(),1); r3=D_.seeded_donor.sum()/max(D_.seeded_words.sum(),1)
    print(f'R1 runs where seeded finds more: {r1} of 6 (needed 5) {"yes" if r1>=5 else "no"} | R2 seeded {int(D_.seeded_found.sum())} against unseeded {int(D_.unseeded_found.sum())} of {int(D_.held_total.sum())}: ratio {r2:.2f} (needed 1.5) {"yes" if r2>=1.5 else "no"} | R3 seeded lists donor-labelled {int(D_.seeded_donor.sum())} of {int(D_.seeded_words.sum())} = {r3:.3f} (needed .85) {"yes" if r3>=.85 else "no"} | GOAL {"MET" if (r1>=5 and r2>=1.5 and r3>=.85) else "NOT met"}')
