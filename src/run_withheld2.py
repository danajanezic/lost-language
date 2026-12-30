"""Follow-up to run_withheld.py: how reliable is the LIST the search would hand over? FROZEN and committed before running.
run_withheld.py missed its goal (1 of 6 runs) on the area-under-the-curve check, while the top 20 were almost all from the withheld donor in every run.
The area check asks whether ALL the donor's words rank high, which they cannot when the partner happened to borrow different words. What a user of the
method needs is a list that can be trusted. That is tested here on languages not used before, with the list rule fixed now:
  LIST = the words whose chance value passes the Benjamini-Hochberg step-up rule at 10 percent over all ranked words of the recipient.
CHECKS for each run: L1 the list holds at least 10 words; L2 at least 80 percent of the listed words carry the withheld donor's label.
FRESH RUNS (donor and its relatives withheld; nothing given but the two vocabularies):
  Russian withheld: Sakha against Ket, Ket against Sakha, Kildin Saami against Bezhta, Bezhta against Kildin Saami
  Spanish withheld: Zinacantan Tzotzil against Kalina (Kalina's Spanish layer is thin, 44 words; kept as the weak-witness case)
GOAL: at least 4 of the 5 runs meet both checks.
SECOND LOOK, reported apart and not counted: the same list rule on the ten runs of run_withheld.py.
python run_withheld2.py <ids cldf folder> <out prefix> x x"""
import sys; _o2=sys.argv[2]
import run_withheld as H
from run_withheld import *
FRESH=[('Sakha','Ket','Russian'),('Ket','Sakha','Russian'),('KildinSaami','Bezhta','Russian'),('Bezhta','KildinSaami','Russian'),('ZinacantanTzotzil','Kalina','Spanish')]
def lst(rec,partner,target,P_,g_,P,Wall,Ball,second):
    Wd,RA,rl=H.words(rec,P,Wall,Ball); Wp,A,la=H.words(partner,P,Wall,Ball); o=collections.defaultdict(list)
    for n,c in enumerate(Wp.con): o[c].append(n)
    selfs=lambda X,lx: np.array([S2.score(X[n,:lx[n]],X[n,:lx[n]],P_,g_,.6) for n in range(len(lx))]); Z=S2.simmat(RA,rl,A,la,P_,g_,.6).astype(float)/np.maximum(np.minimum(selfs(RA,rl)[:,None],selfs(A,la)[None,:]),1e-6); p=np.full(len(rl),np.nan)
    for n,c in enumerate(Wd.con):
        js=o.get(c)
        if js: obs=Z[n,js].max(); rest=np.ones(Z.shape[1],bool); rest[js]=False; q=((Z[n,rest]>=obs).sum()+1)/(rest.sum()+1); p[n]=1-(1-q)**len(js)
    Wd['p']=p; R=Wd[Wd.p.notna()].sort_values('p',kind='stable').reset_index(drop=True); m=len(R); ok=np.nonzero(R.p.values<=.10*np.arange(1,m+1)/m)[0]; k=int(ok.max()+1) if len(ok) else 0; L=R.head(k); t=L.label.str.contains(target); other=L.label[(~t)&(L.label!='')]
    share=float(t.mean()) if k else 0.; allt=int(R.label.str.contains(target).sum())
    print(f'{rec} against {partner}, {target} withheld'+(' (SECOND LOOK)' if second else '')+f': ranked {m}, {target}-labelled among them {allt} | list {k} words, {int(t.sum())} {target}-labelled ({share:.2f}), {len(other)} with another loan label, {int((L.label=="").sum())} with no label | L1 {"yes" if k>=10 else "no"}, L2 {"yes" if share>=.8 else "no"}'); print('   not from the donor:','; '.join(f'{x.Form} [{x.label or "-"}]' for x in L[~t].head(12).itertuples()),flush=True)
    return dict(recipient=rec,partner=partner,withheld=target,second_look=second,ranked=m,target_ranked=allt,listed=k,listed_target=int(t.sum()),share=round(share,3),listed_other_loan=len(other),listed_no_label=int((L.label=='').sum()),L1=k>=10,L2=share>=.8)
if __name__=='__main__':
    R2.TAB[M]=R2.train_table(T.MODEL[M]); P_,g_=R2.TAB[M][0],R2.TAB[M][1]; P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    out=[lst(*c,P_,g_,P,Wall,Ball,False) for c in FRESH]; n=sum(r['L1'] and r['L2'] for r in out); print(f'FRESH RUNS: {n} of 5 meet both checks; goal (at least 4) {"MET" if n>=4 else "NOT met"}',flush=True)
    out+=[lst(*c,P_,g_,P,Wall,Ball,True) for c in H.MAIN+H.HARD]; pd.DataFrame(out).to_csv(_o2+'_lists.csv',index=False)
