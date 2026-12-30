"""Two repairs to the lost-donor search of section 59, FROZEN and committed before running.
REPAIR 1, a finer chance value. Before, the chance value of a word was its rank among the partner's words of other meanings, so it could not go below
  about one in a thousand. Now: if the word's best same-meaning score lies above the 90th percentile u of its scores against other meanings, the chance
  value is .1 * exp(-(score - u) / mean excess over u) (an exponential tail fitted to the top tenth); otherwise the rank value as before. The allowance
  for several same-meaning partner words is unchanged.
REPAIR 2, a third witness. A word is judged against TWO other borrowers and must fit both: combined chance value = (the larger of the two) squared, which
  is the chance that two independent values are both that small. Words whose meaning is missing in either witness are not ranked. This is meant to drop
  words shared with only one neighbour (the Georgian and Avar words of section 59).
LIST = words passing the Benjamini-Hochberg rule at 10 percent on the combined value. CHECKS per run: L1 at least 10 words; L2 at least 80 percent of
  them carry the withheld donor's label; C (calibration) the same search with the witnesses' meanings shuffled (seed 0) lists at most 5 words.
RUNS. The languages are those of section 59 (no unused borrowers of one donor are left), but every pairing below is new: none of these pairs was scored.
  Spanish withheld: Yaqui against Wichi+Qeqchi; Otomi against Mapudungun+ImbaburaQuechua; Wichi against Otomi+ZinacantanTzotzil; Mapudungun against
  Yaqui+Qeqchi; ImbaburaQuechua against ZinacantanTzotzil+Wichi; Qeqchi against Mapudungun+Yaqui; ZinacantanTzotzil against Otomi+ImbaburaQuechua
  Russian withheld: Sakha against KildinSaami+Bezhta; Ket against KildinSaami+Bezhta; KildinSaami against Sakha+Ket; Bezhta against Sakha+Ket
GOAL: at least 9 of the 11 runs meet L1, L2 and C.
HARDER SET, apart and not counted (Arabic withheld; English is a second shared source): Swahili against Kanuri+TarifiytBerber; TarifiytBerber against
  Swahili+Hausa.
Also printed, not counted: the list from each single witness with the new chance value.
python run_withheld3.py <ids cldf folder> <out prefix> x x"""
import sys; _o3=sys.argv[2]
import run_withheld as H
from run_withheld import *
RUNS=[('Yaqui','Wichi','Qeqchi','Spanish'),('Otomi','Mapudungun','ImbaburaQuechua','Spanish'),('Wichi','Otomi','ZinacantanTzotzil','Spanish'),('Mapudungun','Yaqui','Qeqchi','Spanish'),('ImbaburaQuechua','ZinacantanTzotzil','Wichi','Spanish'),('Qeqchi','Mapudungun','Yaqui','Spanish'),('ZinacantanTzotzil','Otomi','ImbaburaQuechua','Spanish'),
      ('Sakha','KildinSaami','Bezhta','Russian'),('Ket','KildinSaami','Bezhta','Russian'),('KildinSaami','Sakha','Ket','Russian'),('Bezhta','Sakha','Ket','Russian')]
HARD=[('Swahili','Kanuri','TarifiytBerber','Arabic'),('TarifiytBerber','Swahili','Hausa','Arabic')]
def pv(Wd,RA,rl,partner,P_,g_,P,Wall,Ball,shuffle):
    Wp,A,la=H.words(partner,P,Wall,Ball); con=Wp.con.values.copy()
    if shuffle: con=np.random.default_rng(0).permutation(con)
    o=collections.defaultdict(list)
    for n,c in enumerate(con): o[c].append(n)
    selfs=lambda X,lx: np.array([S2.score(X[n,:lx[n]],X[n,:lx[n]],P_,g_,.6) for n in range(len(lx))]); Z=S2.simmat(RA,rl,A,la,P_,g_,.6).astype(float)/np.maximum(np.minimum(selfs(RA,rl)[:,None],selfs(A,la)[None,:]),1e-6); p=np.full(len(rl),np.nan)
    for n,c in enumerate(Wd.con):
        js=o.get(c)
        if not js: continue
        obs=Z[n,js].max(); rest=np.ones(Z.shape[1],bool); rest[js]=False; z=Z[n,rest]; u=np.quantile(z,.9); ex=z[z>u]-u
        q=.1*np.exp(-(obs-u)/max(ex.mean(),1e-9)) if (obs>u and len(ex)>=20) else ((z>=obs).sum()+1)/(len(z)+1); p[n]=1-(1-min(q,1.))**len(js)
    return p
def bh(p):
    idx=np.nonzero(~np.isnan(p))[0]; o=idx[np.argsort(p[idx],kind='stable')]; m=len(o); ok=np.nonzero(p[o]<=.10*np.arange(1,m+1)/m)[0]; return o[:ok.max()+1] if len(ok) else o[:0], m
def one(rec,b,c,target,P_,g_,P,Wall,Ball,hard):
    Wd,RA,rl=H.words(rec,P,Wall,Ball); t=Wd.label.str.contains(target).values; res={}
    for sh in (False,True):
        pb=pv(Wd,RA,rl,b,P_,g_,P,Wall,Ball,sh); pc=pv(Wd,RA,rl,c,P_,g_,P,Wall,Ball,sh); res[sh]=(pb,pc,np.maximum(pb,pc)**2)
    pb,pc,pk=res[False]; L,m=bh(pk); Ls,_=bh(res[True][2]); k=len(L); share=float(t[L].mean()) if k else 0.; lab=Wd.label.values; oth=int(((~t[L])&(lab[L]!='')).sum()); L1=k>=10; L2=share>=.8; Cc=len(Ls)<=5
    sing=[]
    for nm,pp in ((b,pb),(c,pc)):
        l1,_=bh(pp); sing.append(f'{nm}: {len(l1)} words, {t[l1].mean() if len(l1) else 0:.2f}')
    print(f'{rec} against {b} + {c}, {target} withheld'+(' (HARDER SET)' if hard else '')+f': ranked {m}, {target}-labelled among them {int(t[~np.isnan(pk)].sum())} | list {k}, {int(t[L].sum())} from the donor ({share:.2f}), {oth} other loan label, {k-int(t[L].sum())-oth} no label | shuffled list {len(Ls)} | L1 {"yes" if L1 else "no"} L2 {"yes" if L2 else "no"} C {"yes" if Cc else "no"}'); print('   single witness, new chance value (not counted):',' | '.join(sing)); print('   not from the donor:','; '.join(f'{Wd.Form[i]} [{lab[i] or "-"}]' for i in L[~t[L]][:12]),flush=True)
    return dict(recipient=rec,witness1=b,witness2=c,withheld=target,harder_set=hard,ranked=m,listed=k,listed_target=int(t[L].sum()),share=round(share,3),listed_other_loan=oth,shuffled_list=len(Ls),L1=L1,L2=L2,C=Cc)
if __name__=='__main__':
    R2.TAB[M]=R2.train_table(T.MODEL[M]); P_,g_=R2.TAB[M][0],R2.TAB[M][1]; P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    out=[one(*r,P_,g_,P,Wall,Ball,False) for r in RUNS]; n=sum(r['L1'] and r['L2'] and r['C'] for r in out); print(f'COUNTED RUNS: {n} of 11 meet all three checks; goal (at least 9) {"MET" if n>=9 else "NOT met"}',flush=True)
    out+=[one(*r,P_,g_,P,Wall,Ball,True) for r in HARD]; pd.DataFrame(out).to_csv(_o3+'_triples.csv',index=False)
