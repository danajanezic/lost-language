"""A chance value taken from both sides. FROZEN and committed before running.
Section 83: the strict list names 59 percent of the shared words (1,883 of 3,193) over 79 pairs, and the same pair can do well in one direction and
badly in the other (Hausa against Swahili 12 of 29; Swahili against Hausa 2 of 28). The chance value of a pair has so far been taken from one side
only: how the ranked word's partner compares with the witness's other words. The partner can be judged the same way from its own side: how the ranked
word compares with the ranked language's other words as a match for the partner.
CHANGE, fixed now: for each ranked word and its best same-meaning partner, both chance values are computed (same tail fit, same allowance for several
  same-meaning words on the side being searched), and the pair gets twice the smaller of the two (capped at 1). Doubling the smaller of two chance
  values is valid whatever the dependence between them. Everything else is run_recall.py: same 79 pairs, English removed, Benjamini-Hochberg 10 percent.
CHECKS: Y1 pooled recall (shared words on a list / shared words) is at least 62 percent, three points above section 83's 59.0;
        Y2 pooled share of listed words with a loan label is at least 88 percent;
        Y3 calibration: on the first 20 pairs, with the witness's meanings shuffled (seed 0), the words listed are at most 1 percent of those listed
           for real on the same pairs.
GOAL: all three. Reported: the share of pairs listing 10 words or more (72 percent in section 83).
python run_sym.py <ids cldf folder> <out prefix> x x     (run where bulk_same_source.csv is)"""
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
    def both(Z,conA,conB):
        o=collections.defaultdict(list); oa=collections.defaultdict(list)
        for n,c in enumerate(conB): o[c].append(n)
        for n,c in enumerate(conA): oa[c].append(n)
        pf,best=AD.chance(Z,conA,o); p=np.full(len(conA),np.nan)
        for n in np.nonzero(~np.isnan(pf))[0]:
            j=best[n]; ks=oa[conA[n]]; rest=np.ones(Z.shape[0],bool); rest[ks]=False; z=Z[rest,j]; obs=Z[n,j]; u=np.quantile(z,.9); ex=z[z>u]-u
            q=.1*np.exp(-(obs-u)/max(ex.mean(),1e-9)) if (obs>u and len(ex)>=20) else ((z>=obs).sum()+1)/(len(z)+1); pr=1-(1-min(q,1.))**len(ks); p[n]=min(1.,2*min(pf[n],pr))
        return p,o
    out=[]; shuf_real=0; shuf_null=0
    for a,b in zip(d.ranked,d.witness):
        Wd,RA,rl,sr,keep=get(a); Wp,A,la,sb,_=get(b)
        Z=S2.simmat(RA,rl,A,la,P0,g_,.6).astype(float)/np.maximum(np.minimum(sr[:,None],sb[None,:]),1e-6); p,o=both(Z,Wd.con.values,Wp.con.values); p[~keep]=np.nan; L,_=AD.bh(p); Ls=set(L); sh=[]; don=collections.Counter()
        if len(out)<20:
            ps,_=both(Z,Wd.con.values,np.random.default_rng(0).permutation(Wp.con.values)); ps[~keep]=np.nan; shuf_real+=len(L); shuf_null+=len(AD.bh(ps)[0])
        for n in np.nonzero(keep)[0]:
            lb=Wd.label.values[n]
            if not lb or eng(lb): continue
            xs=sw.get(Wd.ID[n],[]); ys=[y for j in o.get(Wd.con.values[n],()) if not eng(Wp.label.values[j]) for y in sw.get(Wp.ID[j],[])]
            if xs and ys and any(difflib.SequenceMatcher(None,x,y).ratio()>=.75 for x in xs for y in ys): sh.append(n); don[lb.split('+')[0].split(' (')[0]]+=1
        lab=Wd.label.values; rec=len(set(sh)&Ls)/max(len(sh),1); out.append(dict(ranked=a,witness=b,main_donor=don.most_common(1)[0][0] if don else '',shared=len(sh),listed=len(L),shared_listed=len(set(sh)&Ls),recall=round(rec,3),listed_labelled=int((lab[L]!='').sum())))
        print(f'{a} against {b} ({out[-1]["main_donor"]}): shared {len(sh)}, list {len(L)}, shared on list {len(set(sh)&Ls)} ({rec:.2f}), listed with a loan label {out[-1]["listed_labelled"]}',flush=True)
    D_=pd.DataFrame(out); D_.to_csv(_or+'_sym.csv',index=False); D_=D_[D_.shared>0]; y1=D_.shared_listed.sum()/D_.shared.sum(); y2=D_.listed_labelled.sum()/max(D_.listed.sum(),1); y3=shuf_null/max(shuf_real,1)
    print(D_.groupby('main_donor').agg(pairs=('recall','size'),median_recall=('recall','median'),shared=('shared','sum'),found=('shared_listed','sum')).round(2).sort_values('pairs',ascending=False).to_string())
    print(f'Y1 pooled recall {int(D_.shared_listed.sum())} of {int(D_.shared.sum())} = {y1:.3f} (needed .62) {"yes" if y1>=.62 else "no"} | Y2 listed with a loan label {int(D_.listed_labelled.sum())} of {int(D_.listed.sum())} = {y2:.3f} (needed .88) {"yes" if y2>=.88 else "no"} | Y3 shuffled {shuf_null} against real {shuf_real} on 20 pairs = {y3:.4f} (at most .01) {"yes" if y3<=.01 else "no"} | pairs listing 10 or more {float((D_.listed>=10).mean()):.3f}, median recall {float(D_.recall.median()):.3f} | GOAL {"MET" if (y1>=.62 and y2>=.88 and y3<=.01) else "NOT met"}')
