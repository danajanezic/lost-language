"""A second source of evidence for old layers: does the word look foreign in its own language? FROZEN and committed before running.
Section 78: comparing sounds with the witness cannot by itself name the words of an old layer. Borrowed words often keep sound sequences that are rare in
the borrowing language. That is evidence from inside the ranked language, independent of the witness, and it can be used to narrow the search before
the list rule is applied, which makes the rule easier to pass.
PROCEDURE, fixed now. English removed as the known source. For every kept word of the ranked language a FOREIGNNESS score: the mean, over its pairs of
  neighbouring sounds (word edges included), of minus the log of how often that pair occurs among the language's other words (the word itself left
  out; one pseudo-count per possible pair). The fifth of the kept words with the highest score are the CANDIDATES. The search against the witness
  (general table, finer chance value) is then run on the candidates only, and the Benjamini-Hochberg rule at 10 percent is applied among them.
RUNS: the eight old-layer runs of section 78 (Arabic: Swahili and Hausa both ways, Kanuri and Swahili both ways; Chinese: Vietnamese and Japanese
  both ways, White Hmong and Vietnamese both ways).
CHECKS per run: F1 at least 20 words listed; F2 at least 80 percent carry the withheld donor's label. GOAL: at least 4 of the 8 runs meet both.
Reported: the share of withheld-donor words among the candidates against their share among all kept words (does foreignness pick them out at all?),
and the list without the narrowing.
python run_foreign.py <ids cldf folder> <out prefix> x x"""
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
        K=S2.K0+1; seqs=[[K-1]+list(RA[n,:rl[n]])+[K-1] for n in range(len(rl))]; C=np.ones((K,K))
        for q_ in seqs:
            for x,y in zip(q_[:-1],q_[1:]): C[x,y]+=1
        tot=C.sum(); f=np.zeros(len(rl))
        for n,q_ in enumerate(seqs):
            prs=list(zip(q_[:-1],q_[1:])); own=collections.Counter(prs); f[n]=np.mean([-np.log((C[x,y]-own[(x,y)])/(tot-len(prs))) for x,y in prs])
        cut=np.quantile(f[keep],.8); cand=keep&(f>=cut); p,_=AD.chance(zm(P0),con,o); p0=p.copy(); p0[~keep]=np.nan; L0,_=AD.bh(p0); p1=p.copy(); p1[~cand]=np.nan; L,m=AD.bh(p1); k=len(L); s=float(t[L].mean()) if k else 0.; F1=k>=20; F2=s>=.8
        print(f'{rec} against {wit}, {target} withheld: kept {int(keep.sum())}, {target}-labelled {t[keep].mean():.3f} | candidates {int(cand.sum())}, {target}-labelled {t[cand].mean():.3f} | list among candidates {k}, from the donor {int(t[L].sum())} ({s:.2f}) | F1 {"yes" if F1 else "no"} F2 {"yes" if F2 else "no"} | without narrowing: {len(L0)}, {t[L0].mean() if len(L0) else 0:.2f}',flush=True)
        out.append(dict(recipient=rec,witness=wit,withheld=target,kept=int(keep.sum()),share_kept=round(float(t[keep].mean()),3),candidates=int(cand.sum()),share_candidates=round(float(t[cand].mean()),3),listed=k,listed_target=int(t[L].sum()),share=round(s,3),plain_listed=len(L0),F1=F1,F2=F2))
    n=sum(x['F1'] and x['F2'] for x in out); print(f'RUNS: {n} of 8 meet both checks; goal (at least 4) {"MET" if n>=4 else "NOT met"}'); pd.DataFrame(out).to_csv(_os+'_foreign.csv',index=False)
