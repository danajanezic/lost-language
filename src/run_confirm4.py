"""Third confirmation, after issue #2. FROZEN before running (all set on the World Loanword Database):
 * one model for everything, learned from English, French and Chinese loans only (Spanish, Russian and Arabic all left out at once)
 * three languages: pooled level 8.1 as before; 'every language supported' = each language's own evidence above 14.7 (dev_support.py)
 * four or more languages: pooled level 9.7 (dev_many.py)
 * ranking words of an unused language: evidence added over all comparison languages (rho .1 to .6) + 1.6 x borrowability of the meaning
GOALS, written before running. Eligible = every language has at least 10 words like the donor's (dictionary count, made first).
 1 eligible new sets of three: all three languages supported in 80 percent or more
 2 false reports of a source shared by all three: 10 percent or fewer, both in far-apart sets and in sets of two sharing languages plus an outsider
 3 links right: 75 percent or more (judged on a random sample)
 4 top 20 for unused eligible languages: 15 or more loans from the hidden donor on average, and more than meaning alone gives
 5 eight languages with few loans each (5 to 25 donor-like words): source found in 80 percent or more; eight far-apart languages: 10 percent or fewer
python run_confirm4.py <ids cldf folder> <out prefix>"""
import os,sys,itertools,collections; os.environ['OMP_NUM_THREADS']='1'
_ids,_out=sys.argv[1],sys.argv[2]; sys.argv=['x',_ids,_out]
import numpy as np,pandas as pd,multiprocessing as mp
import run_confirm as C, run_shared2 as R2, support as SU, known as K
TAB='free'; TRAIN=['English','French','Chinese']; NP=60; L3,LS,L8=8.1,14.7,9.7
S2={'Colorado':'Barbacoan','Epena':'Chocoan','Ignaciano':'Arawakan','Mocoví':'Guaicuruan','Pilagá':'Guaicuruan','Lengua':'Mascoyan','Sanapaná (Enlhet dialect)':'Mascoyan','Chorote':'Matacoan','Maca':'Matacoan','Nivaclé':'Matacoan','Cashibo':'Panoan','Catuquina':'Panoan','Chácobo':'Panoan','Yaminahua':'Panoan','Cavineña':'Tacanan','Ese Ejja':'Tacanan','Araona':'Tacanan','Tuyuca':'Tucanoan','Chiriguano':'Tupian','Sirionó':'Tupian','Aché':'Tupian','Ayoreo':'Zamucoan','Puinave':'Puinave','Kunza':'Kunza','Qawasqar':'Kawesqar','Selknam':'Chon','Barí':'Chibchan',"De'kwana":'Cariban','Panare':'Cariban','Nahuatl (Sierra de Zacapoaxtla variety)':'Uto-Aztecan','Chatino (Zacatepec variety)':'Oto-Manguean','Waorani':'Waorani','Gününa Küne':'Puelche','Yagán':'Yamana'}
ND='Andi,Botlikh,Tindi,Karata,Akhvakh (Northern dialect),Chamalal,Bagvalal,Godoberi,Hinuq,Hunzib,Khwarshi (Khwarshi dialect),Tsova-Tush,Rutul,Tsakhur,Tabasaran (Southern dialect),Aghul,Kryz,Budukh,Khinalug'.split(','); RU2={**{l:'Nakh-Daghestanian' for l in ND},'Mansi':'Uralic','Northern Saami':'Uralic','Azerbaijani (Terekeme dialect)':'Turkic','Kumyk (Karabudakhkent dialect)':'Turkic'}
PT={'Kaingáng':'Je','Karajá':'Karaja','Mundurukú':'Tupian','Macushi':'Cariban','Wapishana':'Arawakan','Yanomámi':'Yanomamic','Pacaas Novos':'Chapacuran','Tuyuca':'Tucanoan'}
SEA={'Nyakur':'Austroasiatic','Mlabri':'Austroasiatic','Mang Ch':'Austroasiatic','Phong':'Austroasiatic','Lakkia':'Tai-Kadai','Qau Kelao':'Tai-Kadai','Hlai (Baoting variety)':'Tai-Kadai','Southern Kam':'Tai-Kadai'}
FAMI=C.FAMI; FAMI.update({**S2,**RU2,**PT,**SEA})
def reload_forms():
    F=pd.read_csv(_ids+'forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); F['l']=F.Language_ID.map(C.LN); F['con']=F.Parameter_ID.map(C.P.Concepticon_ID); F['mean']=F.Parameter_ID.map(C.P.Name); C.F=F[F.l.isin(FAMI)&F.con.notna()]
def pick(G,k,n,seed,ok=lambda c:True):
    r=np.random.default_rng(seed); o=[]; g=sorted(G); fam=collections.defaultdict(list)
    for l in g: fam[G[l]].append(l)
    for _ in range(20000):
        if len(o)==n: break
        f=r.permutation(sorted(fam))[:k]
        if len(f)<k: break
        c=tuple(sorted(str(r.choice(fam[x])) for x in f))
        if c not in o and ok(c): o.append(c)
    return o
def test(a):
    part,sph,ls,sd=a; R2.LEAVE=list(ls); one=lambda l:np.ones(len(C.lang(l)['L']),bool); pr=[R2.Pair(TAB,x,y,one(x),one(y),sd,NP) for x,y in itertools.combinations(ls,2) if FAMI[x]!=FAMI[y]]; z,zp,zl=SU.evidence(TAB,pr,NP); rows=[]
    P,g=post(pr)
    for p,po in P:
        for (i,j),v in zip(p.links,po):
            if v>=.7: X,Y=C.lang(p.a),C.lang(p.b); rows.append((part,sph,'+'.join(ls),p.a,X['Form'][p.ia[i]],p.b,Y['Form'][p.ib[j]],X['mean'][p.ia[i]],X['con'][p.ia[i]],float(v)))
    R2.RAW.clear(); return dict(part=part,sphere=sph,langs='+'.join(ls),k=len(ls),z=z,weakest_language=min(zl.values()),pairs=' '.join(f'{v:.1f}' for v in zp.values()),links=len(rows)),rows
def post(pr):
    if not pr: return [],0.      # all comparison languages from one family: no pairs to compare (fixed after a first run crashed here; nothing else changed)
    L=[R2.lr(TAB,p.x,p.bor) for p in pr]; al=np.concatenate; B=al([p.bor for p in pr]); A=al(L); w=np.clip(np.exp(.7*(B-B.mean())),.2,4); g=R2.GRID[np.argmax([np.log1p(np.minimum(q*w,.6)*(np.exp(A)-1)).sum() for q in R2.GRID])]; o=[]
    for p,q in zip(pr,L): pi=np.minimum(g*np.clip(np.exp(.7*(p.bor-B.mean())),.2,4),.6); o.append((p,pi*np.exp(q)/(1-pi+pi*np.exp(q))))
    return o,g
def rank(a):
    sph,h,ls,sd=a; one=lambda l:np.ones(len(C.lang(l)['L']),bool); R2.LEAVE=list(ls); Q=collections.defaultdict(float)
    for p,po in post([R2.Pair(TAB,x,y,one(x),one(y),sd,0) for x,y in itertools.combinations(ls,2) if FAMI[x]!=FAMI[y]])[0]:
        for (i,j),v in zip(p.links,po):
            for x in ((p.a,int(p.ia[i])),(p.b,int(p.ib[j]))): Q[x]=max(Q[x],v)
    R2.LEAVE=list(ls)+[h]; X=C.lang(h); s=np.zeros(len(X['L']))
    for l in ls:
        p=R2.Pair(TAB,h,l,one(h),one(l),sd,0); v=R2.lr(TAB,p.x,p.bor); r=.1+.5*np.array([Q[l,int(p.ib[j])] for _,j in p.links]); e=np.log(1-r+r*np.exp(v)); b=np.full(len(s),-np.inf)
        np.maximum.at(b,p.links[:,0],e); s+=np.where(np.isfinite(b),b,0)
    bo=R2.rate(X['con'],R2.LEAVE); t=np.random.default_rng(sd).random(len(s))*1e-6; R2.RAW.clear(); o=[]
    for how,v in (('method',s+1.6*bo+t),('meaning alone',bo+t)):
        for k,i in enumerate(np.argsort(-v)[:20]): o.append((sph,h,'+'.join(ls),how,k+1,X['Form'][i],X['mean'][i].replace('the ',''),float(v[i])))
    return o
def counts(DC,G,d): 
    o={}
    for l in sorted(G): g=C.lang(l); m=K.match([[w] for w in g['Form']],g['con'],DC.get(d),nrand=40); o[l]=int(((np.nan_to_num(m[:,0])>=.75)&(np.nan_to_num(m[:,1])>=.97)).sum())
    return o
if __name__=='__main__':
    R2.TAB[TAB]=R2.train_table(TRAIN); R2.rates(); R2.LM[TAB]=R2.train_links(TAB,TRAIN); R2.RAW.clear(); R2.LG.clear(); reload_forms()      # LG.clear: Hausa must come from the new database
    DC=K.Dictionaries(_ids); cS=counts(DC,{**C.SPAN,**S2},'Spanish'); cR=counts(DC,{**C.RUSS,**RU2},'Russian'); cP=counts(DC,PT,'Portuguese'); print('like Spanish',{l:cS[l] for l in S2}); print('like Russian',{l:cR[l] for l in RU2}); print('like Portuguese',cP,flush=True)
    J=[('old','Spanish',c,i) for i,c in enumerate(C.sets(C.SPAN,24,1))]+[('old','Russian',c,i) for i,c in enumerate(C.sets(C.RUSS,20,2))]+[('old','Arabic',c,i) for i,c in enumerate(C.sets(C.ARAB,16,3))]+[('old','far apart',c,i) for i,c in enumerate(C.far(60))]
    J+=[('new','Spanish',c,i) for i,c in enumerate(pick(S2,3,30,11))]+[('new','Russian',c,i) for i,c in enumerate(pick(RU2,3,20,12))]; r=np.random.default_rng(13); ar=[S2,SEA,C.OCEA,C.NAMER,{l:'x' for l in ND}]; seen=set()
    while len(seen)<40: seen.add(tuple(sorted(str(r.choice(sorted(ar[q]))) for q in r.choice(5,3,replace=False))))
    J+=[('new','far apart',c,i) for i,c in enumerate(sorted(seen))]; eS={l:f for l,f in S2.items() if cS[l]>=10}; eR={l:f for l,f in RU2.items() if cR[l]>=10}
    J+=[('new','two plus outsider',tuple(sorted(c+(str(r.choice(sorted(SEA))),))),i) for i,c in enumerate(pick(eS,2,20,14)+pick(eR,2,20,15))]
    low={l:f for l,f in {**C.SPAN,**S2}.items() if 5<=cS[l]<=25}; J+=[('eight','few loans',c,i) for i,c in enumerate(pick(low,8,12,16))]; J+=[('eight','Brazil',tuple(sorted(PT)),0)]
    for q in range(12): J.append(('eight','far apart',tuple(sorted({str(r.choice([l for l in sorted(SEA) if SEA[l]==f])) for f in ('Austroasiatic','Tai-Kadai')}|{str(r.choice(sorted(C.OCEA))),str(r.choice(ND)),str(r.choice(sorted(S2)))}|{str(x) for x in r.choice(sorted(C.NAMER),3,replace=False)})),q))
    V=[]
    for sph,new,old,n in (('Spanish',S2,{},8),('Russian',RU2,C.RUSS,8)):
        al={**old,**new}
        for q,h in enumerate(sorted(new)): f=[l for l in sorted(al) if al[l]!=new[h]]; s=np.random.default_rng([q,909]); V.append((sph,h,tuple(sorted(f[i] for i in s.permutation(len(f))[:n])),q))
    for l in {l for j in J for l in j[2]}|{l for v in V for l in v[2]+(v[1],)}: C.lang(l)
    print(len(J),'sets',len(V),'rankings',flush=True)
    with mp.get_context('fork').Pool(2) as p:
        o=[]
        for v in p.imap(rank,V): o.append(v)
        T=pd.DataFrame([x for v in o for x in v],columns=['sphere','held_out','langs','how','rank','word','meaning','score']); T['donor_like']=[(cS if s=='Spanish' else cR)[h] for s,h in zip(T.sphere,T.held_out)]; T.to_csv(_out+'_top20.csv',index=False)
        o=[]
        for q,v in enumerate(p.imap(test,J)):
            o.append(v)
            if q%10==9: pd.DataFrame([x for x,_ in o]).to_csv(_out+'_partial.csv',index=False)
    R=pd.DataFrame([x for x,_ in o]); cnt={'Spanish':cS,'Russian':cR,'few loans':cS}; R['least_donor_like']=[min(cnt[s].get(l,0) for l in ls.split('+')) if s in cnt else -1 for s,ls in zip(R.sphere,R.langs)]; R['found_pooled']=R.z>np.where(R.k>3,L8,L3); R['found_all']=R.found_pooled&(R.weakest_language>LS); R.to_csv(_out+'_sets.csv',index=False)
    pd.DataFrame([y for _,q in o for y in q],columns=['part','sphere','langs','a','word_a','b','word_b','meaning','con','prob']).to_csv(_out+'_links.csv',index=False)
    print(R.groupby(['part','sphere'],sort=False).agg(sets=('z','size'),pooled=('found_pooled','sum'),every=('found_all','sum'),zmed=('z','median'),weak=('weakest_language','median')).round(1).to_string()); e=R[(R.part=='new')&R.sphere.isin(['Spanish','Russian'])&(R.least_donor_like>=10)]; print('eligible',e.groupby('sphere')[['found_pooled','found_all']].agg(['sum','size']).to_string())
