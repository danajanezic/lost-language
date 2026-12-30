"""Does a known source that itself borrowed from the unknown one hide it? Review issue #52's hypothesis, tested. FROZEN, committed before running.
In section 67 Kanuri gave no list once Hausa was a known source, and 82 of its Arabic words were set aside. The reviewer asks for the comparison with
coverage held fixed and only the exclusion step varied. Done here for Kanuri (known sources English, then English plus Hausa) with Swahili as witness,
Arabic withheld. Only words whose meaning BOTH English and Hausa cover are used in both arms, so the two arms differ in the exclusion step alone.
  ARM 1 exclude what English explains.          ARM 2 exclude what English or Hausa explains (cut .05 divided by the number of lists, as before).
MEASURES, fixed now:
  rate_arabic  share of Kanuri's Arabic-labelled words (kept in arm 1) that arm 2 sets aside
  rate_plain   the same share for words with no loan label at all (kept in arm 1)
  rate_hausa   the same share for words labelled as loans from Hausa (these SHOULD be set aside)
CHECKS: K1 rate_arabic is at least 3 times rate_plain (Hausa removes Arabic material far beyond what it removes by chance);
        K2 the list against Swahili (Benjamini-Hochberg 10 percent) holds fewer Arabic-labelled words in arm 2 than in arm 1.
GOAL: both. Reported: the lists of both arms, and how many of the Arabic words that Hausa removes Hausa itself has as Arabic loans for that meaning.
python run_hides.py <ids cldf folder> <out prefix> x x"""
import sys; _oh=sys.argv[2]
import run_withheld as H
from run_withheld import *
import adapt as AD
if __name__=='__main__':
    R2.TAB[M]=R2.train_table(T.MODEL[M]); P_,g_=R2.TAB[M][0],R2.TAB[M][1]; P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    selfs=lambda X,lx: np.array([S2.score(X[n,:lx[n]],X[n,:lx[n]],P_,g_,.6) for n in range(len(lx))]); zmat=lambda RA,rl,A,la: S2.simmat(RA,rl,A,la,P_,g_,.6).astype(float)/np.maximum(np.minimum(selfs(RA,rl)[:,None],selfs(A,la)[None,:]),1e-6)
    Wd,RA,rl=H.words('Kanuri',P,Wall,Ball); lab=Wd.label.values; ar=Wd.label.str.contains('Arabic').values; ha=Wd.label.str.contains('Hausa').values&~ar; plain=(lab==''); con=Wd.con.values; pk={}; omaps={}
    for k in ('English','Hausa'):
        Wk,KA,kl=H.words(k,P,Wall,Ball); o=collections.defaultdict(list)
        for n,c in enumerate(Wk.con.values): o[c].append(n)
        Z=zmat(RA,rl,KA,kl); p=np.full(len(rl),np.nan)
        for n,c in enumerate(con):
            js=o.get(c)
            if js: obs=Z[n,js].max(); rest=np.ones(Z.shape[1],bool); rest[js]=False; q=((Z[n,rest]>=obs).sum()+1)/(rest.sum()+1); p[n]=1-(1-q)**len(js)
        pk[k]=p; omaps[k]=(Wk,o)
    cov=~np.isnan(pk['English'])&~np.isnan(pk['Hausa']); e1=cov&(pk['English']<=.05); keep1=cov&~e1; e2=cov&((pk['English']<=.025)|(pk['Hausa']<=.025)); keep2=cov&~e2; gone=keep1&~keep2
    rate=lambda m: gone[m&keep1].sum()/max((m&keep1).sum(),1); ra,rp,rh=rate(ar),rate(plain),rate(ha)
    Wh,oh=omaps['Hausa']; har=Wh.label.str.contains('Arabic').values; same=sum(1 for n in np.nonzero(gone&ar)[0] if any(har[j] for j in oh.get(con[n],())))
    Ws,A,la=H.words('Swahili',P,Wall,Ball); o=collections.defaultdict(list)
    for n,c in enumerate(Ws.con.values): o[c].append(n)
    p,_=AD.chance(zmat(RA,rl,A,la),con,o); res={}
    for name,keep in (('arm 1 (English)',keep1),('arm 2 (English + Hausa)',keep2)):
        p2=p.copy(); p2[~keep]=np.nan; L,m=AD.bh(p2); res[name]=(len(L),int(ar[L].sum())); print(f'{name}: kept {int(keep.sum())} of {int(cov.sum())} covered words (Arabic-labelled kept {int((keep&ar).sum())}) | list against Swahili {len(L)}, Arabic-labelled {int(ar[L].sum())}')
    print(f'set aside by adding Hausa: Arabic-labelled {int((gone&ar).sum())} of {int((ar&keep1).sum())} ({ra:.3f}) | no label {int((gone&plain).sum())} of {int((plain&keep1).sum())} ({rp:.3f}) | Hausa-labelled {int((gone&ha).sum())} of {int((ha&keep1).sum())} ({rh:.3f})'); print(f'of the {int((gone&ar).sum())} Arabic words that Hausa removes, Hausa has an Arabic-labelled word for the same meaning in {same}')
    k1=ra>=3*rp; k2=res['arm 2 (English + Hausa)'][1]<res['arm 1 (English)'][1]; print(f'K1 {"yes" if k1 else "no"} (ratio {ra/max(rp,1e-9):.1f}) | K2 {"yes" if k2 else "no"} | GOAL {"MET" if (k1 and k2) else "NOT met"}')
    pd.DataFrame([dict(rate_arabic=ra,rate_plain=rp,rate_hausa=rh,arabic_removed=int((gone&ar).sum()),same_meaning_arabic_in_hausa=same,arm1_list=res['arm 1 (English)'][0],arm1_arabic=res['arm 1 (English)'][1],arm2_list=res['arm 2 (English + Hausa)'][0],arm2_arabic=res['arm 2 (English + Hausa)'][1],K1=k1,K2=k2)]).to_csv(_oh+'_hides.csv',index=False)
