"""The single-witness lost-donor search as its own frozen rule, on pairings never scored. FROZEN and committed before running.
Section 60 showed, beside its counted check, that ONE other borrower with the finer chance value gave lists that were mostly right. That was an
observation. Here it is the counted check, with nothing changed: chance value of run_withheld3.py (repair 1), one witness, list = words passing the
Benjamini-Hochberg rule at 10 percent.
CHECKS per run: L1 list of at least 10 words; L2 at least 80 percent carry the withheld donor's label; C with the witness's meanings shuffled (seed 0)
  the list holds at most 5 words.
COUNTED RUNS, all pairings of unrelated borrowers that no earlier section scored, each in both directions (14 runs):
  Spanish withheld: Yaqui-ImbaburaQuechua, Yaqui-ZinacantanTzotzil, Otomi-Qeqchi, Wichi-Qeqchi, Mapudungun-ImbaburaQuechua, Mapudungun-ZinacantanTzotzil
  Malay withheld (two languages new to these tests): CeqWong-Malagasy
GOAL: at least 11 of the 14 runs meet all three checks.
HARDER SET, apart and not counted: Archi-Swahili (Arabic withheld), WhiteHmong-Vietnamese (Chinese withheld; old layers, and Chinese loans were in
  the model's training material), each in both directions.
python run_withheld4.py <ids cldf folder> <out prefix> x x"""
import sys; _o4=sys.argv[2]
import run_withheld3 as W3
from run_withheld3 import *
PAIRS=[('Yaqui','ImbaburaQuechua','Spanish'),('Yaqui','ZinacantanTzotzil','Spanish'),('Otomi','Qeqchi','Spanish'),('Wichi','Qeqchi','Spanish'),('Mapudungun','ImbaburaQuechua','Spanish'),('Mapudungun','ZinacantanTzotzil','Spanish'),('CeqWong','Malagasy','Malay')]
HARDP=[('Archi','Swahili','Arabic'),('WhiteHmong','Vietnamese','Chinese')]
def one(rec,b,target,P_,g_,P,Wall,Ball,hard):
    Wd,RA,rl=H.words(rec,P,Wall,Ball); t=Wd.label.str.contains(target).values; lab=Wd.label.values
    p=W3.pv(Wd,RA,rl,b,P_,g_,P,Wall,Ball,False); L,m=W3.bh(p); Ls,_=W3.bh(W3.pv(Wd,RA,rl,b,P_,g_,P,Wall,Ball,True)); k=len(L); share=float(t[L].mean()) if k else 0.; oth=int(((~t[L])&(lab[L]!='')).sum()); L1=k>=10; L2=share>=.8; Cc=len(Ls)<=5
    print(f'{rec} against {b}, {target} withheld'+(' (HARDER SET)' if hard else '')+f': ranked {m}, {target}-labelled among them {int(t[~np.isnan(p)].sum())} | list {k}, {int(t[L].sum())} from the donor ({share:.2f}), {oth} other loan label, {k-int(t[L].sum())-oth} no label | shuffled list {len(Ls)} | L1 {"yes" if L1 else "no"} L2 {"yes" if L2 else "no"} C {"yes" if Cc else "no"}'); print('   not from the donor:','; '.join(f'{Wd.Form[i]} [{lab[i] or "-"}]' for i in L[~t[L]][:10]),flush=True)
    return dict(recipient=rec,witness=b,withheld=target,harder_set=hard,ranked=m,target_ranked=int(t[~np.isnan(p)].sum()),listed=k,listed_target=int(t[L].sum()),share=round(share,3),listed_other_loan=oth,shuffled_list=len(Ls),L1=L1,L2=L2,C=Cc)
if __name__=='__main__':
    R2.TAB[M]=R2.train_table(T.MODEL[M]); P_,g_=R2.TAB[M][0],R2.TAB[M][1]; P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    out=[one(x,y,d,P_,g_,P,Wall,Ball,False) for a,b,d in PAIRS for x,y in ((a,b),(b,a))]; n=sum(r['L1'] and r['L2'] and r['C'] for r in out); print(f'COUNTED RUNS: {n} of 14 meet all three checks; goal (at least 11) {"MET" if n>=11 else "NOT met"}',flush=True)
    out+=[one(x,y,d,P_,g_,P,Wall,Ball,True) for a,b,d in HARDP for x,y in ((a,b),(b,a))]; pd.DataFrame(out).to_csv(_o4+'_single.csv',index=False)
