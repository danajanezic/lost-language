"""The layer detector of section 68 on pairs chosen by rule, not by hand. FROZEN and committed before running.
Section 68 passed on 10 positive pairs known from earlier sections to carry signal and 10 negative pairs picked by hand; that was named as its limit.
Here the detector is unchanged (English removed as the known source; count of remaining words at chance value .01 or less against 20 shuffles of the
witness's meanings, seeds 0 to 19; detected if above all 20 and more than 4 standard deviations over their mean) and the pairs come from a rule.
PAIRS: every ordered pair (ranked, witness) of the loanword database with neither language Indo-European or a creole and the two in different
  families (FAM of run_reliable.py). For each pair the TRUE SHARED LAYER is counted from the labels: ranked words that English does not explain, whose
  label names a donor D (the list DON of run_reliable.py without English) or the witness itself, and whose meaning has in the witness a word labelled
  with the same D (or, for the witness itself, any word).
  POSITIVE pairs: true shared layer of 30 words or more. All are run.
  NEGATIVE pairs: true shared layer of 2 words or fewer. 200 are drawn at random (seed 68) and run.
  Pairs between 3 and 29 are run only if among 100 drawn at random (seed 69), and reported by size without counting.
CHECKS: B1 at least 80 percent of the positive pairs are detected; B0 at most 5 percent of the negative pairs are detected. GOAL: both.
The 20 pairs of section 68 may be among these; that is declared. Labels are the database's and incomplete: a negative pair may share unlabelled loans.
python run_bulk2.py <ids cldf folder> <out prefix> x x"""
import sys; _ob=sys.argv[2]
import run_reliable as RR
from run_reliable import *
if __name__=='__main__':
    R2.TAB[M]=R2.train_table(T.MODEL[M]); P_,g_=R2.TAB[M][0],R2.TAB[M][1]; P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    langs=sorted(set(Wall.Language_ID)); cache={l:H.words(l,P,Wall,Ball) for l in langs if FAM.get(l) not in ('IE','creole')}; selfs=lambda X,lx: np.array([S2.score(X[n,:lx[n]],X[n,:lx[n]],P_,g_,.6) for n in range(len(lx))]); sf={l:selfs(cache[l][1],cache[l][2]) for l in cache}
    We,EA,el=H.words('English',P,Wall,Ball); se=selfs(EA,el); eo=collections.defaultdict(list)
    for n,c in enumerate(We.con.values): eo[c].append(n)
    keepd={}
    for l in cache:
        Wd,RA,rl=cache[l]; Ze=S2.simmat(RA,rl,EA,el,P_,g_,.6).astype(float)/np.maximum(np.minimum(sf[l][:,None],se[None,:]),1e-6); keep=np.zeros(len(rl),bool)
        for n,c in enumerate(Wd.con.values):
            js=eo.get(c)
            if js: obs=Ze[n,js].max(); rest=np.ones(Ze.shape[1],bool); rest[js]=False; q=((Ze[n,rest]>=obs).sum()+1)/(rest.sum()+1); keep[n]=(1-(1-q)**len(js))>.05
        keepd[l]=keep
    DD=[d for d in DON if d!='English']; pairs=[]
    for a,b in itertools.permutations(sorted(cache),2):
        if FAM.get(a,a)==FAM.get(b,b): continue
        Wa=cache[a][0]; Wb=cache[b][0]; la_=Wa.label.values; t=0; bycon={d:set(Wb.con[Wb.label.str.contains(d)]) for d in DD}; allb=set(Wb.con)
        for n in np.nonzero(keepd[a])[0]:
            x=la_[n]
            if not x: continue
            if (b[:5] in x and Wa.con.values[n] in allb) or any(d in x and Wa.con.values[n] in bycon[d] for d in DD): t+=1
        pairs.append((a,b,t))
    PR=pd.DataFrame(pairs,columns=['ranked','witness','true_layer']); pos=PR[PR.true_layer>=30]; neg=PR[PR.true_layer<=2].sample(n=min(200,int((PR.true_layer<=2).sum())),random_state=68); mid=PR[(PR.true_layer>2)&(PR.true_layer<30)]; mid=mid.sample(n=min(100,len(mid)),random_state=69)
    print(f'pairs {len(PR)} | positive {len(pos)} | negative available {int((PR.true_layer<=2).sum())}, drawn {len(neg)} | between, drawn {len(mid)}',flush=True); out=[]
    for kind,S_ in (('positive',pos),('negative',neg),('between',mid)):
        for a,b,t in S_.itertuples(index=False):
            Wd,RA,rl=cache[a]; Wp,A,la=cache[b]; keep=keepd[a]; Z=S2.simmat(RA,rl,A,la,P_,g_,.6).astype(float)/np.maximum(np.minimum(sf[a][:,None],sf[b][None,:]),1e-6); ac=Wp.con.values
            def count(con):
                o=collections.defaultdict(list)
                for n,c in enumerate(con): o[c].append(n)
                p,_=AD.chance(Z,Wd.con.values,o); return int((p[keep]<=.01).sum())
            r01=count(ac); s=np.array([count(np.random.default_rng(i).permutation(ac)) for i in range(20)]); z=(r01-s.mean())/max(s.std(ddof=1),1e-9); det=bool(r01>s.max() and z>4); out.append(dict(kind=kind,ranked=a,witness=b,true_layer=t,real_01=r01,shuffled_mean=round(float(s.mean()),2),z=round(float(z),2),detected=det))
        d=pd.DataFrame([o for o in out if o['kind']==kind]); print(f'{kind}: {int(d.detected.sum())} of {len(d)} detected ({d.detected.mean():.3f})',flush=True)
    D_=pd.DataFrame(out); D_.to_csv(_ob+'_bulk2.csv',index=False); b1=D_[D_.kind=='positive'].detected.mean(); b0=D_[D_.kind=='negative'].detected.mean()
    m=D_[D_.kind!='negative'].copy(); m['size']=pd.cut(m.true_layer,[2,5,10,20,29,50,100,10000],labels=['3-5','6-10','11-20','21-29','30-50','51-100','over 100']); print(m.groupby('size',observed=True).detected.agg(['size','sum','mean']).round(2).to_string())
    print('negatives detected:',D_[(D_.kind=='negative')&D_.detected][['ranked','witness','true_layer','z']].to_string()); print('positives missed:',D_[(D_.kind=='positive')&~D_.detected][['ranked','witness','true_layer','z']].to_string())
    print(f'B1 {b1:.3f} (needed .80) {"yes" if b1>=.8 else "no"} | B0 {b0:.3f} (at most .05) {"yes" if b0<=.05 else "no"} | GOAL {"MET" if (b1>=.8 and b0<=.05) else "NOT met"}')
