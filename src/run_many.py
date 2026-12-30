"""Which words belong to an old layer? Evidence added over several witnesses. FROZEN and committed before running.
Section 68: an old layer is detectable in bulk, but a single word's chance value against one witness (near .005 for a true pair) is never enough.
The one honest way to get more evidence per word is more witnesses: a word that fits its counterpart in three other borrowers is far less likely to be
chance than one that fits in one. Section 60 tried two witnesses with a rule that assumed they were independent, and it let noise in. Here:
  - each kept word's chance values against all witnesses that have its meaning are combined by Fisher's method (sum of -2 log p, chi-square);
  - the list is NOT cut by a formula that assumes independence. The whole search is repeated 20 times with the ranked language's meanings shuffled
    (seeds 0 to 19), which keeps the witnesses' resemblance to each other intact; the list is the longest top-k of the real ranking for which the
    average number of shuffled words scoring as high is at most 10 percent of k;
  - English (full vocabulary) is the known source and words it explains are removed first, as in section 68.
RUNS (ranked | witnesses | withheld):
  Swahili | Hausa, Kanuri, TarifiytBerber, Archi | Arabic        Hausa | Swahili, TarifiytBerber, Archi | Arabic
  Kanuri | Swahili, TarifiytBerber, Archi | Arabic               Archi | Swahili, Hausa, Kanuri, TarifiytBerber | Arabic
  Japanese | Vietnamese, WhiteHmong | Chinese      Vietnamese | Japanese, WhiteHmong | Chinese      WhiteHmong | Japanese, Vietnamese | Chinese
  (Hausa and Kanuri are not each other's witnesses: they borrowed from each other directly.)
CHECKS per run: M1 at least 20 words listed; M2 at least 80 percent of them carry the withheld donor's label.
GOAL: at least 5 of the 7 runs meet both. Printed beside, not counted: the best single-witness list by the same shuffle rule.
python run_many.py <ids cldf folder> <out prefix> x x"""
import sys; _om=sys.argv[2]
import run_withheld as H
from run_withheld import *
import adapt as AD
from scipy.stats import chi2
RUNS=[('Swahili',['Hausa','Kanuri','TarifiytBerber','Archi'],'Arabic'),('Hausa',['Swahili','TarifiytBerber','Archi'],'Arabic'),('Kanuri',['Swahili','TarifiytBerber','Archi'],'Arabic'),('Archi',['Swahili','Hausa','Kanuri','TarifiytBerber'],'Arabic'),
      ('Japanese',['Vietnamese','WhiteHmong'],'Chinese'),('Vietnamese',['Japanese','WhiteHmong'],'Chinese'),('WhiteHmong',['Japanese','Vietnamese'],'Chinese')]
def cut(real,shuf):
    """real: scores (higher better, nan = not ranked); shuf: list of score arrays. Longest top-k with mean shuffled count at or above the k-th real score <= 10% of k"""
    idx=np.nonzero(~np.isnan(real))[0]; o=idx[np.argsort(-real[idx],kind='stable')]; S=np.sort(np.concatenate([x[~np.isnan(x)] for x in shuf])); best=0
    for k in range(1,len(o)+1):
        if (len(S)-np.searchsorted(S,real[o[k-1]],side='left'))/len(shuf)<=.10*k: best=k
    return o[:best]
if __name__=='__main__':
    R2.TAB[M]=R2.train_table(T.MODEL[M]); P_,g_=R2.TAB[M][0],R2.TAB[M][1]; P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    selfs=lambda X,lx: np.array([S2.score(X[n,:lx[n]],X[n,:lx[n]],P_,g_,.6) for n in range(len(lx))]); zmat=lambda RA,rl,A,la: S2.simmat(RA,rl,A,la,P_,g_,.6).astype(float)/np.maximum(np.minimum(selfs(RA,rl)[:,None],selfs(A,la)[None,:]),1e-6)
    We,EA,el=H.words('English',P,Wall,Ball); eo=collections.defaultdict(list)
    for n,c in enumerate(We.con.values): eo[c].append(n)
    out=[]
    for rec,wits,target in RUNS:
        Wd,RA,rl=H.words(rec,P,Wall,Ball); t=Wd.label.str.contains(target).values; lab=Wd.label.values; Ze=zmat(RA,rl,EA,el); keep=np.zeros(len(rl),bool)
        for n,c in enumerate(Wd.con.values):
            js=eo.get(c)
            if js: obs=Ze[n,js].max(); rest=np.ones(Ze.shape[1],bool); rest[js]=False; q=((Ze[n,rest]>=obs).sum()+1)/(rest.sum()+1); keep[n]=(1-(1-q)**len(js))>.05
        W=[]
        for w in wits:
            Wp,A,la=H.words(w,P,Wall,Ball); o=collections.defaultdict(list)
            for n,c in enumerate(Wp.con.values): o[c].append(n)
            W.append((zmat(RA,rl,A,la),o))
        def scores(con):
            ps=np.vstack([AD.chance(Z,con,o)[0] for Z,o in W]); ps[:,~keep]=np.nan; k=(~np.isnan(ps)).sum(0); X=-2*np.nansum(np.log(np.clip(ps,1e-300,1)),axis=0); comb=np.where(k>0,-np.log10(np.clip(chi2.sf(X,2*np.maximum(k,1)),1e-300,1)),np.nan); return comb,-np.log10(ps)
        rc,rs=scores(Wd.con.values); sh=[scores(np.random.default_rng(s).permutation(Wd.con.values)) for s in range(20)]; L=cut(rc,[x[0] for x in sh]); k_=len(L); s=float(t[L].mean()) if k_ else 0.
        singles=[]
        for j,w in enumerate(wits): l1=cut(rs[j],[x[1][j] for x in sh]); singles.append(f'{w} {len(l1)} at {t[l1].mean() if len(l1) else 0:.2f}')
        M1=k_>=20; M2=s>=.8
        print(f'{rec} against {"+".join(wits)}, {target} withheld: kept {int(keep.sum())} of {len(rl)}, {target}-labelled among kept {int((keep&t).sum())} | list {k_}, from the withheld donor {int(t[L].sum())} ({s:.2f}), other loan label {int(((~t[L])&(lab[L]!="")).sum())}, no label {int((lab[L]=="").sum())} | M1 {"yes" if M1 else "no"} M2 {"yes" if M2 else "no"}'); print('   single witnesses, same rule (not counted):',' | '.join(singles)); print('   not from the withheld donor:','; '.join(f'{Wd.Form[i]} [{lab[i] or "-"}]' for i in L[~t[L]][:10]),flush=True)
        out.append(dict(recipient=rec,witnesses='+'.join(wits),withheld=target,kept=int(keep.sum()),target_kept=int((keep&t).sum()),listed=k_,listed_target=int(t[L].sum()),share=round(s,3),singles=' | '.join(singles),M1=M1,M2=M2))
    n=sum(r['M1'] and r['M2'] for r in out); print(f'RUNS: {n} of 7 meet both checks; goal (at least 5) {"MET" if n>=5 else "NOT met"}'); pd.DataFrame(out).to_csv(_om+'_many.csv',index=False)
