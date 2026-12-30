"""Controls for chains of borrowing (issue #36). FROZEN and committed before running.
The rival to "these three languages share a source" is a chain: A and B share words from one donor, B and C share words from another, and nothing is
common to all three. Built from the labelled loans of the World Loanword Database:
  A keeps its native words and its loans from donor X;  B keeps native words and its loans from X and from Y;  C keeps native words and loans from Y
  each language has at least 15 loans from the donor(s) it keeps; A, B, C are from three families; X and Y are from unrelated groups, and pairs of
  donors known to share vocabulary are left out (all Indo-European donors count as one group; Arabic is not paired with Persian, Swahili or Malay)
Up to 60 chains are drawn at random (seed 7). Each is scored exactly like a set of three in run_confirm4.py: model 'free', 60 shuffles.
  rule "found"            pooled evidence above 8.1
  rule "all three"        pooled evidence above 8.1 and every language's own evidence above 14.7  (this is the rule the README's claims rest on)
  the pair A-C alone      evidence above 8.1 (A and C share no donor here)
GOALS 1 "all three" calls a chain a shared source in 10 percent of chains or fewer   2 the pair A-C passes in 10 percent or fewer
REPORTED, not a goal: how often "found" fires on a chain (expected often: two of the three pairs do share words), and the same three figures for 24
true sets where all three languages borrowed from one donor (8 each for Arabic, Spanish, Russian).
Known limit: English and French are among the donors here and the sound table was learned from English, French and Chinese loans.
python run_chain.py <ids cldf folder> <out prefix>"""
import sys,itertools,collections; _o=sys.argv[2]
import run_confirm4 as Q
from run_confirm4 import R2,SU,TAB,NP,L3,LS
import numpy as np,pandas as pd,multiprocessing as mp
R1=R2.R1 if hasattr(R2,'R1') else __import__('run_shared')
IE={'Spanish','French','Latin','Portuguese','English','German','Dutch','Russian','Slavic','Persian','Greek','Sranan'}; GROUP=lambda d:'IE' if d in IE else d; BAD={frozenset(x) for x in (('Arabic','Persian'),('Arabic','Swahili'),('Arabic','Malay'),('Persian','Malay'),('Swahili','Malay'))}
EXTRA=dict(Dutch='Indo-European',English='Indo-European',Romanian='Indo-European',OldHighGerman='Indo-European',LowerSorbian='Indo-European',SeliceRomani='Indo-European',SeychellesCreole='Creole (French)',Saramaccan='Creole (English)',Hawaiian='Austronesian',Indonesian='Austronesian',Malagasy='Austronesian',Takia='Austronesian',Gurindji='Pama-Nyungan',Thai='Tai-Kadai',WhiteHmong='Hmong-Mien',Kalina='Cariban',Hup='Nadahup',Iraqw='Afroasiatic',CeqWong='Austroasiatic',Gawwada='Afroasiatic')
fam=lambda l: R2.FAM.get(l) or EXTRA.get(l) or l
def run(a):
    name,ls,keeps,sd=a; R2.LEAVE=list(ls); ms=[np.isin(R2.lang(l)['kind'],k) for l,k in zip(ls,keeps)]; pr=[R2.Pair(TAB,x,y,mx,my,sd,NP) for (x,mx),(y,my) in itertools.combinations(list(zip(ls,ms)),2)]; z,zp,zl=SU.evidence(TAB,pr,NP); R2.RAW.clear()
    return dict(kind=name,langs='+'.join(ls),donors='+'.join(sorted({d for k in keeps for d in k if d!='native'})),pooled=round(float(z),2),weakest_language=round(float(min(zl.values())),2),ends=round(float(zp[f'{pr[0].a}~{pr[0].b}']),2),pairs=' '.join(f'{v:.1f}' for v in zp.values()))
if __name__=='__main__':
    R2.TAB[TAB]=R2.train_table(Q.TRAIN); R2.rates(); R2.LM[TAB]=R2.train_links(TAB,Q.TRAIN); R2.RAW.clear(); ls=sorted(set(R1.F.Language_ID)); big=collections.defaultdict(dict)
    for l in ls:
        for d,n in collections.Counter(R2.lang(l)['kind']).items():
            if d!='native' and n>=15: big[d][l]=n
    ch=[]
    for X,Y in itertools.permutations(sorted(big),2):
        if GROUP(X)==GROUP(Y) or frozenset((X,Y)) in BAD or X>Y: continue
        for B in sorted(set(big[X])&set(big[Y])):
            for A in sorted(big[X]):
                for C_ in sorted(big[Y]):
                    if len({fam(A),fam(B),fam(C_)})==3 and A not in big[Y] and C_ not in big[X]: ch.append(('chain',(A,C_,B),(['native',X],['native',Y],['native',X,Y])))
    r=np.random.default_rng(7); print('chains possible',len(ch),'| middle languages',sorted({c[1][2] for c in ch}),flush=True); ch=[ch[i] for i in r.permutation(len(ch))[:60]]
    J=[(n,l,k,i) for i,(n,l,k) in enumerate(ch)]
    for d in ('Arabic','Spanish','Russian'): J+=[('shared',tuple(c),(['native',d],)*3,100+i) for i,c in enumerate(R2.sets_of(d,8)[0])]
    with mp.get_context('fork').Pool(2) as q: R=pd.DataFrame(q.map(run,J,chunksize=2))
    R['found']=R.pooled>L3; R['all_three']=R.found&(R.weakest_language>LS); R['ends_pass']=R.ends>L3; R.to_csv(_o+'_sets.csv',index=False)
    print(R.groupby('kind').agg(sets=('found','size'),found=('found','sum'),all_three=('all_three','sum'),ends_pass=('ends_pass','sum'),pooled_median=('pooled','median'),weakest_median=('weakest_language','median'),ends_median=('ends','median')).to_string()); print(R.to_string())
