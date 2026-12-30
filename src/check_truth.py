"""Section 80's check, published as a script at a reviewer's request (issue #61). It was first run as a notebook cell; this is that code.
For the eight old-layer runs: of the pairs counted as "true" (same meaning, both labelled with the withheld donor), how many go back to the same
recorded source word, and how do those fare under the strict list (English removed)? Two source words count as the same if their spellings, stripped
of marks, reach difflib's ratio .75. All immediate source words of a form are pooled, whatever donor their row names (the reviewer's criticism;
run_seeds3.py keeps donor and source word together by row).
python check_truth.py <ids cldf folder> <out prefix> x x"""
import sys; _ot=sys.argv[2]
import run_withheld as H
from run_withheld import *
import adapt as AD, unicodedata as U, difflib
norm=lambda w: ''.join(c for c in U.normalize('NFD',str(w).lower()) if c.isalpha() and not U.combining(c))
def same(a,b):
    A_=[norm(x) for x in a.split(' | ') if norm(x)]; B_=[norm(x) for x in b.split(' | ') if norm(x)]
    return any(difflib.SequenceMatcher(None,x,y).ratio()>=.75 for x in A_ for y in B_)
if __name__=='__main__':
    R2.TAB[M]=R2.train_table(T.MODEL[M]); P0,g_=R2.TAB[M][0],R2.TAB[M][1]; P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    B=Ball[Ball.Source_relation=='immediate']; sw=B.groupby('Target_Form_ID').Source_word.apply(lambda x:' | '.join(sorted(set(str(v) for v in x if isinstance(v,str))))).to_dict()
    We,EA,el=H.words('English',P,Wall,Ball); eo=collections.defaultdict(list)
    for n,c in enumerate(We.con.values): eo[c].append(n)
    rows=[]
    for rec,wit,target in [('Swahili','Hausa','Arabic'),('Hausa','Swahili','Arabic'),('Kanuri','Swahili','Arabic'),('Swahili','Kanuri','Arabic'),('Vietnamese','Japanese','Chinese'),('Japanese','Vietnamese','Chinese'),('WhiteHmong','Vietnamese','Chinese'),('Vietnamese','WhiteHmong','Chinese')]:
        Wd,RA,rl=H.words(rec,P,Wall,Ball); Wp,A,la=H.words(wit,P,Wall,Ball); t=Wd.label.str.contains(target).values; tp=Wp.label.str.contains(target).values; con=Wd.con.values
        selfs=lambda X,lx: np.array([S2.score(X[n,:lx[n]],X[n,:lx[n]],P0,g_,.6) for n in range(len(lx))]); sr=selfs(RA,rl); Z=S2.simmat(RA,rl,A,la,P0,g_,.6).astype(float)/np.maximum(np.minimum(sr[:,None],selfs(A,la)[None,:]),1e-6)
        Ze=S2.simmat(RA,rl,EA,el,P0,g_,.6).astype(float)/np.maximum(np.minimum(sr[:,None],selfs(EA,el)[None,:]),1e-6); keep=np.zeros(len(rl),bool)
        for n,c in enumerate(con):
            js=eo.get(c)
            if js: obs=Ze[n,js].max(); rest=np.ones(Ze.shape[1],bool); rest[js]=False; q=((Ze[n,rest]>=obs).sum()+1)/(rest.sum()+1); keep[n]=(1-(1-q)**len(js))>.05
        o=collections.defaultdict(list)
        for n,c in enumerate(Wp.con.values): o[c].append(n)
        p,_=AD.chance(Z,con,o); p[~keep]=np.nan; L,_=AD.bh(p); Ls=set(L); S_=[];Dd=[];U_=[]
        for n in np.nonzero(keep&t)[0]:
            js=[j for j in o.get(con[n],()) if tp[j]]
            if not js: continue
            a=sw.get(Wd.ID[n],''); bs=[sw.get(Wp.ID[j],'') for j in js]
            if not a or not any(bs): U_.append(n)
            elif any(same(a,b) for b in bs if b): S_.append(n)
            else: Dd.append(n)
        f=lambda ix: f'{len(ix)} pairs, listed {len(set(ix)&Ls)}, at .01 or less {int((p[ix]<=.01).sum()) if ix else 0}, median chance value {np.nanmedian(p[ix]) if ix else float("nan"):.3f}'
        print(f'{rec} against {wit}: list {len(L)} | SAME source word: {f(S_)} | DIFFERENT source word: {f(Dd)} | source word not given: {f(U_)}',flush=True)
        rows.append(dict(recipient=rec,witness=wit,listed=len(L),same=len(S_),same_listed=len(set(S_)&Ls),same_at_01=int((p[S_]<=.01).sum()) if S_ else 0,different=len(Dd),different_listed=len(set(Dd)&Ls),unknown=len(U_),unknown_listed=len(set(U_)&Ls)))
    pd.DataFrame(rows).to_csv(_ot+'.csv',index=False)
