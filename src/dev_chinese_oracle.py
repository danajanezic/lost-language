"""DEVELOPMENT look, not a test: Japanese against Mandarin. True pairs by rule (the Japanese word's recorded Chinese source, in pinyin without
tones, equals the pinyin of a Mandarin word of the same meaning). How many are listed by the tool's candidate cut with (a) the general table,
(b) a table learned from the true pairs of the other four folds (an upper bound for sound-for-sound correspondences), prior weight 50 as in the
tool and 5?"""
import sys,os; _av=list(sys.argv)
import find_layer as FL
from find_layer import *
from paths import EXT
import unicodedata as U, re
tmp='/home/claude/fresh/try/cand4_tmp/'; A_,B_=_av[5],_av[6]
R2.TAB[M]=R2.train_table(T.MODEL[M]); P_,g_=R2.TAB[M][0],R2.TAB[M][1]; selfs=lambda X,lx,P: np.array([S2.score(X[n,:lx[n]],X[n,:lx[n]],P,g_,.6) for n in range(len(lx))])
pin=lambda w: re.sub(r'[^a-z]','',''.join(c for c in U.normalize('NFD',str(w).lower()) if not U.combining(c)))
Wf=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Bw=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str); Bw=Bw[Bw.Source_languoid.str.contains('Chinese',na=False)&Bw.Source_word.notna()]; src=Bw.groupby('Target_Form_ID').Source_word.apply(lambda s:{pin(x) for x in s}).to_dict(); val=Wf.set_index('ID').Value.map(pin).to_dict()
Da,RA,rl,oa=FL.load(tmp+A_+'.csv'); Db,A,la,ob=FL.load(tmp+B_+'.csv'); con=Da.meaning.values; true={}
for n,(i,m) in enumerate(zip(Da.id,con)):
    tj=[j for j in ob.get(m,()) if val.get(Db.id[j],'') and val.get(Db.id[j]) in src.get(i,set())]
    if tj: true[n]=tj
print(A_,'words',len(Da),'labelled Chinese',int(Da.label.fillna('').str.contains('Chinese').sum()),'| true pairs with',B_,len(true),flush=True)
def zm(P): return S2.simmat(RA,rl,A,la,P,g_,.6).astype(float)/np.maximum(np.minimum(selfs(RA,rl,P)[:,None],selfs(A,la,P)[None,:]),1e-6)
def cands(Zs):
    ps=[AD.chance(Z,con,ob) for Z in Zs]; p=ps[0][0]; lg=lambda q: -np.log10(np.clip(q,1e-300,1)); sc=lg(p)
    for q,_ in ps[1:]: sc=np.fmax(sc,lg(q))
    elig=np.nonzero(~np.isnan(p))[0]; sh=[]
    for s in range(20):
        c2=con.copy(); c2[elig]=con[elig][np.random.default_rng(s).permutation(len(elig))]; v=None
        for Z in Zs:
            x=lg(AD.chance(Z,c2,ob)[0]); v=x if v is None else np.fmax(v,x)
        sh.append(v)
    idx=np.nonzero(~np.isnan(sc))[0]; od=idx[np.argsort(-sc[idx],kind='stable')]; S=np.sort(np.concatenate([x[~np.isnan(x)] for x in sh])); kb=0
    for k in range(1,len(od)+1):
        if (len(S)-np.searchsorted(S,sc[od[k-1]],side='left'))/20<=.10*k: kb=k
    return set(od[:kb])
def table(pairs,w):
    fa_=np.bincount(np.concatenate([RA[n,:rl[n]] for n in range(len(rl))]),minlength=S2.K0)+1.; fb_=np.bincount(np.concatenate([A[n,:la[n]] for n in range(len(la))]),minlength=S2.K0)+1.; E=np.outer(fa_/fa_.sum(),fb_/fb_.sum()); e0=E*np.exp(P_); e0/=e0.sum(); Pm=P_.copy()
    for _ in range(3):
        C=np.zeros((S2.K0,S2.K0))
        for n,j in pairs:
            for x,y in S2.align(RA[n,:rl[n]],A[j,:la[j]],Pm,g_):
                if x>=0 and y>=0: C[x,y]+=1
        q=(C+w*e0)/(C.sum()+w); Pm=np.clip(P_+np.log(q/e0),-4,5)
    return Pm
Z0=zm(P_); L0=cands([Z0]); rep=lambda name,L: print(name,'| candidates',len(L),'| true pairs listed',sum(1 for n in true if n in L),'of',len(true),'| Chinese-labelled among candidates',int(Da.iloc[sorted(L)].label.fillna('').str.contains('Chinese').sum()),flush=True); rep('general table',L0)
keys=sorted(true); fold={n:i%5 for i,n in enumerate(np.random.default_rng(0).permutation(keys))}
for w in (50.,5.):
    Z2=Z0.copy()
    for k in range(5):
        Pm=table([(n,true[n][0]) for n in keys if fold[n]!=k],w); Zk=zm(Pm); rows=[n for n in range(len(rl)) if fold.get(n,n%5)==k]; Z2[rows]=Zk[rows]
    rep(f'table learned from the true pairs of other folds, prior weight {int(w)}',cands([Z0,Z2]))
print('DONE')
