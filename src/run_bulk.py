"""Old layers in bulk: can the search tell THAT an unexplained shared layer is there, even where it cannot name the words? FROZEN, committed before running.
Sections 61 to 67: for old layers single words are never certain, but the layer shows in bulk (a third of Ket's true pairs under .01 against 1 in 100 by
chance). Detecting that a layer from an unknown source exists is itself the first question about a lost language. Tested here with known answers.
PROCEDURE: the ranked language, one witness, English given as the known source for every run (full vocabulary from the loanword database). Words whose
meaning English covers and which English does not explain (section 58's cut, .05) are kept. STATISTIC: the number of kept words whose chance value
against the witness is at most .01. NULL: the same count with the witness's meanings shuffled, 20 times (seeds 0 to 19). A layer is DETECTED if the real
count exceeds all 20 shuffled counts and lies more than 4 of their standard deviations above their mean.
POSITIVES, an old shared layer from a withheld donor, where sections 61 to 67 got no usable list (ranked, witness | withheld):
  Swahili, Hausa | Arabic     Hausa, Swahili | Arabic     Kanuri, Swahili | Arabic     Swahili, Kanuri | Arabic     Archi, Swahili | Arabic
  Swahili, Archi | Arabic     Japanese, Vietnamese | Chinese     Vietnamese, Japanese | Chinese     WhiteHmong, Vietnamese | Chinese     Vietnamese, WhiteHmong | Chinese
NEGATIVES, unrelated pairs with no shared source other than English and its like (ranked, witness):
  Hawaiian, Hausa     Japanese, Swahili     Hawaiian, Swahili     Takia, Hausa     Gurindji, Swahili
  Ket, Hausa          Otomi, Ket            Wichi, Sakha          Mapudungun, Oroqen     Yaqui, Thai
CHECKS: D1 at least 8 of the 10 positives detected; D0 at most 1 of the 10 negatives detected. GOAL: both.
Reported, not counted: the excess (real count minus mean shuffled count) at .05 beside the number of kept words that truly have a withheld-donor
counterpart, as a first look at whether the size of the layer can be read off.
python run_bulk.py <ids cldf folder> <out prefix> x x"""
import sys; _ob=sys.argv[2]
import run_withheld as H
from run_withheld import *
import adapt as AD
POS=[('Swahili','Hausa','Arabic'),('Hausa','Swahili','Arabic'),('Kanuri','Swahili','Arabic'),('Swahili','Kanuri','Arabic'),('Archi','Swahili','Arabic'),('Swahili','Archi','Arabic'),('Japanese','Vietnamese','Chinese'),('Vietnamese','Japanese','Chinese'),('WhiteHmong','Vietnamese','Chinese'),('Vietnamese','WhiteHmong','Chinese')]
NEG=[('Hawaiian','Hausa',None),('Japanese','Swahili',None),('Hawaiian','Swahili',None),('Takia','Hausa',None),('Gurindji','Swahili',None),('Ket','Hausa',None),('Otomi','Ket',None),('Wichi','Sakha',None),('Mapudungun','Oroqen',None),('Yaqui','Thai',None)]
if __name__=='__main__':
    R2.TAB[M]=R2.train_table(T.MODEL[M]); P_,g_=R2.TAB[M][0],R2.TAB[M][1]; P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    selfs=lambda X,lx: np.array([S2.score(X[n,:lx[n]],X[n,:lx[n]],P_,g_,.6) for n in range(len(lx))]); zmat=lambda RA,rl,A,la: S2.simmat(RA,rl,A,la,P_,g_,.6).astype(float)/np.maximum(np.minimum(selfs(RA,rl)[:,None],selfs(A,la)[None,:]),1e-6)
    We,EA,el=H.words('English',P,Wall,Ball); eo=collections.defaultdict(list)
    for n,c in enumerate(We.con.values): eo[c].append(n)
    out=[]
    for kind,runs in (('positive',POS),('negative',NEG)):
        for rec,wit,target in runs:
            Wd,RA,rl=H.words(rec,P,Wall,Ball); Wp,A,la=H.words(wit,P,Wall,Ball); Ze=zmat(RA,rl,EA,el); keep=np.zeros(len(rl),bool)
            for n,c in enumerate(Wd.con.values):
                js=eo.get(c)
                if js: obs=Ze[n,js].max(); rest=np.ones(Ze.shape[1],bool); rest[js]=False; q=((Ze[n,rest]>=obs).sum()+1)/(rest.sum()+1); keep[n]=(1-(1-q)**len(js))>.05
            Z=zmat(RA,rl,A,la); ac=Wp.con.values
            def counts(con):
                o=collections.defaultdict(list)
                for n,c in enumerate(con): o[c].append(n)
                p,_=AD.chance(Z,Wd.con.values,o); p=p[keep]; return int((p<=.01).sum()),int((p<=.05).sum()),o
            r01,r05,o=counts(ac); sh=[counts(np.random.default_rng(s).permutation(ac))[:2] for s in range(20)]; s01=np.array([x[0] for x in sh]); s05=np.array([x[1] for x in sh]); z=(r01-s01.mean())/max(s01.std(ddof=1),1e-9); det=bool(r01>s01.max() and z>4)
            truth=None
            if target: tp=Wp.label.str.contains(target).values; t=Wd.label.str.contains(target).values; truth=int(sum(1 for n in np.nonzero(keep&t)[0] if any(tp[j] for j in o.get(Wd.con.values[n],()))))
            print(f'{kind}: {rec} against {wit}'+(f' ({target} withheld)' if target else '')+f': kept {int(keep.sum())} of {len(rl)} | at .01: real {r01}, shuffled mean {s01.mean():.1f} max {s01.max()}, z {z:.1f} -> {"DETECTED" if det else "not detected"} | excess at .05: {r05-s05.mean():.0f}'+(f' | kept words with a withheld-donor counterpart: {truth}' if target else ''),flush=True)
            out.append(dict(kind=kind,recipient=rec,witness=wit,withheld=target,kept=int(keep.sum()),real_01=r01,shuffled_mean_01=round(float(s01.mean()),2),shuffled_max_01=int(s01.max()),z=round(float(z),2),detected=det,excess_05=round(float(r05-s05.mean()),1),truth=truth))
    D_=pd.DataFrame(out); D_.to_csv(_ob+'_bulk.csv',index=False); d1=int(D_[D_.kind=='positive'].detected.sum()); d0=int(D_[D_.kind=='negative'].detected.sum())
    print(f'positives detected {d1} of 10 | negatives detected {d0} of 10 | D1 {"yes" if d1>=8 else "no"} D0 {"yes" if d0<=1 else "no"} | GOAL {"MET" if (d1>=8 and d0<=1) else "NOT met"}')
