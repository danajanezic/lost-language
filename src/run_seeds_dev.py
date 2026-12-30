"""DEVELOPMENT, not a test: how much can a sound table that has seen the answers do, if it is fitted more freely? And does a table fitted on half
the true pairs find the other half? Follows run_seeds.py, whose upper bound was shrunk hard towards the general table (50 pseudo-counts, 3 rounds).
Prints, for the same eight runs: the in-sample list with 50, 5 and 1 pseudo-counts and 6 rounds; and, with 5 pseudo-counts, the list when the table is
fitted on a random half of the true pairs and those words are removed (so everything listed is new). No goal; nothing here counts.
python run_seeds_dev.py <ids cldf folder> <out prefix> x x"""
import sys; _os=sys.argv[2]
import run_withheld as H
from run_withheld import *
import adapt as AD
RUNS=[('Swahili','Hausa','Arabic'),('Hausa','Swahili','Arabic'),('Kanuri','Swahili','Arabic'),('Swahili','Kanuri','Arabic'),('Vietnamese','Japanese','Chinese'),('Japanese','Vietnamese','Chinese'),('WhiteHmong','Vietnamese','Chinese'),('Vietnamese','WhiteHmong','Chinese')]
if __name__=='__main__':
    R2.TAB[M]=R2.train_table(T.MODEL[M]); P0,g_=R2.TAB[M][0],R2.TAB[M][1]; P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    We,EA,el=H.words('English',P,Wall,Ball); eo=collections.defaultdict(list)
    for n,c in enumerate(We.con.values): eo[c].append(n)
    out=[]
    for rec,wit,target in RUNS:
        Wd,RA,rl=H.words(rec,P,Wall,Ball); Wp,A,la=H.words(wit,P,Wall,Ball); t=Wd.label.str.contains(target).values; tp=Wp.label.str.contains(target).values; con=Wd.con.values
        selfs=lambda X,lx: np.array([S2.score(X[n,:lx[n]],X[n,:lx[n]],P0,g_,.6) for n in range(len(lx))]); sr=selfs(RA,rl); den=np.maximum(np.minimum(sr[:,None],selfs(A,la)[None,:]),1e-6); zm=lambda Pm: S2.simmat(RA,rl,A,la,Pm,g_,.6).astype(float)/den
        Ze=S2.simmat(RA,rl,EA,el,P0,g_,.6).astype(float)/np.maximum(np.minimum(sr[:,None],selfs(EA,el)[None,:]),1e-6); keep=np.zeros(len(rl),bool)
        for n,c in enumerate(con):
            js=eo.get(c)
            if js: obs=Ze[n,js].max(); rest=np.ones(Ze.shape[1],bool); rest[js]=False; q=((Ze[n,rest]>=obs).sum()+1)/(rest.sum()+1); keep[n]=(1-(1-q)**len(js))>.05
        o=collections.defaultdict(list)
        for n,c in enumerate(Wp.con.values): o[c].append(n)
        Z0=zm(P0); true=[]
        for n in np.nonzero(keep&t)[0]:
            js=[j for j in o.get(con[n],()) if tp[j]]
            if js: true.append((n,js[int(np.argmax(Z0[n,js]))]))
        r=np.random.default_rng(0); seeds=[true[i] for i in r.permutation(len(true))[:40]]
        fa=np.bincount(np.concatenate([RA[n,:rl[n]] for n in range(len(rl))]),minlength=S2.K0)+1.; fb=np.bincount(np.concatenate([A[n,:la[n]] for n in range(len(la))]),minlength=S2.K0)+1.; E=np.outer(fa/fa.sum(),fb/fb.sum()); e0=E*np.exp(P0); e0/=e0.sum()
        def table(pairs,w=50.,rounds=3):
            Pm=P0.copy()
            for _ in range(rounds):
                C=np.zeros((S2.K0,S2.K0))
                for i,j in pairs:
                    for x,y in S2.align(RA[i,:rl[i]],A[j,:la[j]],Pm,g_):
                        if x>=0 and y>=0: C[x,y]+=1
                q=(C+w*e0)/(C.sum()+w); Pm=np.clip(P0+np.log(q/e0),-4,5)
            return Pm
        def lst(Pm,drop):
            p,_=AD.chance(zm(Pm),con,o); p[~keep]=np.nan; p[list(drop)]=np.nan; L,m=AD.bh(p); return L
        tw=set(i for i,_ in true); msg=[]
        for w in (50.,5.,1.):
            Lu=lst(table(true,w,6),[]); msg.append(f'in-sample w={w:g}: {len(Lu)} listed, {len(set(Lu)&tw)} true pairs of {len(true)}, {t[Lu].mean() if len(Lu) else 0:.2f} from donor')
        half=[true[i] for i in r.permutation(len(true))[:len(true)//2]]; hw=set(i for i,_ in half); Lh=lst(table(half,5.,6),list(hw)); msg.append(f'fitted on half (w=5), other half to find {len(tw-hw)}: {len(Lh)} listed, {len(set(Lh)&(tw-hw))} of them true pairs, {t[Lh].mean() if len(Lh) else 0:.2f} from donor')
        print(f'{rec} against {wit}: '+' | '.join(msg),flush=True)
