"""Second version of the shared-source test. For every hidden donor, everything learned (sound table, link model, decision level) comes from the OTHER donors.
python run_shared2.py <out prefix> [old]"""
import os,sys,itertools,collections; os.environ['OMP_NUM_THREADS']='1'
_old='old' in sys.argv; _out=sys.argv[1] if len(sys.argv)>1 else ''; sys.argv=['x']+(['old'] if _old else [])
import numpy as np,pandas as pd,multiprocessing as mp
import run_shared as R1, shared2 as S2, shared as S1
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score as AUC
FAM,DONORS=R1.FAM,R1.DONORS; ALLD=list(DONORS); LG={}
def lang(l):
    if l not in LG:
        x=R1.F[R1.F.Language_ID==l].reset_index(drop=True); c=[S2.code(s) for s in x.s]; ok=[i for i,q in enumerate(c) if len(q)>=2 and any(not S2.ISV[t] for t in q)]; Pm=np.zeros((len(ok),16),np.int64)
        for r,i in enumerate(ok): Pm[r,:len(c[i])]=c[i]
        LG[l]=dict(P=Pm,L=np.array([len(c[i]) for i in ok]),c=[c[i] for i in ok],con=x.con.values[ok],kind=x.kind.values[ok],Form=x.Form.values[ok],mean=x['mean'].values[ok],src=x.src.values[ok],s=[x.s[i] for i in ok])
    return LG[l]
def recips(d): return [l for l in DONORS[d] if (lang(l)['kind']==d).sum()>=15]
def pairs_of(d): return [(a,b) for a,b in itertools.combinations(DONORS[d],2) if FAM[a]!=FAM[b]]
RATE=None
def rates():
    """share of languages that borrow each meaning, per language (so that languages in use can be left out)"""
    global RATE
    if RATE is None: G=R1.F.assign(l=(R1.F.kind!='native')*1.).groupby(['con','Language_ID']).l.mean().unstack(); RATE=G
    return RATE
def rate(cons,leave): G=rates(); m=G.drop(columns=[c for c in leave if c in G]).mean(axis=1); r=m.reindex(cons).fillna(m.mean()).values; return np.log((r+.03)/(1-r+.03))
def train_table(donors):
    pr=[];cnt=np.zeros(S2.K0)
    for d in donors:
        q=[]
        for a,b in pairs_of(d):
            A,B=lang(a),lang(b); ib=collections.defaultdict(list)
            for j in np.flatnonzero(B['kind']==d): ib[B['con'][j]].append(j)
            for i in np.flatnonzero(A['kind']==d): q+=[(A['c'][i],B['c'][j]) for j in ib.get(A['con'][i],())]
        r=np.random.default_rng(3); pr+=[q[i] for i in r.permutation(len(q))[:400]]
        for l in DONORS[d]:
            for c in lang(l)['c']: np.add.at(cnt,c,1)
    return S2.learn(pr,(cnt+5)/(cnt+5).sum())
TAB={}; RAW={}
def raw(tab,a,b):
    if (tab,a,b) in RAW: return RAW[tab,a,b]
    if (tab,b,a) in RAW: return RAW[tab,b,a].T
    A,B=lang(a),lang(b); RAW[tab,a,b]=S2.simmat(A['P'],A['L'],B['P'],B['L'],*TAB[tab],.6); return RAW[tab,a,b]
