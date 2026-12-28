"""Confirmation on languages never used before: the Intercontinental Dictionary Series (lexibank/ids), whole vocabularies, nothing filtered.
Method, sound table, link model and decision level (8.1) are frozen from the World Loanword Database; the donor of each sphere is left out of the learning.
Groups were written down before running.   python run_confirm.py <ids cldf folder> <out prefix>"""
import os,sys,itertools,collections,re; os.environ['OMP_NUM_THREADS']='1'
IDS,OUT=sys.argv[1],sys.argv[2]; sys.argv=['x']
import numpy as np,pandas as pd,multiprocessing as mp
import run_shared2 as R2, shared2 as S2, known as K
LEVEL=8.1
SPAN={'Aymara':'Aymaran','Guaraní':'Tupian','Cayapa':'Barbacoan','Embera':'Chocoan','Shipibo-Conibo':'Panoan','Goajiro':'Arawakan','Páez':'Paezan','Muisca':'Chibchan','Seri':'Seri','Chipaya':'Uru-Chipaya','Toba':'Guaicuruan','Yagua':'Peba-Yaguan','Cofán':'Cofan','Siona':'Tucanoan','Tacana':'Tacanan','Tehuelche':'Chon','Movima':'Movima','Trinitario':'Arawakan','Aguaruna':'Jivaroan','Mosetén':'Mosetenan','Cayuvava':'Cayuvava','Itonama':'Itonama','Yaruro':'Yaruro','Trumai':'Trumai'}
RUSS={'Komi':'Uralic','Udmurt':'Uralic','Mari':'Uralic','Erzya Mordvin':'Uralic','Khanty':'Uralic','Nenets':'Uralic','Selkup':'Uralic','Kumyk':'Turkic','Nogai':'Turkic','Azerbaijani':'Turkic','Lezgian':'Nakh-Daghestanian','Chechen':'Nakh-Daghestanian','Ingush':'Nakh-Daghestanian','Dargwa':'Nakh-Daghestanian','Lak':'Nakh-Daghestanian','Avar':'Nakh-Daghestanian','Udi':'Nakh-Daghestanian','Tsez (Mokok dialect)':'Nakh-Daghestanian'}
ARAB={'Hausa':'Afroasiatic','Persian':'Indo-European','Judeo-Tat':'Indo-European','Azerbaijani':'Turkic','Kumyk':'Turkic','Nogai':'Turkic','Avar':'Nakh-Daghestanian','Lak':'Nakh-Daghestanian','Lezgian':'Nakh-Daghestanian','Dargwa':'Nakh-Daghestanian'}
AWAY={'Bulang':'Austroasiatic','Wa':'Austroasiatic','Chut (Ruc variety)':'Austroasiatic','Sui':'Tai-Kadai','Mulam':'Tai-Kadai','Maonan':'Tai-Kadai','Dehong':'Tai-Kadai'}; OCEA={'Tongan':'Austronesian','Maori':'Austronesian','Rapa Nui':'Austronesian','Marquesan':'Austronesian','Rotuman':'Austronesian','Tuamotuan':'Austronesian'}
NAMER={'Tlingit':'Na-Dene','Nuu-chah-nulth':'Wakashan','Bella Coola':'Salishan','Karok':'Karok','Zuni':'Zuni','Northern Haida':'Haida','Tsimshian':'Tsimshianic'}; CAUC={k:v for k,v in RUSS.items() if v=='Nakh-Daghestanian'}
FAMI={**SPAN,**RUSS,**ARAB,**AWAY,**OCEA,**NAMER}
F=pd.read_csv(IDS+'forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); LN=pd.read_csv(IDS+'languages.csv',dtype=str).set_index('ID').Name; P=pd.read_csv(IDS+'parameters.csv',dtype=str).set_index('ID'); F['l']=F.Language_ID.map(LN); F['con']=F.Parameter_ID.map(P.Concepticon_ID); F['mean']=F.Parameter_ID.map(P.Name); F=F[F.l.isin(FAMI)&F.con.notna()]
CY=K.CYR
def clean(w):
    w=re.sub(r'\(.*?\)|\[.*?\]',' ',str(w)).split(',')[0].split('/')[0].split(';')[0].strip().lower(); w=''.join(CY.get(c,c) for c in w); return w.replace('sh','ʃ').replace('ch','ʧ').replace('kh','x').replace('ph','f').replace('th','t').replace('zh','ʒ').replace('č','ʧ').replace('š','ʃ').replace('ž','ʒ').replace('ñ','ɲ').replace('_','')
def lang(l):
    if l not in R2.LG:
        x=F[F.l==l].copy(); x['w']=x.Form.map(clean); x=x[x.w.str.len()>0].drop_duplicates(['w','con']); c=[S2.code(list(w)) for w in x.w]; ok=[i for i,q in enumerate(c) if len(q)>=2 and any(not S2.ISV[t] for t in q)]; M=np.zeros((len(ok),16),np.int64)
        for r,i in enumerate(ok): M[r,:len(c[i])]=c[i]
        R2.LG[l]=dict(P=M,L=np.array([len(c[i]) for i in ok]),c=[c[i] for i in ok],con=x.con.values[ok],kind=np.array(['native']*len(ok)),Form=x.w.values[ok],mean=x['mean'].values[ok])
    return R2.LG[l]
def sets(G,n,seed): S=[c for c in itertools.combinations(sorted(G),3) if len({FAMI[l] for l in c})==3]; r=np.random.default_rng(seed); return [S[i] for i in r.permutation(len(S))[:n]]
def far(n):
    r=np.random.default_rng(9); g=[sorted(SPAN),sorted(AWAY),sorted(OCEA),sorted(NAMER),sorted(CAUC)]; o=[]
    while len(o)<n:
        q=r.choice(5,3,replace=False); c=tuple(sorted(str(r.choice(g[i])) for i in q))
        if c not in o: o.append(c)
    return o
def study(a):
    tab,grp,ls,sd=a; R2.LEAVE=list(ls); ms=[np.ones(len(lang(l)['L']),bool) for l in ls]; pr=[R2.Pair(tab,x,y,mx,my,sd) for (x,mx),(y,my) in itertools.combinations(list(zip(ls,ms)),2)]; L=[R2.lr(tab,p.x,p.bor) for p in pr]; al=np.concatenate; B=al([p.bor for p in pr]); A=al(L); obs=R2.stat(A,B); nul=np.array([R2.stat(al([R2.lr(tab,*p.null[q]) for p in pr]),al([p.null[q][1] for p in pr])) for q in range(len(pr[0].null))])
    w=np.clip(np.exp(.7*(B-B.mean())),.2,4); g=R2.GRID[np.argmax([np.log1p(np.minimum(q*w,.6)*(np.exp(A)-1)).sum() for q in R2.GRID])]; rows=[]
    for p,q in zip(pr,L):
        pi=np.minimum(g*np.clip(np.exp(.7*(p.bor-B.mean())),.2,4),.6); po=pi*np.exp(q)/(1-pi+pi*np.exp(q))
        for (i,j),v in zip(p.links,po):
            if v>=.7: X,Y=lang(p.a),lang(p.b); u,t=p.ia[i],p.ib[j]; rows.append((grp,'+'.join(ls),p.a,X['Form'][u],p.b,Y['Form'][t],X['mean'][u],X['con'][u],float(v)))
    return dict(group=grp,langs='+'.join(ls),words=sum(len(m) for m in ms),stat=obs,z=(obs-nul.mean())/max(nul.std(),1.),links=len(rows)),rows
if __name__=='__main__':
    for d in ('Spanish','Russian','Arabic'): R2.TAB[d]=R2.train_table([x for x in R2.ALLD if x!=d])
    R2.rates()
    for d in ('Spanish','Russian','Arabic'): R2.LM[d]=R2.train_links(d,[x for x in R2.ALLD if x!=d]); R2.RAW.clear()
    J=[('Spanish','Spanish sphere',c,i) for i,c in enumerate(sets(SPAN,24,1))]+[('Russian','Russian sphere',c,i) for i,c in enumerate(sets(RUSS,20,2))]+[('Arabic','Arabic sphere',c,i) for i,c in enumerate(sets(ARAB,16,3))]+[('Spanish','far apart',c,i) for i,c in enumerate(far(60))]
    for l in {l for j in J for l in j[2]}: lang(l)
    print({l:len(lang(l)['L']) for l in sorted(FAMI) if l in R2.LG})
    with mp.get_context('fork').Pool(2) as p: o=p.map(study,J,chunksize=1)
    R=pd.DataFrame([x for x,_ in o]); R['found']=R.z>LEVEL; R.to_csv(OUT+'_sets.csv',index=False); pd.DataFrame([y for _,r in o for y in r],columns=['group','langs','a','word_a','b','word_b','meaning','con','prob']).to_csv(OUT+'_links.csv',index=False)
    print(R.groupby('group',sort=False).agg(sets=('z','size'),found=('found','sum'),zmin=('z','min'),zmed=('z','median'),zmax=('z','max'),links=('links','sum')).round(1).to_string()); print(R.sort_values('z').to_string())
