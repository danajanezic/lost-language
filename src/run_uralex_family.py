"""Does pooling by meaning over two families show an old layer at all? FROZEN and committed before running.
Section 93 (a look at the Germanic layer of Finnic) suggested that the pooled ranking's top is rich in loans from some Indo-European source even
though it cannot name the branch. Tested here on layers of UraLex not looked at so far.
SCORE as in dev_uralex_family.py: for meanings (m, m') the mean, over every (language of the Uralic group, witness), of the best normalised word
score; a meaning's evidence is the smaller of its row and column z-scores of the own-meaning score against the other meanings. TOP = the 20 best.
LABEL: a meaning is Indo-European-labelled if any language of the group has, for it, a UraLex borrowing row whose donor name contains one of
Indo, Iranian, Baltic, Slavic, Russian, Germanic, Latvian, Swedish, Alan, Ossetic.
CASES  T1 Finnic (203 204 207 208 209 210 211 212) with Lithuanian, Latvian
       T2 Volga and Permic (301 401 501 503 504) with Sanskrit, Avestan, Persian, Ossetic
CONTROLS each group with (Hawaiian, Maori) and with (Aymara, Central Thai).
CHECKS Q1 in T1 and in T2 the labelled meanings among the top 20 exceed chance with hypergeometric p of .01 or less;
       Q2 in none of the four controls with p of .05 or less.
GOAL: both. A pass says an old layer shows as an excess of loan meanings at the top (not which words, beyond that list of 20); a miss says not even that.
python run_uralex_family.py <ids cldf folder> <out prefix> <uralex cldf folder> x"""
import sys,os; _ids,_out,_ur=sys.argv[1],sys.argv[2],sys.argv[3]
import find_layer as FL
from find_layer import *
import numpy as np,pandas as pd
from scipy.stats import hypergeom
KEY=('Indo','Iranian','Baltic','Slavic','Russian','Germanic','Latvian','Swedish','Alan','Ossetic')
if __name__=='__main__':
    R2.TAB[M]=R2.train_table(T.MODEL[M]); P_,g_=R2.TAB[M][0],R2.TAB[M][1]; selfs=lambda X,lx: np.array([S2.score(X[n,:lx[n]],X[n,:lx[n]],P_,g_,.6) for n in range(len(lx))])
    f=pd.read_csv(_ur+'/forms.csv',dtype=str); b=pd.read_csv(_ur+'/borrowings.csv',dtype=str); p=pd.read_csv(_ur+'/parameters.csv',dtype=str).set_index('ID')
    f['form']=f.item_IPA.fillna(f.item_UPA).fillna(f.Form).str.strip(); f['meaning']=f.Parameter_ID.map(p.Concepticon_ID); f=f.dropna(subset=['form','meaning']); don=b.groupby('Target_Form_ID').SourceLanguoid.apply(lambda x:'|'.join(sorted(set(map(str,x))))).to_dict(); f['don']=f.ID.map(don).fillna('')
    I=pd.read_csv(_ids+'/forms.csv',dtype=str); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss; tmp=os.path.dirname(os.path.abspath(_out))+'/uralex_tmp/'; os.makedirs(tmp,exist_ok=True)
    def wit(name):
        i=il[il.Name==name].ID.iloc[0]; d=I[I.Language_ID==i]; d=pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna(); fn=tmp+name.replace(' ','_')+'.csv'; d.to_csv(fn,index=False); return FL.load(fn)
    def rank(a):
        fn=tmp+'F'+a+'.csv'; f[f.Language_ID==a][['form','meaning']].to_csv(fn,index=False); return FL.load(fn)
    G={'Finnic':['203','204','207','208','209','210','211','212'],'Volga-Permic':['301','401','501','503','504']}
    RUNS=[('T1','Finnic',['Lithuanian','Latvian']),('T2','Volga-Permic',['Sanskrit','Avestan','Persian','Ossetic'])]+[('control',g,w) for g in G for w in (['Hawaiian','Maori'],['Aymara','Central Thai'])]; out=[]
    for kind,g,ws in RUNS:
        LA=[rank(a) for a in G[g]]; LW=[wit(w) for w in ws]; ms=sorted(set().union(*[set(d.meaning) for d,_,_,_ in LW]) & set().union(*[set(d.meaning) for d,_,_,_ in LA])); n=len(ms); tot=np.zeros((n,n)); cnt=np.zeros((n,n))
        for Da,RA,rl,oa in LA:
            sa=selfs(RA,rl)
            for Db,A,la,ob in LW:
                Z=S2.simmat(RA,rl,A,la,P_,g_,.6).astype(float)/np.maximum(np.minimum(sa[:,None],selfs(A,la)[None,:]),1e-6); R=np.full((n,Z.shape[1]),np.nan)
                for i,m in enumerate(ms):
                    if m in oa: R[i]=Z[np.array(oa[m])].max(0)
                for j,m in enumerate(ms):
                    if m in ob:
                        v=R[:,np.array(ob[m])].max(1); ok=~np.isnan(v); tot[ok,j]+=v[ok]; cnt[ok,j]+=1
        Zb=np.where(cnt>0,tot/np.maximum(cnt,1),np.nan); d=np.diag(Zb).copy(); off=Zb.copy(); np.fill_diagonal(off,np.nan); sc=np.minimum((d-np.nanmean(off,1))/np.nanstd(off,1),(d-np.nanmean(off,0))/np.nanstd(off,0)); ok=~np.isnan(sc)
        sub=f[f.Language_ID.isin(G[g])]; lab=np.array([sub[sub.meaning==m].don.map(lambda s: any(k in s for k in KEY)).any() for m in ms]); od=np.argsort(-np.where(ok,sc,-99))[:20]; N=int(ok.sum()); K=int(lab[ok].sum()); x=int(lab[od].sum()); pv=float(hypergeom.sf(x-1,N,K,20))
        out.append(dict(kind=kind,group=g,witnesses='+'.join(ws),meanings=N,labelled=K,top20_labelled=x,expected=round(20*K/N,1),p=pv,top=' '.join(f"{nm.get(ms[i],'?')}{'*' if lab[i] else ''}" for i in od))); print(out[-1],flush=True)
    o=pd.DataFrame(out); o.to_csv(_out+'_uralex_family.csv',index=False); q1=(o[o.kind!='control'].p<=.01).all(); q2=(o[o.kind=='control'].p>.05).all()
    print('Q1',q1,'| Q2',q2,'|','GOAL MET' if q1 and q2 else 'GOAL MISSED'); print('DONE')
