"""From "borrowed" to "borrowed from something unknown": the two steps joined. FROZEN and committed before running.
Section 65: with nothing but two vocabularies the search lists borrowed words reliably but cannot say from where. Section 58: setting aside words that
a KNOWN source explains leaves the unexplained layer. Joined, they give the search a lost-language study needs: the ranked language's vocabulary, one
other borrower as witness, and word lists of the sources already known for the ranked language. The donor to be found, and its relatives, are withheld
everywhere. Words that a known source explains are set aside (chance value at most .05 divided by the number of known lists, as in section 58); the
rest are searched against the witness as in section 65 (finer chance value, Benjamini-Hochberg at 10 percent).
Known sources are taken from the survey (ordinary spelling, as in section 58). Languages that themselves borrowed heavily from the withheld donor are
not given as known sources (Persian, Avar, Lak, Kumyk and Azerbaijani carry Arabic and Russian words and would "explain" them away); that choice is
made now, on general knowledge, not on results.
RUNS (ranked, witness | withheld | known sources given):
  Swahili, Hausa | Arabic | English, Portuguese          Swahili, TarifiytBerber | Arabic | English, Portuguese
  Hausa, Swahili | Arabic | English, French              Kanuri, TarifiytBerber | Arabic | English, French, Hausa
  TarifiytBerber, Kanuri | Arabic | Spanish, French, Latin      TarifiytBerber, Swahili | Arabic | Spanish, French, Latin
  Archi, TarifiytBerber | Arabic | Russian               Archi, Swahili | Arabic | Russian
  KildinSaami, Bezhta | Russian | Finnish, Estonian, Swedish, Danish      KildinSaami, Sakha | Russian | Finnish, Estonian, Swedish, Danish
  These pairs were scored before WITHOUT the set-aside step (most failed on mixed sources); the joined search on them is new.
CHECKS per run: L1 at least 10 words listed; L2 at least 80 percent of them carry the withheld donor's label.
GOAL: at least 7 of the 10 runs meet both. Printed beside each, not counted: the list without the set-aside step.
python run_unknown.py <ids cldf folder> <out prefix> x x"""
import sys; _ou=sys.argv[2]; _idsu=sys.argv[1]
import run_withheld as H
from run_withheld import *
import adapt as AD
RUNS=[('Swahili','Hausa','Arabic',['English','Portuguese']),('Swahili','TarifiytBerber','Arabic',['English','Portuguese']),('Hausa','Swahili','Arabic',['English','French']),('Kanuri','TarifiytBerber','Arabic',['English','French','Hausa']),
      ('TarifiytBerber','Kanuri','Arabic',['Spanish','French','Latin']),('TarifiytBerber','Swahili','Arabic',['Spanish','French','Latin']),('Archi','TarifiytBerber','Arabic',['Russian']),('Archi','Swahili','Arabic',['Russian']),
      ('KildinSaami','Bezhta','Russian',['Finnish','Estonian','Swedish','Danish']),('KildinSaami','Sakha','Russian',['Finnish','Estonian','Swedish','Danish'])]
if __name__=='__main__':
    R2.TAB[M]=R2.train_table(T.MODEL[M]); P_,g_=R2.TAB[M][0],R2.TAB[M][1]; P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    I=pd.read_csv(_idsu+'forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); Lg=pd.read_csv(_idsu+'languages.csv',dtype=str).set_index('ID').Name; Pi=pd.read_csv(_idsu+'parameters.csv',dtype=str).set_index('ID'); I['l']=I.Language_ID.map(Lg); I['con']=I.Parameter_ID.map(Pi.Concepticon_ID); I=I.dropna(subset=['con'])
    def known(name):
        x=I[I.l==name]; o=collections.defaultdict(list); cs=[]
        for c,f in zip(x.con,x.Form):
            k=cd(re.sub(r'\(.*?\)','',str(f).lower()).split(',')[0].split(';')[0].split('/')[0].strip())[:16]
            if okc(k): o[c].append(len(cs)); cs.append(k)
        A=np.zeros((len(cs),16),np.int64); la=np.array([len(k) for k in cs])
        for n,k in enumerate(cs): A[n,:len(k)]=k
        return A,la,o
    selfs=lambda X,lx: np.array([S2.score(X[n,:lx[n]],X[n,:lx[n]],P_,g_,.6) for n in range(len(lx))]); out=[]
    def zmat(RA,rl,A,la): return S2.simmat(RA,rl,A,la,P_,g_,.6).astype(float)/np.maximum(np.minimum(selfs(RA,rl)[:,None],selfs(A,la)[None,:]),1e-6)
    for rec,wit,target,ks in RUNS:
        Wd,RA,rl=H.words(rec,P,Wall,Ball); Wp,A,la=H.words(wit,P,Wall,Ball); t=Wd.label.str.contains(target).values; lab=Wd.label.values; pk=np.ones(len(rl))
        for k in ks:
            KA,kl,ko=known(k); assert len(kl)>300,k; Z=zmat(RA,rl,KA,kl)
            for n,c in enumerate(Wd.con.values):
                js=ko.get(c)
                if js: obs=Z[n,js].max(); rest=np.ones(Z.shape[1],bool); rest[js]=False; q=((Z[n,rest]>=obs).sum()+1)/(rest.sum()+1); pk[n]=min(pk[n],1-(1-q)**len(js))
        expl=pk<=.05/len(ks); o=collections.defaultdict(list)
        for n,c in enumerate(Wp.con.values): o[c].append(n)
        p,_=AD.chance(zmat(RA,rl,A,la),Wd.con.values,o); L0,_=AD.bh(p); p2=p.copy(); p2[expl]=np.nan; L,m=AD.bh(p2); k_=len(L); s=float(t[L].mean()) if k_ else 0.; L1=k_>=10; L2=s>=.8
        print(f'{rec} against {wit}, {target} withheld, known {"+".join(ks)}: words {len(rl)}, set aside {int(expl.sum())} (of them {target}-labelled {int((expl&t).sum())}) | list {k_}, from the withheld donor {int(t[L].sum())} ({s:.2f}), other loan label {int(((~t[L])&(lab[L]!="")).sum())} | L1 {"yes" if L1 else "no"} L2 {"yes" if L2 else "no"} | without the set-aside step (not counted): list {len(L0)}, {t[L0].mean() if len(L0) else 0:.2f}'); print('   not from the withheld donor:','; '.join(f'{Wd.Form[i]} [{lab[i] or "-"}]' for i in L[~t[L]][:10]),flush=True)
        out.append(dict(recipient=rec,witness=wit,withheld=target,known='+'.join(ks),words=len(rl),set_aside=int(expl.sum()),target_set_aside=int((expl&t).sum()),listed=k_,listed_target=int(t[L].sum()),share=round(s,3),plain_listed=len(L0),plain_share=round(float(t[L0].mean()) if len(L0) else 0.,3),L1=L1,L2=L2))
    n=sum(r['L1'] and r['L2'] for r in out); print(f'RUNS: {n} of 10 meet both checks; goal (at least 7) {"MET" if n>=7 else "NOT met"}'); pd.DataFrame(out).to_csv(_ou+'_unknown.csv',index=False)
