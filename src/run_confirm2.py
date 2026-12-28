"""Remaining goals on the fresh languages: are the links right, can loans be picked in a language not used, is the guessed source form right?
These languages carry no loan tags, so a word counts as a loan from Spanish (or Russian) if it closely resembles the Spanish (Russian) dictionary word
for the same meaning: likeness .75 or more, and higher than 97 percent of other meanings. The rule was used before this run to list expected answers.
python run_confirm2.py <ids cldf folder> <out prefix>"""
import os,sys,itertools,collections; os.environ['OMP_NUM_THREADS']='1'
_ids,_out=sys.argv[1],sys.argv[2]; sys.argv=['x',_ids,_out]
import numpy as np,pandas as pd,multiprocessing as mp
import run_confirm as C, run_shared2 as R2, shared2 as S2, known as K
DC=K.Dictionaries(_ids); LIKE={}
def like(l,d):
    """for every word of language l: likeness to the word of the same meaning in d, and whether it passes as a loan"""
    if (l,d) not in LIKE:
        g=C.lang(l); m=K.match([[w] for w in g['Form']],g['con'],DC.get(d),nrand=40); LIKE[l,d]=(np.nan_to_num(m[:,0]),(np.nan_to_num(m[:,0])>=.75)&(np.nan_to_num(m[:,1])>=.97),~np.isnan(m[:,0]))
    return LIKE[l,d]
def job(a):
    d,ls,sd,ho=a; R2.LEAVE=list(ls); ms=[np.ones(len(C.lang(l)['L']),bool) for l in ls]; pr=[R2.Pair(d,x,y,mx,my,sd,0) for (x,mx),(y,my) in itertools.combinations(list(zip(ls,ms)),2)]; L=[R2.lr(d,p.x,p.bor) for p in pr]; al=np.concatenate; B=al([p.bor for p in pr]); A=al(L); w=np.clip(np.exp(.7*(B-B.mean())),.2,4); g=R2.GRID[np.argmax([np.log1p(np.minimum(q*w,.6)*(np.exp(A)-1)).sum() for q in R2.GRID])]
    G=collections.defaultdict(set); n=both=one=cov=0
    for p,q in zip(pr,L):
        pi=np.minimum(g*np.clip(np.exp(.7*(p.bor-B.mean())),.2,4),.6); po=pi*np.exp(q)/(1-pi+pi*np.exp(q))
        for (i,j),v in zip(p.links,po):
            if v>=.7:
                u,t=int(p.ia[i]),int(p.ib[j]); G[p.a,u].add((p.b,t)); G[p.b,t].add((p.a,u)); a_,b_=like(p.a,d),like(p.b,d)
                if a_[2][u] and b_[2][t]: cov+=1; both+=(a_[0][u]>=.5 and b_[0][t]>=.5 and (a_[1][u] or b_[1][t])); one+=(a_[1][u] or b_[1][t])
                n+=1
    seen=set(); cl=[]
    for x in list(G):
        if x in seen: continue
        st=[x]; c=[]
        while st:
            y=st.pop()
            if y not in seen: seen.add(y); c.append(y); st+=list(G[y]-seen)
        cl.append(c)
    dic=DC.get(d); allw=[x for v in dic.values() for x in v]; rng=np.random.default_rng(sd); cw=[]
    for c in cl:
        con=C.lang(c[0][0])['con'][c[0][1]]
        if con in dic and any(like(l,d)[1][i] for l,i in c):       # judge the guess only where the group really is a loan from d
            f=lambda x: np.mean([R2.raw(d,x[0],y[0])[x[1],y[1]] for y in c if y[0]!=x[0]] or [0]); b=max(c,key=f); wd=K.norm(C.lang(b[0])['Form'][b[1]]); own=max(K.sim(wd,t) for t in dic[con]); rest=np.array([K.sim(wd,allw[i]) for i in rng.integers(0,len(allw),300)]); cw.append((np.mean(rest<own)+.5*np.mean(rest==own),float(own>=rest.max())))
    r=dict(donor=d,langs='+'.join(ls),links=n,judged=cov,both=both,one=one,guesses=len(cw),closer=np.mean([x[0] for x in cw]) if cw else np.nan,best=np.mean([x[1] for x in cw]) if cw else np.nan); inC={x for c in cl for x in c}; H=[]
    for h in ho:
        R2.LEAVE=list(ls)+[h]; X=C.lang(h); best=np.full(len(X['L']),-6.)
        for l,m in zip(ls,ms):
            p=R2.Pair(d,h,l,np.ones(len(X['L']),bool),m,sd,0); q=R2.lr(d,p.x,p.bor)
            for (i,j),v in zip(p.links,q): best[i]=max(best[i],v+(2.5 if (l,int(p.ib[j])) in inC else 0))
        bo=R2.rate(X['con'],R2.LEAVE); o=best+.8*bo+np.random.default_rng(sd).random(len(best))*1e-6; y=like(h,d)[1]; t=np.argsort(-o)[:20]; H.append((d,'+'.join(ls),h,int(y.sum()),y.mean(),int(y[t].sum()),int((like(h,d)[0][t]>=.5).sum()),' ;; '.join(X['Form'][i]+' ('+X['mean'][i].replace('the ','')+')'+('*' if y[i] else '') for i in t)))
    return r,H
if __name__=='__main__':
    for d in ('Spanish','Russian'): R2.TAB[d]=R2.train_table([x for x in R2.ALLD if x!=d])
    R2.rates()
    for d in ('Spanish','Russian'): R2.LM[d]=R2.train_links(d,[x for x in R2.ALLD if x!=d]); R2.RAW.clear()
    J=[]
    for d,G,n,s in (('Spanish',C.SPAN,24,1),('Russian',C.RUSS,20,2)):
        for q,ls in enumerate(C.sets(G,n,s)):
            free=[h for h in sorted(G) if G[h] not in {G[l] for l in ls}] or [h for h in sorted(G) if h not in ls]; r=np.random.default_rng([q,77]); J.append((d,ls,q,[free[i] for i in r.permutation(len(free))[:3]]))
    for d in ('Spanish','Russian'): DC.get(d)
    for d,G in (('Spanish',C.SPAN),('Russian',C.RUSS)):
        for l in G: C.lang(l); like(l,d)
    with mp.get_context('fork').Pool(2) as p: o=p.map(job,J,chunksize=1)
    R=pd.DataFrame([x for x,_ in o]); H=pd.DataFrame([h for _,v in o for h in v],columns=['donor','langs','held_out','loans','share','top20','top20_loose','examples']); R.to_csv(_out+'_goals.csv',index=False); H.to_csv(_out+'_heldout.csv',index=False)
    print(R.groupby('donor')[['links','judged','both','one','guesses']].sum().to_string()); print(R.groupby('donor')[['closer','best']].mean().round(3).to_string()); print(H.groupby(['donor','held_out']).agg(tests=('top20','size'),loans=('loans','first'),share=('share','first'),top20=('top20','mean'),loose=('top20_loose','mean')).round(2).to_string())
    print(R.to_string()); print(H[['donor','held_out','top20','examples']].iloc[::9].to_string())
