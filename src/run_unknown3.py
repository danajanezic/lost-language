"""The joined search with known-source vocabularies that cover the same meanings. FROZEN and committed before running.
Section 66's lists were clean but short because the survey lists used for known sources lack the meanings where loans cluster. The loanword database
itself holds full vocabularies, on the same meaning list and in sounds, for a few languages that are known sources of others: English and Hausa. Here
they serve as the known sources. Nothing else is changed from run_unknown2.py: a word is searched only if a known list covers its meaning; words a
known source explains are set aside (chance value at most .05 divided by the number of known lists); the rest are searched against the witness
(finer chance value, Benjamini-Hochberg 10 percent). The withheld donor and its relatives (Mandarin for Chinese) are given nowhere.
RUNS (ranked, witness | withheld | known):
  Swahili, Hausa | Arabic | English        Hausa, Swahili | Arabic | English        Swahili, Kanuri | Arabic | English
  Kanuri, Swahili | Arabic | English, Hausa        Hausa, TarifiytBerber | Arabic | English        Kanuri, TarifiytBerber | Arabic | English, Hausa
  Japanese, Vietnamese | Chinese | English        Vietnamese, Japanese | Chinese | English
  All these pairs were scored before, without this step or with the thinner lists; that is declared. The lists of this script have not been seen.
CHECKS: J1 of the runs that list 10 words or more, at least 80 percent have 80 percent or more from the withheld donor;
        J2 at least 4 of the 8 runs list 10 words or more.
GOAL: both.
python run_unknown3.py <ids cldf folder> <out prefix> x x"""
import sys; _ou=sys.argv[2]; _idsu=sys.argv[1]
import run_withheld as H
from run_withheld import *
import adapt as AD
RUNS=[('Swahili','Hausa','Arabic',['English']),('Hausa','Swahili','Arabic',['English']),('Swahili','Kanuri','Arabic',['English']),('Kanuri','Swahili','Arabic',['English','Hausa']),('Hausa','TarifiytBerber','Arabic',['English']),('Kanuri','TarifiytBerber','Arabic',['English','Hausa']),('Japanese','Vietnamese','Chinese',['English']),('Vietnamese','Japanese','Chinese',['English'])]
if __name__=='__main__':
    R2.TAB[M]=R2.train_table(T.MODEL[M]); P_,g_=R2.TAB[M][0],R2.TAB[M][1]; P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    I=pd.read_csv(_idsu+'forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); Lg=pd.read_csv(_idsu+'languages.csv',dtype=str).set_index('ID').Name; Pi=pd.read_csv(_idsu+'parameters.csv',dtype=str).set_index('ID'); I['l']=I.Language_ID.map(Lg); I['con']=I.Parameter_ID.map(Pi.Concepticon_ID); I=I.dropna(subset=['con'])
    def known(name):
        Wk,A,la=H.words(name,P,Wall,Ball); o=collections.defaultdict(list)
        for n,c in enumerate(Wk.con.values): o[c].append(n)
        return A,la,o
    selfs=lambda X,lx: np.array([S2.score(X[n,:lx[n]],X[n,:lx[n]],P_,g_,.6) for n in range(len(lx))]); out=[]
    def zmat(RA,rl,A,la): return S2.simmat(RA,rl,A,la,P_,g_,.6).astype(float)/np.maximum(np.minimum(selfs(RA,rl)[:,None],selfs(A,la)[None,:]),1e-6)
    for rec,wit,target,ks in RUNS:
        Wd,RA,rl=H.words(rec,P,Wall,Ball); Wp,A,la=H.words(wit,P,Wall,Ball); t=Wd.label.str.contains(target).values; lab=Wd.label.values; pk=np.ones(len(rl)); chk=np.zeros(len(rl),bool)
        for k in ks:
            KA,kl,ko=known(k); assert len(kl)>300,k; Z=zmat(RA,rl,KA,kl)
            for n,c in enumerate(Wd.con.values):
                js=ko.get(c)
                if js: chk[n]=True; obs=Z[n,js].max(); rest=np.ones(Z.shape[1],bool); rest[js]=False; q=((Z[n,rest]>=obs).sum()+1)/(rest.sum()+1); pk[n]=min(pk[n],1-(1-q)**len(js))
        expl=pk<=.05/len(ks); o=collections.defaultdict(list)
        for n,c in enumerate(Wp.con.values): o[c].append(n)
        p,_=AD.chance(zmat(RA,rl,A,la),Wd.con.values,o); L0,_=AD.bh(p); p2=p.copy(); p2[expl|~chk]=np.nan; L,m=AD.bh(p2); k_=len(L); s=float(t[L].mean()) if k_ else 0.; L1=k_>=10; L2=s>=.8
        print(f'{rec} against {wit}, {target} withheld, known {"+".join(ks)}: words {len(rl)}, could be checked {int(chk.sum())}, set aside {int(expl.sum())} (of them {target}-labelled {int((expl&t).sum())}) | list {k_}, from the withheld donor {int(t[L].sum())} ({s:.2f}), other loan label {int(((~t[L])&(lab[L]!="")).sum())} | L1 {"yes" if L1 else "no"} L2 {"yes" if L2 else "no"} | without the set-aside step (not counted): list {len(L0)}, {t[L0].mean() if len(L0) else 0:.2f}'); print('   not from the withheld donor:','; '.join(f'{Wd.Form[i]} [{lab[i] or "-"}]' for i in L[~t[L]][:10]),flush=True)
        out.append(dict(recipient=rec,witness=wit,withheld=target,known='+'.join(ks),words=len(rl),set_aside=int(expl.sum()),target_set_aside=int((expl&t).sum()),listed=k_,listed_target=int(t[L].sum()),share=round(s,3),plain_listed=len(L0),plain_share=round(float(t[L0].mean()) if len(L0) else 0.,3),L1=L1,L2=L2))
    D_=pd.DataFrame(out); sp=D_[D_.listed>=10]; j1=float((sp.share>=.8).mean()) if len(sp) else 0.
    print(f'RUNS with a list of 10 or more: {len(sp)} of 8 | of those 80% or more from the withheld donor: {int((sp.share>=.8).sum())} ({j1:.2f}) | J1 {"yes" if j1>=.8 else "no"} J2 {"yes" if len(sp)>=4 else "no"} | GOAL {"MET" if (j1>=.8 and len(sp)>=4) else "NOT met"}'); D_.to_csv(_ou+'_unknown3.csv',index=False)