class Pair:
    def __init__(s,tab,a,b,ma,mb,seed=0,nperm=60):
        A,B=lang(a),lang(b); s.a,s.b=a,b; s.ia,s.ib=np.flatnonzero(ma),np.flatnonzero(mb); M=raw(tab,a,b)[np.ix_(s.ia,s.ib)]; Z=S1.surprise(M); ca,cb=A['con'][s.ia],B['con'][s.ib]; cx,cy=collections.defaultdict(list),collections.defaultdict(list)
        for i,c in enumerate(ca): cx[c].append(i)
        for j,c in enumerate(cb): cy[c].append(j)
        ks=sorted(set(ca)&set(cb)); s.links=np.array([(i,j) for c in ks for i in cx[c] for j in cy[c]],int).reshape(-1,2); la,lb=A['L'][s.ia],B['L'][s.ib]
        f=lambda q: np.c_[M[q[:,0],q[:,1]],Z[q[:,0],q[:,1]],np.minimum(la[q[:,0]],lb[q[:,1]])] if len(q) else np.zeros((0,3)); s.x=f(s.links); s.bor=rate(ca[s.links[:,0]],LEAVE) if len(s.links) else np.zeros(0); r=np.random.default_rng(seed); s.null=[]
        for _ in range(nperm): p=r.permutation(len(ks)); q=np.array([(i,j) for u,v in enumerate(p) if u!=v for i in cx[ks[u]] for j in cy[ks[v]]],int).reshape(-1,2); s.null.append((f(q),rate(ca[q[:,0]],LEAVE)))
LEAVE=[]
def FT(x,b): z=x[:,1]; s=x[:,0]; n=np.minimum(x[:,2],8); return np.c_[z,z**2,s,s/np.maximum(n,1),np.maximum(z-2.5,0),s*z/10,n]      # sound evidence only; meaning is kept apart
def sets_of(d,nsets=12):
    R=recips(d); S=[c for c in itertools.combinations(R,3) if len({FAM[l] for l in c})==3]; r=np.random.default_rng(5); return [S[i] for i in r.permutation(len(S))[:nsets]],R
def others(d,ls):
    o=[]
    for l in ls: k=lang(l)['kind']; c=[x for x,n in collections.Counter(k).most_common() if x not in('native',d) and n>=20 and x not in o]; o.append(c[0] if c else 'none')
    return o
def make(tab,d,ls,kind,nmax,seed):
    global LEAVE; LEAVE=list(ls); keeps=[['native']+([d] if kind=='shared' else [o] if kind=='different donors' else []) for o in others(d,ls)]; ms=[]
    for l,k in zip(ls,keeps):
        m=np.isin(lang(l)['kind'],k)
        if nmax: r=np.random.default_rng([seed,811]); i=np.flatnonzero(m&(lang(l)['kind']!='native')); m[i]=False; m[r.permutation(i)[:nmax]]=True
        ms.append(m)
    return ms,[Pair(tab,a,b,ma,mb,seed) for (a,ma),(b,mb) in itertools.combinations(list(zip(ls,ms)),2)]
def train_links(tab,donors):
    """link model: true shared loans against the same words with meanings shuffled"""
    X=[];Y=[];W=[]
    for d in donors:
        S,_=sets_of(d,4); xx=[];yy=[]
        for q,ls in enumerate(S):
            ms,pr=make(tab,d,ls,'shared',None,q)
            for p in pr:
                k=np.array([lang(p.a)['kind'][p.ia[i]]==d and lang(p.b)['kind'][p.ib[j]]==d for i,j in p.links]); xx+=[FT(p.x,p.bor)[k]]; yy+=[np.ones(k.sum())]
                for n in p.null[:3]: xx.append(FT(*n)); yy.append(np.zeros(len(n[0])))
        x,y=np.vstack(xx),np.hstack(yy); X.append(x);Y.append(y);W.append(np.where(y>0,.5/y.sum(),.5/(1-y).sum())*1000)
    from sklearn.preprocessing import StandardScaler; from sklearn.pipeline import make_pipeline
    m=make_pipeline(StandardScaler(),LogisticRegression(C=1,max_iter=3000)); m.fit(np.vstack(X),np.hstack(Y),logisticregression__sample_weight=np.hstack(W)); return m
