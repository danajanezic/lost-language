"""The leave-one-meaning-out rule for family-level detection, tested. FROZEN and committed before running.
Section 130 proposed, after seeing the figures: a family-level layer counts as detected only if it is detected by section 116's statistic
(meanings scoring 2.5 or more, above all 20 shuffles and more than 5 standard deviations over them) AND stays detected when any one of those
meanings is left out, the shuffles redone. On section 116's runs that rule keeps Saami with Germanic and drops the one false alarm.
CASES     Finnic with reconstructed Proto-Germanic and Gothic (seen in section 115 with the plain rule: 6.2 deviations on 3 meanings; not with
          the rule); Saami with Swedish and Old Norse (fresh for the family statistic).
CONTROLS  Finnic, Saami, Volga and Permic, Ugric (Hungarian, Mansi, Khanty), Samoyedic, each with (Basque, Hausa) and with (Hawaiian, Aymara):
          ten runs, none of these combinations run before.
CHECKS Q1 both cases detected by the rule. Q2 none of the ten controls detected by the rule.
GOAL: both.
python run_family_loo.py <ids cldf folder> <out prefix> <uralex cldf folder> <folder with pgmc_tmp and got_tmp>"""
import sys,os; _ids,_out,_ur,_wd=sys.argv[1:5]
import find_layer as FL
from find_layer import *
import numpy as np,pandas as pd
if __name__=='__main__':
    R2.TAB[M]=R2.train_table(T.MODEL[M]); P_,g_=R2.TAB[M][0],R2.TAB[M][1]; selfs=lambda X,lx: np.array([S2.score(X[n,:lx[n]],X[n,:lx[n]],P_,g_,.6) for n in range(len(lx))])
    f=pd.read_csv(_ur+'/forms.csv',dtype=str); p=pd.read_csv(_ur+'/parameters.csv',dtype=str).set_index('ID'); f['form']=f.item_IPA.fillna(f.item_UPA).fillna(f.Form).str.strip(); f['meaning']=f.Parameter_ID.map(p.Concepticon_ID); f=f.dropna(subset=['form','meaning'])
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss; tmp=os.path.dirname(os.path.abspath(_out))+'/famdet_tmp/'; os.makedirs(tmp,exist_ok=True)
    def wit(name):
        if name in ('Proto-Germanic','Gothic'): return FL.load(_wd+('/pgmc_tmp/pgmc.csv' if name=='Proto-Germanic' else '/got_tmp/got.csv'))
        d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; d=pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna(); fn=tmp+name.replace(' ','_')+'.csv'; d.to_csv(fn,index=False); return FL.load(fn)
    def rank(a):
        fn=tmp+'F'+a+'.csv'; f[f.Language_ID==a][['form','meaning']].to_csv(fn,index=False); return FL.load(fn)
    G={'Finnic':['203','204','207','208','209','210','211','212'],'Saami':['101','102','104','105','106','107','108'],'Volga-Permic':['301','401','501','503','504'],'Samoyedic':['901','902','907'],'Ugric':['601','701','807']}
    RUNS=[('case','Finnic',['Proto-Germanic','Gothic']),('case','Saami',['Swedish','Old Norse'])]+[('control',g,w) for g in ('Finnic','Saami','Volga-Permic','Ugric','Samoyedic') for w in (['Basque','Hausa'],['Hawaiian','Aymara'])]; out=[]
    for kind,g,ws in RUNS:
        LA=[rank(a) for a in G[g]]; LW=[wit(w) for w in ws]; ms=sorted(set().union(*[set(d.meaning.astype(str)) for d,_,_,_ in LW]) & set().union(*[set(d.meaning) for d,_,_,_ in LA])); n=len(ms); tot=np.zeros((n,n)); cnt=np.zeros((n,n))
        for Da,RA,rl,oa in LA:
            sa=selfs(RA,rl)
            for Db,A,la,ob in LW:
                ob={str(k):v for k,v in ob.items()}; Z=S2.simmat(RA,rl,A,la,P_,g_,.6).astype(float)/np.maximum(np.minimum(sa[:,None],selfs(A,la)[None,:]),1e-6); R=np.full((n,Z.shape[1]),np.nan)
                for i,m in enumerate(ms):
                    if m in oa: R[i]=Z[np.array(oa[m])].max(0)
                for j,m in enumerate(ms):
                    if m in ob:
                        v=R[:,np.array(ob[m])].max(1); ok=~np.isnan(v); tot[ok,j]+=v[ok]; cnt[ok,j]+=1
        with np.errstate(all='ignore'):
            Zb=np.where(cnt>=len(G[g])//2,tot/np.maximum(cnt,1),np.nan); zz=np.minimum((Zb-np.nanmean(Zb,1,keepdims=True))/np.nanstd(Zb,1,keepdims=True),(Zb-np.nanmean(Zb,0,keepdims=True))/np.nanstd(Zb,0,keepdims=True))
        sc=np.diag(zz).copy(); idx0=np.nonzero(~np.isnan(sc))[0]
        def stat(idx):
            n25=[]
            for s in range(20):
                pm=idx[np.random.default_rng(s).permutation(len(idx))]; v=zz[idx,pm]; n25.append(int((v[(idx!=pm)&~np.isnan(v)]>=2.5).sum()))
            n25=np.array(n25); r25=int((sc[idx]>=2.5).sum()); z=(r25-n25.mean())/max(n25.std(ddof=1),1e-9); return r25,n25,z,bool(r25>n25.max() and z>5)
        r25,n25,z,det=stat(idx0); hits=[i for i in idx0 if sc[i]>=2.5]; loo=[stat(idx0[idx0!=i]) for i in hits]; zs=[x[2] for x in loo]; ds=[x[3] for x in loo]
        out.append(dict(kind=kind,group=g,witnesses='+'.join(ws),meanings=len(idx0),real=r25,shuffled_counts=' '.join(map(str,n25)),shuffled_mean=float(n25.mean()),shuffled_sd=float(n25.std(ddof=1)),z=float(z),detected=det,loo_z_min=float(min(zs)) if zs else float('nan'),loo_z_max=float(max(zs)) if zs else float('nan'),loo_still_detected=f"{sum(ds)} of {len(ds)}",hit_scores=' '.join(f"{nm.get(ms[i],'?')}:{sc[i]:.3f}" for i in sorted(hits,key=lambda i:-sc[i])))); print(out[-1],flush=True)
    o=pd.DataFrame(out); o['robust']=[d and x.split(' of ')[0]==x.split(' of ')[1] and x!='0 of 0' for d,x in zip(o.detected,o.loo_still_detected)]; o.to_csv(_out+'_family_loo2.csv',index=False); print(o[['kind','group','witnesses','real','z','detected','loo_z_min','loo_still_detected','robust']].round(3).to_string(index=False))
    q1=int(o[o.kind=='case'].robust.sum()); q2=int(o[o.kind=='control'].robust.sum()); print(f"Q1 cases detected by the leave-one-out rule {q1} of 2 (needed 2) | Q2 controls {q2} of 10 (needed 0); by the plain rule {int(o[o.kind=='control'].detected.sum())} |",'GOAL MET' if q1==2 and q2==0 else 'GOAL MISSED'); print('DONE')
