"""The strict list as its own seeds. FROZEN and committed before running.
Section 81: a dozen true pairs given as seeds let the search find more of the rest. Section 62 had tried to learn a pair's correspondences from the
data alone and failed, using every pair with a chance value of .05 or less, half of them chance matches. The strict list is a much cleaner set (nine
in ten are loans, section 83). So: let the search seed itself from its own strict list.
PROCEDURE, fixed now. Step 1 is section 83's search (English removed, general table, Benjamini-Hochberg 10 percent). If step 1 lists 10 pairs or more,
  the table is adjusted from those pairs (each listed word with its best same-meaning partner) exactly as seeds were in section 81 (50 pseudo-counts,
  three rounds), and the search is run again with the adjusted table on all kept words. The FINAL LIST is everything listed in step 1 or step 2.
  With fewer than 10 pairs in step 1 the final list is step 1's.
PAIRS: the 79 pairs of section 83.
CHECKS: Z1 pooled recall at least 62 percent (59.0 in section 83); Z2 pooled share of listed words with a loan label at least 88 percent;
        Z3 calibration: on the first 20 pairs, the whole procedure with the witness's meanings shuffled (seed 0) lists at most 1 percent of what it
           lists for real on those pairs.
GOAL: all three.
python run_selfseed.py <ids cldf folder> <out prefix> x x     (run where bulk_same_source.csv is)"""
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
    def proc(Wd,RA,rl,sr,keep,Wp,A,la,sb,conB):
        o=collections.defaultdict(list)
        for n,c in enumerate(conB): o[c].append(n)
        den=np.maximum(np.minimum(sr[:,None],sb[None,:]),1e-6); zm=lambda Pm: S2.simmat(RA,rl,A,la,Pm,g_,.6).astype(float)/den; con=Wd.con.values
        p,best=AD.chance(zm(P0),con,o); p[~keep]=np.nan; L1,_=AD.bh(p)
        if len(L1)<10: return set(L1),o,len(L1)
        fa=np.bincount(np.concatenate([RA[n,:rl[n]] for n in range(len(rl))]),minlength=S2.K0)+1.; fb=np.bincount(np.concatenate([A[n,:la[n]] for n in range(len(la))]),minlength=S2.K0)+1.; E=np.outer(fa/fa.sum(),fb/fb.sum()); e0=E*np.exp(P0); e0/=e0.sum(); Pm=P0.copy()
        for _ in range(3):
            C=np.zeros((S2.K0,S2.K0))
            for n in L1:
                for x,y in S2.align(RA[n,:rl[n]],A[best[n],:la[best[n]]],Pm,g_):
                    if x>=0 and y>=0: C[x,y]+=1
            q=(C+50.*e0)/(C.sum()+50.); Pm=np.clip(P0+np.log(q/e0),-4,5)
        p2,_=AD.chance(zm(Pm),con,o); p2[~keep]=np.nan; L2,_=AD.bh(p2); return set(L1)|set(L2),o,len(L1)
    out=[]; shuf_real=0; shuf_null=0
    for a,b in zip(d.ranked,d.witness):
        Wd,RA,rl,sr,keep=get(a); Wp,A,la,sb,_=get(b); Ls,o,n1=proc(Wd,RA,rl,sr,keep,Wp,A,la,sb,Wp.con.values); L=np.array(sorted(Ls),dtype=int); sh=[]; don=collections.Counter()
        if len(out)<20: shuf_real+=len(Ls); shuf_null+=len(proc(Wd,RA,rl,sr,keep,Wp,A,la,sb,np.random.default_rng(0).permutation(Wp.con.values))[0])
        for n in np.nonzero(keep)[0]:
            lb=Wd.label.values[n]
            if not lb or eng(lb): continue
            xs=sw.get(Wd.ID[n],[]); ys=[y for j in o.get(Wd.con.values[n],()) if not eng(Wp.label.values[j]) for y in sw.get(Wp.ID[j],[])]
            if xs and ys and any(difflib.SequenceMatcher(None,x,y).ratio()>=.75 for x in xs for y in ys): sh.append(n); don[lb.split('+')[0].split(' (')[0]]+=1
        lab=Wd.label.values; rec=len(set(sh)&Ls)/max(len(sh),1); out.append(dict(ranked=a,witness=b,main_donor=don.most_common(1)[0][0] if don else '',shared=len(sh),listed=len(L),shared_listed=len(set(sh)&Ls),recall=round(rec,3),listed_labelled=int((lab[L]!='').sum()) if len(L) else 0,step1=n1))
        print(f'{a} against {b} ({out[-1]["main_donor"]}): shared {len(sh)}, step 1 list {n1}, final list {len(L)}, shared on list {len(set(sh)&Ls)} ({rec:.2f}), listed with a loan label {out[-1]["listed_labelled"]}',flush=True)
    D_=pd.DataFrame(out); D_.to_csv(_or+'_selfseed.csv',index=False); D_=D_[D_.shared>0]; y1=D_.shared_listed.sum()/D_.shared.sum(); y2=D_.listed_labelled.sum()/max(D_.listed.sum(),1); y3=shuf_null/max(shuf_real,1)
    print(D_.groupby('main_donor').agg(pairs=('recall','size'),median_recall=('recall','median'),shared=('shared','sum'),found=('shared_listed','sum')).round(2).sort_values('pairs',ascending=False).to_string())
    print(f'Z1 pooled recall {int(D_.shared_listed.sum())} of {int(D_.shared.sum())} = {y1:.3f} (needed .62) {"yes" if y1>=.62 else "no"} | Z2 listed with a loan label {int(D_.listed_labelled.sum())} of {int(D_.listed.sum())} = {y2:.3f} (needed .88) {"yes" if y2>=.88 else "no"} | Z3 shuffled {shuf_null} against real {shuf_real} on 20 pairs = {y3:.4f} (at most .01) {"yes" if y3<=.01 else "no"} | pairs listing 10 or more {float((D_.listed>=10).mean()):.3f}, median recall {float(D_.recall.median()):.3f} | GOAL {"MET" if (y1>=.62 and y2>=.88 and y3<=.01) else "NOT met"}')