LM={}
def lr(tab,x,b): return np.clip(LM[tab].decision_function(FT(x,b)),-6,9) if len(x) else np.zeros(0)
GRID=np.array([.003,.01,.02,.04,.08,.15,.25])
def stat(L,bor):
    """best total evidence over shares of true links; meanings that are often borrowed get a larger share"""
    w=np.clip(np.exp(.7*(bor-bor.mean())),.2,4); return max(np.log1p(np.minimum(g*w,.6)*(np.exp(L)-1)).sum() for g in GRID)
def study(a):
    tab,d,ls,kind,nmax,seed,ho=a; ms,pr=make(tab,d,ls,kind,nmax,seed); L=[lr(tab,p.x,p.bor) for p in pr]; al=lambda v:np.concatenate(v); B=al([p.bor for p in pr]); obs=stat(al(L),B); nul=np.array([stat(al([lr(tab,*p.null[q]) for p in pr]),al([p.null[q][1] for p in pr])) for q in range(len(pr[0].null))])
    r=dict(donor=d,langs='+'.join(ls),kind=kind,loans_each=nmax or 0,seed=seed,stat=obs,nmean=nul.mean(),nsd=nul.std(),z=(obs-nul.mean())/max(nul.std(),1.),own='+'.join(others(d,ls)) if kind=='different donors' else '')
    w=np.clip(np.exp(.7*(B-B.mean())),.2,4); g=GRID[np.argmax([np.log1p(np.minimum(g*w,.6)*(np.exp(al(L))-1)).sum() for g in GRID])]; k=lambda l,i:lang(l)['kind'][i]; G=collections.defaultdict(set); rows=[]
    for p,q in zip(pr,L):
        ww=np.clip(np.exp(.7*(p.bor-B.mean())),.2,4); pi=np.minimum(g*ww,.6); post=pi*np.exp(q)/(1-pi+pi*np.exp(q))
        for (i,j),po in zip(p.links,post):
            u,v=(p.a,int(p.ia[i])),(p.b,int(p.ib[j]))
            if po>=.3: rows.append((po,k(*u)==d and k(*v)==d,k(*u)!='native' and k(*v)!='native'))
            if po>=POST: G[u].add(v); G[v].add(u)
    for c in (.5,.7,.8,.9): t=[x for x in rows if x[0]>=c]; r[f'n{c}']=len(t); r[f'ok{c}']=sum(x[1] for x in t); r[f'loan{c}']=sum(x[2] for x in t)
    r['true']=sum(int(sum(k(p.a,p.ia[i])==d and k(p.b,p.ib[j])==d for i,j in p.links)) for p in pr)
    if kind=='shared':
        seen=set(); C=[]
        for n in list(G):
            if n in seen: continue
            st=[n]; c=[]
            while st:
                x=st.pop()
                if x not in seen: seen.add(x); c.append(x); st+=list(G[x]-seen)
            C.append(c)
        T=collections.defaultdict(set)
        for l,m in zip(ls,ms):
            for i in np.flatnonzero(m):
                if k(l,i)==d and isinstance(lang(l)['src'][i],str):
                    t=S2.code(lang(l)['src'][i])
                    if len(t)>=2: T[lang(l)['con'][i]].add(tuple(t))
        allT=sorted({t for v in T.values() for t in v}); res=[]; sc=lambda a,b: S2.score(np.array(a),np.array(b),*TAB[tab],.6)
        for c in C:
            con=lang(c[0][0])['con'][c[0][1]]
            if con in T:
                f=lambda x: np.mean([raw(tab,x[0],y[0])[x[1],y[1]] for y in c if y[0]!=x[0]] or [0]); b=max(c,key=f); w_=lang(b[0])['c'][b[1]]; own=max(sc(w_,t) for t in T[con]); rest=np.array([sc(w_,t) for t in allT if t not in T[con]])
                if len(rest): res.append((np.mean(rest<own)+.5*np.mean(rest==own),float(own>rest.max())))
        if res: r.update(guesses=len(res),closer=np.mean([x[0] for x in res]),best=np.mean([x[1] for x in res]))
        r['examples']=' | '.join(lang(c[0][0])['mean'][c[0][1]].replace('the ','')+': '+'/'.join(lang(l)['Form'][i] for l,i in c) for c in sorted(C,key=lambda c:-len(c))[:6]); inC={x for c in C for x in c}; r['held']=[]
        global LEAVE
        for h in ho:
            LEAVE=list(ls)+[h]; H=lang(h); mh=np.isin(H['kind'],['native',d]); idx=np.flatnonzero(mh); best=np.full(len(idx),-6.)
            for l,m in zip(ls,ms):
                p=Pair(tab,h,l,mh,m,seed,0); q=lr(tab,p.x,p.bor)
                for (i,j),v in zip(p.links,q): best[i]=max(best[i],v+(2.5 if (l,int(p.ib[j])) in inC else 0))
            y=(H['kind'][idx]==d)*1; bo=rate(H['con'][idx],LEAVE); o=best+.8*bo+np.random.default_rng(seed).random(len(best))*1e-6; o2=best+np.random.default_rng(seed).random(len(best))*1e-6; tp=lambda v:int(y[np.argsort(-v)[:20]].sum()); cov={lang(l)['con'][i] for l,m in zip(ls,ms) for i in np.flatnonzero(m) if k(l,i)==d}; r['held'].append((h,int(y.sum()),sum(1 for i,v in zip(idx,y) if v and H['con'][i] in cov),AUC(y,o),tp(o),tp(o2),y.mean()))
    return r
