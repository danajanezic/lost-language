"""Old layers: candidate lists at stated odds instead of near-certain lists. FROZEN and committed before running.
A look at three failed runs (development, printed in section 63) showed why old layers give empty lists: true pairs such as Ket mora ~ Sakha muora get
chance values near .005, far better than chance in bulk (a third of true pairs under .01, against 1 in 100 by chance) but never the 1 in 10,000 that a
nine-in-ten-right list of single words needs. Short words cannot do better. So for old layers the honest product is a longer list at lower, stated odds.
LIST, fixed now: the Benjamini-Hochberg rule at 50 percent (the list is claimed to be at least half right), general table, one witness, chance value of
  run_withheld3.py. Nothing is fitted.
CHECKS per run: U (useful) at least 20 words; K (the claim holds, with 10 points of slack) at least 40 percent of the listed words carry the withheld
  donor's label; C with the witness's meanings shuffled (seed 0) fewer than 10 words are listed.
COUNTED RUNS: the old-layer and thin-witness runs that gave no usable list in sections 59 to 61, and one pairing not scored before, 13 in all:
  Ket-Sakha, Vietnamese-Japanese, Malagasy-CeqWong, Archi-Swahili, WhiteHmong-Vietnamese, Kanuri-TarifiytBerber (new), each in both directions;
  ZinacantanTzotzil against Kalina.
  Their lists at this level have not been looked at. For three of them (Ket against Sakha, Vietnamese against Japanese, Malagasy against CeqWong) the
  chance values of the true pairs were seen in the development look; that is declared.
GOAL: at least 9 of the 13 runs meet U, K and C.
python run_candidates.py <ids cldf folder> <out prefix> x x"""
import sys; _oc=sys.argv[2]
import run_withheld as H
from run_withheld import *
import adapt as AD
PAIRS=[('Ket','Sakha','Russian'),('Vietnamese','Japanese','Chinese'),('Malagasy','CeqWong','Malay'),('Archi','Swahili','Arabic'),('WhiteHmong','Vietnamese','Chinese'),('Kanuri','TarifiytBerber','Arabic')]
RUNS=[(x,y,d) for a,b,d in PAIRS for x,y in ((a,b),(b,a))]+[('ZinacantanTzotzil','Kalina','Spanish')]
if __name__=='__main__':
    R2.TAB[M]=R2.train_table(T.MODEL[M]); P_,g_=R2.TAB[M][0],R2.TAB[M][1]; P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str); out=[]
    for rec,wit,target in RUNS:
        Wd,RA,rl=H.words(rec,P,Wall,Ball); Wp,A,la=H.words(wit,P,Wall,Ball); t=Wd.label.str.contains(target).values; lab=Wd.label.values; ac=Wp.con.values
        p,_=AD.adapted(RA,rl,Wd.con.values,A,la,ac,P_,g_,adapt=False); L,m=AD.bh(p,.5); ps,_=AD.adapted(RA,rl,Wd.con.values,A,la,np.random.default_rng(0).permutation(ac),P_,g_,adapt=False); Ls,_=AD.bh(ps,.5)
        k=len(L); sh=float(t[L].mean()) if k else 0.; anyl=float((lab[L]!='').mean()) if k else 0.; U=k>=20; K=sh>=.4; Cc=len(Ls)<10
        print(f'{rec} against {wit}, {target} withheld: ranked {m}, {target}-labelled {int(t[~np.isnan(p)].sum())} | list {k}, from the donor {int(t[L].sum())} ({sh:.2f}), any loan label {anyl:.2f} | shuffled list {len(Ls)} | U {"yes" if U else "no"} K {"yes" if K else "no"} C {"yes" if Cc else "no"}'); print('   first of the list:','; '.join(f'{Wd.Form[i]} [{lab[i] or "-"}]' for i in L[:12]),flush=True)
        out.append(dict(recipient=rec,witness=wit,withheld=target,ranked=m,listed=k,listed_target=int(t[L].sum()),share=round(sh,3),share_any_loan=round(anyl,3),shuffled_list=len(Ls),U=U,K=K,C=Cc))
    n=sum(r['U'] and r['K'] and r['C'] for r in out); print(f'COUNTED RUNS: {n} of 13 meet all three checks; goal (at least 9) {"MET" if n>=9 else "NOT met"}'); pd.DataFrame(out).to_csv(_oc+'_candidates.csv',index=False)
