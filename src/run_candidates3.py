"""Section 89 again with the stricter count of shared words that review issue #61 asks for. FROZEN and committed before running.
Section 89 found that the tool's candidate list names 70 percent of a shared layer with 86 percent of candidates being loans. Its count of shared words
pooled all source words of a form and did not check which partner the search picked. Here:
  - a ranked word is SHARED only if one of its source rows and one source row of a witness word of the same meaning name the SAME donor (one of the
    names in DON below, English left out) and their source words agree (spellings stripped of marks, difflib ratio .75 or more);
  - a shared word counts as FOUND only if it is on the candidate list AND the search's best same-meaning partner for it is such a true partner.
Everything else is run_candidates2.py: the 79 pairs, English removed, the tool's candidate rule with 20 shuffles.
CHECKS, the same bars as section 89: Q1 pooled recall at least 65 percent; Q2 pooled share of candidates with a loan label at least 80 percent.
GOAL: both.
python run_candidates3.py <ids cldf folder> <out prefix> x x     (run where bulk_same_source.csv is)"""
import sys; _or=sys.argv[2]
import run_withheld as H
from run_withheld import *
import adapt as AD, unicodedata as U, difflib
norm=lambda w: ''.join(c for c in U.normalize('NFD',str(w).lower()) if c.isalpha() and not U.combining(c))
if __name__=='__main__':
    R2.TAB[M]=R2.train_table(T.MODEL[M]); P0,g_=R2.TAB[M][0],R2.TAB[M][1]; P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    DON=['Arabic','Chinese','Spanish','Russian','French','Malay','Portuguese','Persian','Hindi','Latin','Dutch','German','Swahili','Hausa','Quechua','Turk','Mongol','Nahuatl','Avar','Kanuri','Javanese','Sanskrit','Pali','Khmer']
    Bi=Ball[(Ball.Source_relation=='immediate')&Ball.Source_word.notna()]; rs=collections.defaultdict(list); eng=lambda x: ('English' in x) or ('Tok Pisin' in x)
    for fid,lg_,w_ in zip(Bi.Target_Form_ID,Bi.Source_languoid.fillna(''),Bi.Source_word):
        for dn in DON:
            if dn in lg_ and norm(w_): rs[fid].append((dn,norm(w_)))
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
        Z=S2.simmat(RA,rl,A,la,P0,g_,.6).astype(float)/np.maximum(np.minimum(sr[:,None],sb[None,:]),1e-6); con=Wd.con.values; p,_=AD.chance(Z,con,o); elig=np.nonzero(~np.isnan(p))[0]; lg=lambda q: np.where(keep,-np.log10(np.clip(q,1e-300,1)),np.nan); shs=[]
        for s_ in range(20):
            c2=con.copy(); c2[elig]=con[elig][np.random.default_rng(s_).permutation(len(elig))]; shs.append(lg(AD.chance(Z,c2,o)[0]))
        sc=lg(p); idx=np.nonzero(~np.isnan(sc))[0]; od=idx[np.argsort(-sc[idx],kind='stable')]; S_=np.sort(np.concatenate([x[~np.isnan(x)] for x in shs])); kb=0
        for k in range(1,len(od)+1):
            if (len(S_)-np.searchsorted(S_,sc[od[k-1]],side='left'))/20<=.10*k: kb=k
        L=od[:kb]; Ls=set(L); sh=[]; don=collections.Counter()
        _,best=AD.chance(Z,con,o); found=0
        for n in np.nonzero(keep)[0]:
            xs=rs.get(Wd.ID[n],[])
            if not xs: continue
            tj=[j for j in o.get(con[n],()) if any(d1==d2 and difflib.SequenceMatcher(None,x,y).ratio()>=.75 for d1,x in xs for d2,y in rs.get(Wp.ID[j],[]))]
            if tj:
                sh.append(n); don[xs[0][0]]+=1
                if n in Ls and best[n] in tj: found+=1
        lab=Wd.label.values; rec=found/max(len(sh),1); out.append(dict(ranked=a,witness=b,main_donor=don.most_common(1)[0][0] if don else '',shared=len(sh),listed=len(L),shared_listed=found,recall=round(rec,3),listed_labelled=int((lab[L]!='').sum())))
        print(f'{a} against {b} ({out[-1]["main_donor"]}): shared {len(sh)}, list {len(L)}, found {found} ({rec:.2f}), listed with a loan label {out[-1]["listed_labelled"]}',flush=True)
    D_=pd.DataFrame(out); D_.to_csv(_or+'_candidates3.csv',index=False); D_=D_[D_.shared>0]; q1=D_.shared_listed.sum()/D_.shared.sum(); q2=D_.listed_labelled.sum()/max(D_.listed.sum(),1)
    print(D_.groupby('main_donor').agg(pairs=('recall','size'),median_recall=('recall','median'),shared=('shared','sum'),found=('shared_listed','sum'),listed=('listed','sum'),labelled=('listed_labelled','sum')).round(2).sort_values('pairs',ascending=False).to_string())
    print(f'Q1 pooled recall {int(D_.shared_listed.sum())} of {int(D_.shared.sum())} = {q1:.3f} (needed .65) {"yes" if q1>=.65 else "no"} | Q2 candidates with a loan label {int(D_.listed_labelled.sum())} of {int(D_.listed.sum())} = {q2:.3f} (needed .80) {"yes" if q2>=.8 else "no"} | pairs with 10 candidates or more {float((D_.listed>=10).mean()):.3f} | GOAL {"MET" if (q1>=.65 and q2>=.8) else "NOT met"}')
