"""How much of a shared layer does the strict list name, now that "shared" is counted properly? FROZEN and committed before running.
Section 80: the earlier count of shared words was three to four times too large. With shared words counted by source word (section 82's count), this
run measures, on every pair that has a layer worth the name, what share of it the strict list names and how clean the list is.
PAIRS: every pair in results/bulk_same_source.csv (the 658 pairs of sections 76 and 77) with 20 or more same-source shared words.
SEARCH: unchanged. English removed as the known source; finer chance value; Benjamini-Hochberg at 10 percent.
A ranked word is SHARED if its recorded source word agrees (spelling similarity .75 or more) with that of a witness word of the same meaning, and it is
not labelled English or Tok Pisin (section 82). Shared words that English explains away are out of both the list and the count.
CHECKS: N1 recall: the median over pairs of (shared words on the list) / (shared words) is at least 40 percent;
        N2 precision: of all listed words pooled, at least 85 percent carry a loan label;
        N3 at least 80 percent of the pairs list 10 words or more.
GOAL: all three. Reported: recall and list size for every pair, and recall by the donor that the pair shares most.
python run_recall.py <ids cldf folder> <out prefix> x x     (run where bulk_same_source.csv is)"""
import sys; _or=sys.argv[2]
import run_withheld as H
from run_withheld import *
import adapt as AD, unicodedata as U, difflib
norm=lambda w: ''.join(c for c in U.normalize('NFD',str(w).lower()) if c.isalpha() and not U.combining(c))
if __name__=='__main__':
    R2.TAB[M]=R2.train_table(T.MODEL[M]); P0,g_=R2.TAB[M][0],R2.TAB[M][1]; P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    Bi=Ball[Ball.Source_relation=='immediate']; sw=Bi.groupby('Target_Form_ID').Source_word.apply(lambda x:[norm(v) for v in set(x) if isinstance(v,str) and norm(v)]).to_dict(); eng=lambda x: ('English' in x) or ('Tok Pisin' in x)
    d=pd.read_csv('bulk_same_source.csv'); d=d[d.same_source>=20].drop_duplicates(['ranked','witness']); print(len(d),'pairs',flush=True); cache={}; keepd={}
    We,EA,el=H.words('English',P,Wall,Ball); eo=collections.defaultdict(list)
    for n,c in enumerate(We.con.values): eo[c].append(n)
    selfs=lambda X,lx: np.array([S2.score(X[n,:lx[n]],X[n,:lx[n]],P0,g_,.6) for n in range(len(lx))]); se=selfs(EA,el)
    def get(l):
        if l not in cache:
            Wd,RA,rl=H.words(l,P,Wall,Ball); sr=selfs(RA,rl); Ze=S2.simmat(RA,rl,EA,el,P0,g_,.6).astype(float)/np.maximum(np.minimum(sr[:,None],se[None,:]),1e-6); keep=np.zeros(len(rl),bool)
            for n,c in enumerate(Wd.con.values):
                js=eo.get(c)
                if js: obs=Ze[n,js].max(); rest=np.ones(Ze.shape[1],bool); rest[js]=False; q=((Ze[n,rest]>=obs).sum()+1)/(rest.sum()+1); keep[n]=(1-(1-q)**len(js))>.05
            cache[l]=(Wd,RA,rl,sr,keep)
        return cache[l]
    out=[]
    for a,b in zip(d.ranked,d.witness):
        Wd,RA,rl,sr,keep=get(a); Wp,A,la,sb,_=get(b); o=collections.defaultdict(list)
        for n,c in enumerate(Wp.con.values): o[c].append(n)
        Z=S2.simmat(RA,rl,A,la,P0,g_,.6).astype(float)/np.maximum(np.minimum(sr[:,None],sb[None,:]),1e-6); p,_=AD.chance(Z,Wd.con.values,o); p[~keep]=np.nan; L,_=AD.bh(p); Ls=set(L); sh=[]; don=collections.Counter()
        for n in np.nonzero(keep)[0]:
            lb=Wd.label.values[n]
            if not lb or eng(lb): continue
            xs=sw.get(Wd.ID[n],[]); ys=[y for j in o.get(Wd.con.values[n],()) if not eng(Wp.label.values[j]) for y in sw.get(Wp.ID[j],[])]
            if xs and ys and any(difflib.SequenceMatcher(None,x,y).ratio()>=.75 for x in xs for y in ys): sh.append(n); don[lb.split('+')[0].split(' (')[0]]+=1
        lab=Wd.label.values; rec=len(set(sh)&Ls)/max(len(sh),1); out.append(dict(ranked=a,witness=b,main_donor=don.most_common(1)[0][0] if don else '',shared=len(sh),listed=len(L),shared_listed=len(set(sh)&Ls),recall=round(rec,3),listed_labelled=int((lab[L]!='').sum())))
        print(f'{a} against {b} ({out[-1]["main_donor"]}): shared {len(sh)}, list {len(L)}, shared on list {len(set(sh)&Ls)} ({rec:.2f}), listed with a loan label {out[-1]["listed_labelled"]}',flush=True)
    D_=pd.DataFrame(out); D_.to_csv(_or+'_recall.csv',index=False); D_=D_[D_.shared>0]; n1=float(D_.recall.median()); n2=D_.listed_labelled.sum()/max(D_.listed.sum(),1); n3=float((D_.listed>=10).mean())
    print(D_.groupby('main_donor').agg(pairs=('recall','size'),median_recall=('recall','median'),shared=('shared','median'),listed=('listed','median')).round(2).sort_values('pairs',ascending=False).to_string())
    print(f'N1 median recall {n1:.3f} (needed .40) {"yes" if n1>=.4 else "no"} | N2 listed words with a loan label {n2:.3f} (needed .85) {"yes" if n2>=.85 else "no"} | N3 pairs listing 10 or more {n3:.3f} (needed .80) {"yes" if n3>=.8 else "no"} | GOAL {"MET" if (n1>=.4 and n2>=.85 and n3>=.8) else "NOT met"}')