POST=.7
def prep(d):
    tr=[x for x in ALLD if x!=d]; TAB[d]=train_table(tr);
    for x in tr:
        for a,b in pairs_of(x): raw(d,a,b)
    LM[d]=train_links(d,tr); return d,TAB[d],LM[d]
if __name__=='__main__':
    for l in {l for v in DONORS.values() for l in v}: lang(l)
    rates()
    with mp.get_context('fork').Pool(2) as p:
        for d,t,m in p.imap(prep,ALLD): TAB[d],LM[d]=t,m; print('learned without',d,flush=True)
    J=[]
    for d in ALLD:
        S,R=sets_of(d)
        for a,b in pairs_of(d): raw(d,a,b)
        for q,c in enumerate(S):
            ho=[h for h in R if FAM[h] not in {FAM[l] for l in c}]
            for kind,n in (('shared',None),('natives only',None),('different donors',None),('shared',40),('shared',20)): J.append((d,d,c,kind,n,q,ho if n is None else []))
    with mp.get_context('fork').Pool(2) as p: R=pd.DataFrame(p.imap(study,J,chunksize=1))
    H=pd.DataFrame([(r.donor,r.langs)+h for r in R.itertuples() if isinstance(r.held,list) for h in r.held],columns=['donor','langs','held_out','loans','reachable','auc','top20','top20_sound','share']); R=R.drop(columns='held')
    # decision level for each donor: just above the 95th percentile of the controls of the other donors
    c=R[(R.kind!='shared')]; R['level']=[max(3.,np.quantile(c[c.donor!=d].z,.95)) for d in R.donor]; R['detected']=R.z>R.level; R.to_csv(_out+'_sets.csv',index=False); H.to_csv(_out+'_heldout.csv',index=False)
    print(R.groupby(['donor','kind','loans_each']).agg(sets=('z','size'),found=('detected','sum'),level=('level','first'),zmin=('z','min'),zmed=('z','median'),zmax=('z','max'),n7=('n0.7','sum'),ok7=('ok0.7','sum'),n9=('n0.9','sum'),ok9=('ok0.9','sum'),true=('true','sum'),closer=('closer','mean'),best=('best','mean')).round(2).to_string())
    print(H.groupby(['donor','held_out']).agg(tests=('auc','size'),loans=('loans','median'),reachable=('reachable','mean'),share=('share','mean'),auc=('auc','mean'),top20=('top20','mean'),sound=('top20_sound','mean'),lo=('top20','min')).round(2).to_string())
