"""DEVELOPMENT look, not a test: Germanic layer of Finnic, donor words of NEAR meanings allowed.
Nearness measured from the Intercontinental Dictionary Series itself: two meanings are near if one word form covers both in languages of at least
MINFAM families (Indo-European and Uralic left out). Pooled score as in dev_uralex_family.py but against every meaning of the Germanic lists;
each entry standardised by its row and by its column (smaller of the two); a meaning's evidence is the best entry among its own and near meanings,
corrected for their number (Sidak on the normal tail)."""
import sys,os; _ids,_out,_ur,_w,_g,_key,_mf=sys.argv[1:8]
import find_layer as FL
from find_layer import *
import numpy as np,pandas as pd,collections,itertools
from scipy.stats import norm, mannwhitneyu as U
R2.TAB[M]=R2.train_table(T.MODEL[M]); P0,g_=R2.TAB[M][0],R2.TAB[M][1]
selfs=lambda X,lx: np.array([S2.score(X[n,:lx[n]],X[n,:lx[n]],P0,g_,.6) for n in range(len(lx))])
f=pd.read_csv(_ur+'/forms.csv',dtype=str); b=pd.read_csv(_ur+'/borrowings.csv',dtype=str); p=pd.read_csv(_ur+'/parameters.csv',dtype=str).set_index('ID')
f['form']=f.item_IPA.fillna(f.item_UPA).fillna(f.Form).str.strip(); f['meaning']=f.Parameter_ID.map(p.Concepticon_ID); f=f.dropna(subset=['form','meaning']); don=b.groupby('Target_Form_ID').SourceLanguoid.apply(lambda x:'|'.join(sorted(set(map(str,x))))).to_dict(); f['don']=f.ID.map(don).fillna('')
I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss; I['c']=I.Parameter_ID.map(ip); I=I.dropna()
fam=il.set_index('ID').Family; col=collections.defaultdict(set)
for (l,fo),g in I[~I.Language_ID.map(fam).isin(['Indo-European','Uralic'])].groupby(['Language_ID','Form']):
    cs=sorted(set(g.c))
    if 2<=len(cs)<=4:
        for x,y in itertools.combinations(cs,2): col[(x,y)].add(fam.get(l,l))
near=collections.defaultdict(set)
for (x,y),s in col.items():
    if len(s)>=int(_mf): near[x].add(y); near[y].add(x)
tmp=os.path.dirname(os.path.abspath(_out))+'/uralex_tmp/'
def wit(name):
    i=il[il.Name==name].ID.iloc[0]; d=I[I.Language_ID==i]; d=pd.DataFrame(dict(form=d.Form,meaning=d.c)).dropna(); fn=tmp+'N'+name.replace(' ','_')+'.csv'; d.to_csv(fn,index=False); return FL.load(fn)
def rank(a):
    fn=tmp+'F'+a+'.csv'; f[f.Language_ID==a][['form','meaning']].to_csv(fn,index=False); return FL.load(fn)
GR=_g.split(','); LA=[rank(a) for a in GR]; LW=[wit(w) for w in _w.split(',')]
mr=sorted(set().union(*[set(d.meaning) for d,_,_,_ in LA])); mc=sorted(set().union(*[set(d.meaning) for d,_,_,_ in LW])); nr,nc=len(mr),len(mc); tot=np.zeros((nr,nc)); cnt=np.zeros((nr,nc)); jc={m:j for j,m in enumerate(mc)}
for Da,RA,rl,oa in LA:
    sa=selfs(RA,rl)
    for Db,A,la,ob in LW:
        Z=S2.simmat(RA,rl,A,la,P0,g_,.6).astype(float)/np.maximum(np.minimum(sa[:,None],selfs(A,la)[None,:]),1e-6); R=np.full((nr,Z.shape[1]),np.nan)
        for i,m in enumerate(mr):
            if m in oa: R[i]=Z[np.array(oa[m])].max(0)
        for j,m in enumerate(mc):
            if m in ob:
                v=R[:,np.array(ob[m])].max(1); ok=~np.isnan(v); tot[ok,j]+=v[ok]; cnt[ok,j]+=1
Zb=np.where(cnt>=3,tot/np.maximum(cnt,1),np.nan); zz=np.minimum((Zb-np.nanmean(Zb,1,keepdims=True))/np.nanstd(Zb,1,keepdims=True),(Zb-np.nanmean(Zb,0,keepdims=True))/np.nanstd(Zb,0,keepdims=True))
sub=f[f.Language_ID.isin(GR)]; lab=np.array([sub[sub.meaning==m].don.str.contains(_key).any() for m in mr])
def ev(use_near):
    o=np.full(nr,np.nan); pick=['']*nr
    for i,m in enumerate(mr):
        cs=[c for c in ({m}|(near[m] if use_near else set())) if c in jc and not np.isnan(zz[i,jc[c]])]
        if not cs or m not in jc or np.isnan(zz[i,jc[m]]): continue
        v=[zz[i,jc[c]] for c in cs]; b_=int(np.argmax(v)); pv=1-(1-norm.sf(v[b_]))**len(cs); o[i]=-np.log10(max(pv,1e-300)); pick[i]=cs[b_]
    return o,pick
for name,un in (('same meaning only',False),('near meanings allowed',True)):
    sc,pick=ev(un); ok=~np.isnan(sc); od=np.argsort(-np.where(ok,sc,-99)); print(name,'| meanings',int(ok.sum()),'labelled',int(lab[ok].sum()),'AUC',round(U(sc[ok&lab],sc[ok&~lab]).statistic/(lab[ok].sum()*(~lab[ok]).sum()),3),'top20',int(lab[od[:20]].sum()),'top40',int(lab[od[:40]].sum()),flush=True)
    if un: print('mean near meanings',round(np.mean([len(near[m]) for m in mr]),1)); print([(nm.get(mr[i],'?'),nm.get(pick[i],'?'),int(lab[i])) for i in od[:30] if pick[i]!=mr[i]])
print('DONE')
