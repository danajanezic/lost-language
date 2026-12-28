"""Real loanwords (World Loanword Database): hide the donors, ask how many there were and which word came from which.
Settings are those tuned on invented languages; nothing is tuned here.  Usage: python run_real.py <folder with forms.csv and borrowings.csv>"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); os.environ['OMP_NUM_THREADS']='1'
import unicodedata,re,numpy as np,pandas as pd,lostlang as L,multiprocessing as mp
from sklearn.metrics import adjusted_rand_score as ARI
VS=set('aeiouyæøœɐɑɒɔəɘɛɜɞɤɨɪɯɵʉʊʌʏɶɚɿʅ')
MERGE={'French (Anglo-Norman)':'French','Old French':'French','Middle French':'French','Late Latin':'Latin','Middle Chinese':'Chinese','Standard Arabic':'Arabic','Arabic (Moroccan)':'Arabic',
 'Early New High German':'German','New High German':'German','High German':'German','Bulgarian':'Slavic','Serbian':'Slavic','Kriol':'English','Ngaliwurru':'Jaminjung','Suriname Portuguese':'Portuguese'}
def segs(s):
    o=[]
    for x in str(s).split():
        x=x.split('/')[-1]; x=x.replace('ː','').replace('ˑ','')
        if x in('+','_','#','-','') or re.fullmatch('[⁰¹²³⁴⁵⁶⁷⁸⁹˥˦˧˨˩]+',x): continue
        o.append(x)
    return o
isv=lambda x: unicodedata.normalize('NFD',x)[0] in VS
def setup(cons,vows):
    L.CN,L.VN=cons,vows; L.NC,L.NV=len(cons),len(vows); L.P=L.NC+L.NV; L.Q=L.P+1; L.NAMES=cons+vows
    L.SIZE=[7,5,L.Q**2,L.Q**2,L.NC,L.NV,L.NC]; L.OFF=np.cumsum([0]+L.SIZE); L.VT=L.OFF[-1]
_bp=L.base_probs
def bp(nat,mode):      # real loans bring sounds the native words lack: give every attested sound a small floor
    p,f=_bp(nat,mode)
    for g in (L.G_C,L.G_V,L.G_COD):
        a,b=L.OFF[g],L.OFF[g+1]
        for q in (p,f): q[a:b]=.98*q[a:b]+.02/(b-a)
    return p,f
L.base_probs=bp
def load(d):
    F=pd.read_csv(d+'/forms.csv',dtype=str); B=pd.read_csv(d+'/borrowings.csv',dtype=str)
    B=B[B.Source_relation=='immediate'].drop_duplicates('Target_Form_ID').set_index('Target_Form_ID').Source_languoid; F['donor']=F.ID.map(B).replace(MERGE); return F
def prep(F,lang,sure=('1',),mn=25):
    X=F[(F.Language_ID==lang)&F.Segments.notna()].drop_duplicates('Form').copy(); X['s']=X.Segments.map(segs); X=X[X.s.map(len)>0]
    nat=X[X.Borrowed.str[0]=='5']; loan=X[X.Borrowed.str[0].isin(sure)&X.donor.notna()&(X.donor!='Unidentified')]; c=loan.donor.value_counts(); c=c[c>=mn]; return nat,loan[loan.donor.isin(c.index)],c
def job(a):
    lang,nat,W0,y0,sd,kind=a
    allw=nat+W0; inv=sorted({s for w in allw for s in w}); cons=[s for s in inv if not isv(s)]; vows=[s for s in inv if isv(s)]; setup(cons,vows); ix={s:i for i,s in enumerate(cons+vows)}
    e=lambda w:[ix[s] for s in w]; r=np.random.default_rng(sd); o=r.permutation(len(nat)); 
    nb=min(200,len(nat)//3) if kind=='null' else min(len(nat)//3,int(round(.25*len(W0)))); held=[nat[i] for i in o[:nb]]; tr=[e(nat[i]) for i in o[nb:nb+1000]]
    W=[e(w) for w in held] if kind=='null' else [e(w) for w in W0+held]; y=np.array([0]*nb if kind=='null' else list(y0)+[0]*nb)
    k,z,sc=L.fit(tr,W,seed=sd,Kmax=6); d=dict(language=lang,kind=kind,seed=sd,words=len(W),true_donors=len(set(y)-{0}),found=k,gain=max(sc)-sc[0],natives_flagged=(z[y==0]>0).mean())
    if kind!='null':
        m=y>0; kb,zb=L.baseline(tr,W,seed=sd); d.update(grouping_score=ARI(y,z),loans_only_score=ARI(y[m],z[m]),loans_flagged=(z[m]>0).mean(),found_simple=kb,grouping_simple=ARI(y,zb),z=' '.join(map(str,z)),y=' '.join(map(str,y)))
    return d
def build(F):
    J=[];info={}
    for lang in F.Language_ID.unique():
        sure=('1','2','3') if lang=='Gurindji' else ('1',); nat,loan,c=prep(F,lang,sure)
        if len(nat)<150: print('skipped, too few native words:',lang,len(nat)); continue
        N=nat.s.tolist(); J+=[(lang,N,[],[],sd,'null') for sd in range(10)]
        if len(c): 
            code={d:i+1 for i,d in enumerate(c.index)}; info[lang]=dict(c); J+=[(lang,N,loan.s.tolist(),loan.donor.map(code).tolist(),sd,'loans') for sd in range(10)]
    return J,info
if __name__=='__main__':
    F=load(sys.argv[1]); J,info=build(F); print(len(J),{k:{a:int(b) for a,b in v.items()} for k,v in info.items()})
    with mp.get_context('fork').Pool(os.cpu_count()) as p: R=pd.DataFrame(p.map(job,J,chunksize=2))
    R['donors']=R.language.map(lambda l:'; '.join(f'{a} {b}' for a,b in info.get(l,{}).items())); R.to_csv('real_results.csv',index=False); print('done')
