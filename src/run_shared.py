"""Hide a donor completely and look for it across unrelated languages that borrowed from it (shared.py).
python run_shared.py dev|test <out prefix> [old]      'old' leaves out meanings of the modern world (plastic, airplane, police ...)"""
import os,sys,itertools,collections; os.environ['OMP_NUM_THREADS']='1'
import numpy as np,pandas as pd,multiprocessing as mp
import shared as SH, realdata as D
from known import norm
from paths import EXT
from sklearn.metrics import roc_auc_score as AUC
FAM=dict(Swahili='Niger-Congo',Hausa='Afroasiatic',TarifiytBerber='Afroasiatic',Kanuri='Saharan',Archi='Nakh-Daghestanian',Bezhta='Nakh-Daghestanian',Ket='Yeniseian',KildinSaami='Uralic',Sakha='Turkic',Oroqen='Tungusic',Japanese='Japonic',Vietnamese='Austroasiatic',CeqWong='Austroasiatic',WhiteHmong='Hmong-Mien',Thai='Tai-Kadai',Indonesian='Austronesian',Malagasy='Austronesian',Hawaiian='Austronesian',Dutch='Indo-European',English='Indo-European',Romanian='Indo-European',ImbaburaQuechua='Quechuan',Mapudungun='Araucanian',Otomi='Oto-Manguean',Qeqchi='Mayan',ZinacantanTzotzil='Mayan',Wichi='Matacoan',Yaqui='Uto-Aztecan',Kalina='Cariban',Gurindji='Pama-Nyungan')
DONORS=dict(Spanish=['ImbaburaQuechua','Mapudungun','Otomi','Qeqchi','TarifiytBerber','Wichi','Yaqui','Kalina'],Russian=['Archi','Bezhta','Ket','KildinSaami','Sakha'],
 English=['Hausa','Hawaiian','Indonesian','Japanese','Kanuri','Swahili','Thai','Malagasy','Gurindji'],French=['Hausa','TarifiytBerber','Kalina','Malagasy','Dutch','Romanian','English'],Arabic=['Archi','Hausa','TarifiytBerber','Kanuri','Swahili'],Chinese=['Japanese','Oroqen','Vietnamese','WhiteHmong'])
PART=dict(dev=['Spanish','Russian'],test=['English','French','Arabic','Chinese']); T0=2.75     # likeness level that counts as a link; fixed on Spanish and Russian
found=lambda R: (R['obs3']-R['exp3']>=4)&(R['z3']>=5)                              # a shared source is reported; fixed on Spanish and Russian
def load(old=False):
    F=pd.read_csv(EXT+'wold/forms.csv',dtype=str); P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); B=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str); B=B[B.Source_relation=='immediate'].drop_duplicates('Target_Form_ID').set_index('Target_Form_ID')
    F['donor']=F.ID.map(B.Source_languoid).replace(D.MERGE); F['src']=F.ID.map(B.Source_word); F['b']=F.Borrowed.str[0]; F=F[F.Segments.notna()].copy(); F['s']=F.Segments.map(D.segs); F=F[F.s.map(len)>0]; F['con']=F.Parameter_ID.map(P.Concepticon_ID); F['mean']=F.Parameter_ID.map(P.Name); F['field']=F.Parameter_ID.map(P.Semantic_field); F=F[F.con.notna()]
    if old:       # a meaning counts as modern if it belongs to the survey's 'Modern world' field
        F=F[F.field!='Modern world']
    F=F.drop_duplicates(['Language_ID','Form','con']); F['kind']=np.where(F.b=='5','native',np.where((F.b=='1')&F.donor.notna()&(F.donor!='Unidentified'),F.donor,'?')); return F[F.kind!='?'],P
OLD='old' in sys.argv; F,P=load(OLD); LG={}
def lang(l):
    if l not in LG:
        x=F[F.Language_ID==l].reset_index(drop=True); p=SH.prepare(l,x.s.tolist(),x.con.tolist())
        for c in ('kind','Form','mean','src'): p[c]=x[c].values[p['row']]
        p['s']=[x.s[i] for i in p['row']]; LG[l]=p
    return LG[l]
def cut(p,keep,nmax=None,seed=0):
    m=np.isin(p['kind'],keep)
    if nmax is not None:
        r=np.random.default_rng([seed,811]); i=np.flatnonzero(m&(p['kind']!='native')); m[i]=False; m[r.permutation(i)[:nmax]]=True
    return m
