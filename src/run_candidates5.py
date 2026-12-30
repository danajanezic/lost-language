"""Review issue #64, first point: the candidate list by donor, word by word, on all 79 pairs. FROZEN and committed before running.
The reviewer split section 91 by each pair's main donor: Spanish-led pairs 74.9 percent, the rest 56.9; and noted that the 86 percent label rate
left out the two pairs with no shared word by the strict count (123 candidates) and does not show a common donor.
Same procedure as run_candidates3.py (candidate list as the tool makes it; a shared word = a source row of the ranked word and of a same-meaning
witness word name the same donor with agreeing source words; found = on the list with a true partner as the search's best partner). New here:
every shared word is filed under ITS donor (the donor name of the agreeing rows; the first in alphabetical order if several), not its pair's
main donor, and candidates are counted over all 79 pairs, those with nothing shared included.
CHECKS Q1 shared words not from Spanish: at least 55 percent found.
       Q2 no donor with 100 shared words or more under 50 percent (Chinese is expected to fail: sections 83, 89, 91).
       Q3 over all 79 pairs, at least 50 percent of the candidates have a true same-source partner as best partner.
       Q4 over all 79 pairs, at least 80 percent of the candidates carry a loan label.
GOAL: all four. The pooled figures were seen in section 91 and in the reviewer's rerun; the word-level split by donor and Q3 were not.
python run_candidates5.py <ids cldf folder> <out prefix> x x     (run where bulk_same_source.csv is)"""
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
    out=[]; words=[]
    for a,b in zip(d.ranked,d.witness):
        Wd,RA,rl,sr,keep=get(a); Wp,A,la,sb,_=get(b); o=collections.defaultdict(list)
        for n,c in enumerate(Wp.con.values): o[c].append(n)
        Z=S2.simmat(RA,rl,A,la,P0,g_,.6).astype(float)/np.maximum(np.minimum(sr[:,None],sb[None,:]),1e-6); con=Wd.con.values; p,_=AD.chance(Z,con,o); elig=np.nonzero(~np.isnan(p))[0]; lg=lambda q: np.where(keep,-np.log10(np.clip(q,1e-300,1)),np.nan); shs=[]
        for s_ in range(20):
            c2=con.copy(); c2[elig]=con[elig][np.random.default_rng(s_).permutation(len(elig))]; shs.append(lg(AD.chance(Z,c2,o)[0]))
        sc=lg(p); idx=np.nonzero(~np.isnan(sc))[0]; od=idx[np.argsort(-sc[idx],kind='stable')]; S_=np.sort(np.concatenate([x[~np.isnan(x)] for x in shs])); kb=0
        for k in range(1,len(od)+1):
            if (len(S_)-np.searchsorted(S_,sc[od[k-1]],side='left'))/20<=.10*k: kb=k
        L=od[:kb]; Ls=set(L); sh=[]; don=collections.Counter(); ctrue=0
        _,best=AD.chance(Z,con,o); found=0
        for n in np.nonzero(keep)[0]:
            xs=rs.get(Wd.ID[n],[])
            if not xs: continue
            tj=[j for j in o.get(con[n],()) if any(d1==d2 and difflib.SequenceMatcher(None,x,y).ratio()>=.75 for d1,x in xs for d2,y in rs.get(Wp.ID[j],[]))]
            if tj:
                dd=sorted({d1 for d1,x in xs for j in tj for d2,y in rs.get(Wp.ID[j],[]) if d1==d2 and difflib.SequenceMatcher(None,x,y).ratio()>=.75}); f_=bool(n in Ls and best[n] in tj)
                sh.append(n); don[xs[0][0]]+=1; words.append(dict(ranked=a,witness=b,donor=dd[0],found=f_)); ctrue+=f_
                if f_: found+=1
        lab=Wd.label.values; rec=found/max(len(sh),1); out.append(dict(ranked=a,witness=b,main_donor=don.most_common(1)[0][0] if don else '',shared=len(sh),listed=len(L),shared_listed=found,recall=round(rec,3),listed_labelled=int((lab[L]!='').sum()),listed_true=int(ctrue)))
        print(f'{a} against {b} ({out[-1]["main_donor"]}): shared {len(sh)}, list {len(L)}, found {found} ({rec:.2f}), listed with a loan label {out[-1]["listed_labelled"]}',flush=True)
    D_=pd.DataFrame(out); D_.to_csv(_or+'_candidates5.csv',index=False); Wd_=pd.DataFrame(words); Wd_.to_csv(_or+'_candidates5_words.csv',index=False)
    g=Wd_.groupby('donor').found.agg(['size','sum']); g['recall']=(g['sum']/g['size']).round(3); print(g.sort_values('size',ascending=False).to_string()); ns=Wd_[Wd_.donor!='Spanish']; q1=ns.found.mean(); big=g[g['size']>=100]; low=list(big[big.recall<.5].index)
    q3=D_.listed_true.sum()/max(D_.listed.sum(),1); q4=D_.listed_labelled.sum()/max(D_.listed.sum(),1); z=D_[D_.shared==0]
    print(f"Q1 words not from Spanish: {int(ns.found.sum())} of {len(ns)} = {q1:.3f} (needed .55) | Q2 donors with 100 words or more under .50: {low} (needed none) | Q3 all 79 pairs, candidates with a true same-source partner {int(D_.listed_true.sum())} of {int(D_.listed.sum())} = {q3:.3f} (needed .50) | Q4 with any loan label {q4:.3f} (needed .80) | pairs with nothing shared by this count: {len(z)}, their candidates {int(z.listed.sum())}, labelled {int(z.listed_labelled.sum())} |",'GOAL MET' if q1>=.55 and not low and q3>=.5 and q4>=.8 else 'GOAL MISSED'); print('DONE')
