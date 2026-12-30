"""The layer detector with a stricter bar, on negative pairs not yet run. FROZEN and committed before running.
run_bulk2.py missed its false-alarm bar (14 of 200, 7 percent, at 4 standard deviations). A second look at its saved results showed that at 5 standard
deviations the alarms would have been 9 of 200 and the positives 68 of 76. That bar was chosen on those results, so it has to be tried on pairs they
did not include. Also fixed now, as run_loanfinder.py had it and run_bulk2.py lacked it: Mandarin and Indonesian are not used on either side (they are
the donors "Chinese" and "Malay"), and a pair is left out if either language is named in 5 or more of the other's labels.
RULE: detected if the real count exceeds all 20 shuffled counts and lies more than 5 standard deviations above their mean. Everything else as before.
PAIRS: negative pairs by the count of run_bulk2.py (true shared layer of 2 words or fewer), not among the 200 it drew, after the exclusions above;
  300 drawn at random (seed 70).
CHECK: at most 5 percent detected. Sensitivity cannot be tested afresh (all 76 positive pairs were used); the second-look figure, 68 of 76 at this
bar, is reported as such and does not count.
python run_bulk3.py <ids cldf folder> <out prefix> x x     (run where bulk2_bulk2.csv is)"""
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
    PR=pd.DataFrame(pairs,columns=['ranked','witness','true_layer']); old=pd.read_csv('bulk2_bulk2.csv'); used=set(zip(old.ranked,old.witness)); named=lambda a,b: cache[b][0].label.str.contains(a[:5]).sum()>=5
    ok=[(a not in ('MandarinChinese','Indonesian')) and (b not in ('MandarinChinese','Indonesian')) and not named(a,b) and not named(b,a) and (a,b) not in used for a,b in zip(PR.ranked,PR.witness)]
    N=PR[np.array(ok)&(PR.true_layer<=2)]; neg=N.sample(n=min(300,len(N)),random_state=70); print(f'negative pairs left after exclusions {len(N)}, drawn {len(neg)}',flush=True); out=[]
    for kind,S_ in (('negative',neg),):
        for a,b,t in S_.itertuples(index=False):
            Wd,RA,rl=cache[a]; Wp,A,la=cache[b]; keep=keepd[a]; Z=S2.simmat(RA,rl,A,la,P_,g_,.6).astype(float)/np.maximum(np.minimum(sf[a][:,None],sf[b][None,:]),1e-6); ac=Wp.con.values
            def count(con):
                o=collections.defaultdict(list)
                for n,c in enumerate(con): o[c].append(n)
                p,_=AD.chance(Z,Wd.con.values,o); return int((p[keep]<=.01).sum())
            r01=count(ac); s=np.array([count(np.random.default_rng(i).permutation(ac)) for i in range(20)]); z=(r01-s.mean())/max(s.std(ddof=1),1e-9); det=bool(r01>s.max() and z>5); out.append(dict(kind=kind,ranked=a,witness=b,true_layer=t,real_01=r01,shuffled_mean=round(float(s.mean()),2),z=round(float(z),2),detected=det))
        d=pd.DataFrame([o for o in out if o['kind']==kind]); print(f'{kind}: {int(d.detected.sum())} of {len(d)} detected ({d.detected.mean():.3f})',flush=True)
    D_=pd.DataFrame(out); D_.to_csv(_ob+'_bulk3.csv',index=False); b0=D_.detected.mean(); print('detected:',D_[D_.detected][['ranked','witness','true_layer','z']].to_string()); print(f'negatives detected {int(D_.detected.sum())} of {len(D_)} ({b0:.3f}; at most .05) | GOAL {"MET" if b0<=.05 else "NOT met"} | at the old bar of 4 the same pairs would give {int(((D_.z>4)&(D_.real_01>0)).sum())} or fewer')