MC={}
def rawsim(a,b):
    if (a,b) not in MC: A,B_=lang(a),lang(b); MC[a,b]=SH.simmat(A['P'],A['L'],B_['P'],B_['L'],SH.base_sub(),SH.WT)
    return MC[a,b]
class Pair(SH.Pair):
    def __init__(s,a,b,ma,mb,seed=0,nperm=100):
        A,B_=lang(a),lang(b); s.a,s.b=a,b; s.ia,s.ib=np.flatnonzero(ma),np.flatnonzero(mb); s.Z=SH.surprise(rawsim(a,b)[np.ix_(s.ia,s.ib)]); ca,cb=A['con'][s.ia],B_['con'][s.ib]; cy=collections.defaultdict(list); cx=collections.defaultdict(list)
        for j,c in enumerate(cb): cy[c].append(j)
        for i,c in enumerate(ca): cx[c].append(i)
        ks=sorted(set(ca)&set(cb)); s.links=[(i,j) for i,c in enumerate(ca) for j in cy.get(c,())]; s.z=np.array([s.Z[i,j] for i,j in s.links]); r=np.random.default_rng(seed); s.null=[]
        for _ in range(nperm): p=r.permutation(len(ks)); s.null.append(np.array([s.Z[i,j] for u,v in enumerate(p) if u!=v for i in cx[ks[u]] for j in cy[ks[v]]]))
def build(ls,keeps,nmax=None,seed=0): ms=[cut(lang(l),k,nmax,seed) for l,k in zip(ls,keeps)]; return ms,[Pair(a,b,ma,mb,seed) for (a,ma),(b,mb) in itertools.combinations(list(zip(ls,ms)),2)]
def clusters(ls,ms,pr,t=T0):
    """groups of same-meaning words joined by links at level t or more: {meaning: [(language, word index)]}"""
    G=collections.defaultdict(set)
    for p in pr:
        for (i,j),z in zip(p.links,p.z):
            if z>=t: a,b=(p.a,int(p.ia[i])),(p.b,int(p.ib[j])); G[a].add(b); G[b].add(a)
    seen=set(); out=[]
    for n in list(G):
        if n in seen: continue
        st=[n]; c=[]
        while st:
            q=st.pop()
            if q in seen: continue
            seen.add(q); c.append(q); st+=list(G[q]-seen)
        if len({q[0] for q in c})>1: out.append(c)
    return out
def consensus(c):
    """guess at the source form: the member most like all the others"""
    if len(c)==1: return c[0]
    f=lambda a,b: rawsim(a[0],b[0])[a[1],b[1]] if (a[0],b[0]) in MC else rawsim(b[0],a[0])[b[1],a[1]]
    return max(c,key=lambda a: (np.mean([f(a,b) for b in c if b[0]!=a[0]] or [0]),len(lang(a[0])['s'][a[1]])))
