"""DEVELOPMENT run, not a test: does adapting the table to the pair (adapt.py) lengthen the lists for old layers? Tried on pairs already looked at.
Settings tried here are free; whatever is chosen is then frozen and tested on other pairs in a separate script.
python run_adapt_dev.py <ids cldf folder> <out prefix> x x"""
import sys; _od=sys.argv[2]
import run_withheld as H
from run_withheld import *
import adapt as AD
DEV=[('Vietnamese','Japanese','Chinese'),('Japanese','Vietnamese','Chinese'),('Swahili','Hausa','Arabic'),('Hausa','Swahili','Arabic'),('Ket','Sakha','Russian'),('Yaqui','Otomi','Spanish')]
if __name__=='__main__':
    R2.TAB[M]=R2.train_table(T.MODEL[M]); P_,g_=R2.TAB[M][0],R2.TAB[M][1]; P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    for rec,wit,target in DEV:
        Wd,RA,rl=H.words(rec,P,Wall,Ball); Wp,A,la=H.words(wit,P,Wall,Ball); t=Wd.label.str.contains(target).values; rc=Wd.con.values; ac=Wp.con.values; sh=np.random.default_rng(0).permutation(ac)
        for name,kw in (('general table',dict(adapt=False)),('adapted w=150',dict(w=150.)),('adapted w=50',dict(w=50.)),('adapted w=400',dict(w=400.))):
            p,used=AD.adapted(RA,rl,rc,A,la,ac,P_,g_,**kw); L,m=AD.bh(p); ps,_=AD.adapted(RA,rl,rc,A,la,sh,P_,g_,**kw); Ls,_=AD.bh(ps)
            print(f'{rec} against {wit} ({target} withheld), {name}: list {len(L)}, from the donor {int(t[L].sum())} ({t[L].mean() if len(L) else 0:.2f}), any loan label {(Wd.label.values[L]!="").mean() if len(L) else 0:.2f} | shuffled list {len(Ls)} | training pairs {used}',flush=True)