def study(a):
    d,ls,kind,nmax,seed,ho=a; oth=[]
    for l in ls:          # for the control: this language's own loans from a donor that no other language in the set shares
        k=lang(l)['kind']; c=[x for x,n in collections.Counter(k).most_common() if x not in('native',d) and n>=20 and x not in oth]; oth.append(c[0] if c else 'none')
    keeps=[['native']+([d] if kind=='shared' else [o] if kind=='different donors' else []) for o in oth]; ms,pr=build(ls,keeps,nmax,seed); r=dict(donor=d,langs='+'.join(ls),kind=kind,loans_each=nmax or 0,seed=seed)
    for t in (2,2.5,3): o,e,p,z=SH.evidence(pr,t); r.update({f'obs{t}':o,f'exp{t}':round(e,1),f'p{t}':p,f'z{t}':z})
    r['own']='+'.join(oth) if kind=='different donors' else ''; k=lambda l,i:lang(l)['kind'][i]; n=ok=okany=0
    for p in pr:
        for (i,j),z in zip(p.links,p.z):
            if z>=T0: u,v=k(p.a,p.ia[i]),k(p.b,p.ib[j]); n+=1; ok+=(u==d and v==d); okany+=(u!='native' and v!='native')
    r.update(links=n,links_right=ok,links_both_loans=okany,true_pairs=sum((k(p.a,p.ia[i])==d and k(p.b,p.ib[j])==d) for p in pr for i,j in p.links))
    if kind=='shared':
        C=clusters(ls,ms,pr); srcs=[]           # every donor word recorded for this donor, for judging the guesses only
        for l in ls: g=lang(l); srcs+=[(g['con'][i],g['src'][i]) for i in np.flatnonzero(ms[ls.index(l)]) if g['kind'][i]==d and isinstance(g['src'][i],str)]
        T=collections.defaultdict(set)
        for c,s in srcs:
            q=norm(s)
            if len(q)>=2: T[c].add(q)
        allT=sorted({q for v in T.values() for q in v}); res=[]
        import known as K
        for c in C:
            con=lang(c[0][0])['con'][c[0][1]]
            if con in T and allT:
                g=consensus(c); w=norm(''.join(lang(g[0])['s'][g[1]])); own=max(K.sim(w,q) for q in T[con]); rest=np.array([K.sim(w,q) for q in allT if q not in T[con]]); res.append((np.mean(rest<own)+.5*np.mean(rest==own),(own>rest.max())*1.) if len(rest) else (np.nan,np.nan))
        if res: r.update(guesses=len(res),closer_than_other=np.nanmean([q[0] for q in res]),best_of_all=np.nanmean([q[1] for q in res]))
        r['examples']=' | '.join(lang(c[0][0])['mean'][c[0][1]].replace('the ','')+': '+'/'.join(lang(l)['Form'][i] for l,i in c) for c in sorted(C,key=lambda c:-len(c))[:6])
        for h in ho:      # a language not used so far: which of its words come from the same hidden source?
            mh=cut(lang(h),['native',d],nmax,seed); inC={(l,i) for c in C for l,i in c}; H=lang(h); idx=np.flatnonzero(mh); best=np.zeros(len(idx));
            for l,m in zip(ls,ms):
                p=Pair(h,l,mh,m,seed,1)
                for (i,j),z in zip(p.links,p.z): best[i]=max(best[i],z+(3 if (l,int(p.ib[j])) in inC else 0))
            y=(H['kind'][idx]==d)*1; o=best+np.random.default_rng(seed).random(len(best))*1e-6; top=np.argsort(-o)[:20]; known_con={lang(l)['con'][i] for c in C for l,i in c}; r.setdefault('held',[]).append((h,int(y.sum()),AUC(y,o),int(y[top].sum()),y.mean()))
    return r
def jobs(part,nsets=12):
    J=[]
    for d in PART[part]:
        R=[l for l in DONORS[d] if (lang(l)['kind']==d).sum()>=15]; S=[c for c in itertools.combinations(R,3) if len({FAM[l] for l in c})==3]; r=np.random.default_rng(5); S=[S[i] for i in r.permutation(len(S))[:nsets]]
        for q,c in enumerate(S):
            ho=[h for h in R if FAM[h] not in {FAM[l] for l in c}]
            for kind,n in (('shared',None),('natives only',None),('different donors',None),('shared',40),('shared',20),('shared',10)): J.append((d,c,kind,n,q,ho if n is None else []))
    return J
if __name__=='__main__':
    part,out=sys.argv[1],sys.argv[2]; J=jobs(part)
    for d in PART[part]:
        for a,b in itertools.combinations(DONORS[d],2):
            if FAM[a]!=FAM[b]: rawsim(a,b); MC[b,a]=MC[a,b].T
    with mp.get_context('fork').Pool(2) as p: R=pd.DataFrame(p.imap(study,J,chunksize=1))
    H=pd.DataFrame([(r.donor,r.langs)+h for r in R.itertuples() if isinstance(getattr(r,'held',None),list) for h in r.held],columns=['donor','langs','held_out','loans','auc','top20','share']); R.assign(detected=found(R)).drop(columns=[c for c in ['held'] if c in R]).to_csv(out+'_sets.csv',index=False); H.to_csv(out+'_heldout.csv',index=False)
    R['detected']=found(R); R['ratio']=R['obs2.5']/R['exp2.5'].clip(lower=1); pd.set_option('display.width',220)
    print(R.groupby(['donor','kind','loans_each']).agg(sets=('links','size'),detected=('detected','sum'),obs=('obs2.5','median'),exp=('exp2.5','median'),ratio_min=('ratio','min'),ratio=('ratio','median'),ratio_max=('ratio','max'),z_min=('z2.5','min'),z_max=('z2.5','max'),links=('links','sum'),right=('links_right','sum'),both_loans=('links_both_loans','sum'),true=('true_pairs','sum'),closer=('closer_than_other','mean'),best=('best_of_all','mean')).round(2).to_string())
    if len(H): print(H.groupby(['donor','held_out']).agg(tests=('auc','size'),loans=('loans','median'),share=('share','mean'),auc=('auc','mean'),top20=('top20','mean'),lo=('top20','min')).round(2).to_string())
