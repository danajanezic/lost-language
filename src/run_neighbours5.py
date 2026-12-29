"""A finer filter for the go-between. FROZEN before running. Everything as in run_neighbours4.py (Vedic-period lists, matched baseline), with one change:
a neighbour's word is removed as a modern Indo-Aryan loan only if it is explained by a modern Indo-Aryan word of the same meaning (p <= .05) AND is at least
as like that modern word as it is like any Old Indo-Aryan word of the same meaning (Sanskrit, Pali, Prakrit, Turner's headwords).
A word that is closer to the old form than to every modern form is kept: it may have come in before the modern shape arose, or by another road.
QUESTION for each non-Dravidian neighbour: does the Vedic unknown-origin list pass (above 8.1 in at least four of five draws), beat the matched inherited
baseline in at least four draws, while the baseline does not pass?
Known limit: "closer to the old form" can also happen by chance or through a learned loan from Sanskrit itself, so a yes is a list of words to examine.
python run_neighbours5.py <ids cldf folder> <out prefix> <south asia data folder> <word table of run_southasia>"""
import sys,re,json
import meaning as MN
import run_southasia as RS
from run_southasia import T,Q,C,R2,R1,S2,SA,M,FA,ST,cd,ok,explain,thin
import csv,itertools,collections,numpy as np,pandas as pd,multiprocessing as mp
from paths import EXT
IE=['Avestan','Ancient Greek','Latin','Hittite','Gothic','Lithuanian','Old Church Slavonic','Old Irish','Tocharian A','Tocharian B','Armenian (Eastern variety)']
REC=['Burushaski','Nihali','Santali','Kharia','Mundari','Korku','Tamil']; OIA=['OIA-Drav','OIA-other']+[f'OIA-root{i}' for i in range(5)]; G=OIA+REC; FA.update(SA.FAMILY); FA.update({f'OIA-root{i}':'Indo-European' for i in range(5)}); FA['ROOTPOOL']='Indo-European'
FIELDS=('plant','animal','artifact','food','body_part','person','substance','natural_object','location','act','attribute','state')
def field(name):
    h_=MN.head(name)
    if not h_ or h_ not in MN.IDX: return 'none'
    s=MN.IDX[h_][0]; seen=0
    while s and seen<25:
        if MN.NAME.get(s) in FIELDS: return MN.NAME[s]
        p=MN.HYP.get(s); s=p[0] if p else None; seen+=1
    return 'other'
WEST=['Sumerian','Akkadian']; FA.update({'OIA-Drav':'Indo-European','OIA-other':'Indo-European','Proto-Dravidian':'Dravidian','Tamil':'Dravidian','Sumerian':'Sumerian','Akkadian':'Semitic','Burushaski':'Burushaski',**{l:'Indo-European' for l in IE+['Sanskrit','Persian','English','Portuguese']}})
STOP={'kind','sort','type','name','thing','something','part','one','make','made','who','what','that','this','not','etc','esp','particular','certain','small','large','be','do'}
def wide(Mg,g,gl):
    gl=re.split(r'\bDED|<i>Voc',str(gl))[0]; o=[]
    for s in re.split(r'[;,/.]| or ',gl)[:8]:
        k=g(s)
        if k in Mg: o+=sorted(Mg[k],key=str)[:2]
        else:
            hs=[MN.head(k)]+([MN.single(x) for x in re.findall(r"[a-z]{3,}",k)] if len(k.split())<=3 else [])
            for h in dict.fromkeys(hs):
                if h and h in MN.IDX and h not in STOP: o.append(('w:'+MN.IDX[h][0],h))
    return list(dict.fromkeys(o))[:6]
def links(ls):
    R2.LEAVE=[]; one=lambda l:np.ones(len(C.lang(l)['L']),bool); o=[]
    for p,po in Q.post([R2.Pair(M,x,y,one(x),one(y),7,0) for x,y in itertools.combinations(ls,2) if FA[x]!=FA[y] and (x in WEST)!=(y in WEST)])[0]:
        for (i,j),v in zip(p.links,po): X,Y=C.lang(p.a),C.lang(p.b); i,j=p.ia[i],p.ib[j]; o.append((p.a,X['Form'][i],p.b,Y['Form'][j],X['mean'][i],float(v),X['con'][i]))
    return o
if __name__=='__main__':
    _a=RS._a; out=_a[1]; Q.TAB=M; R2.TAB[M]=R2.train_table(T.MODEL[M]); R2.rates(); R2.LM[M]=R2.train_links(M,T.MODEL[M]); R2.RAW.clear(); f=R1.F[~R1.F.kind.isin(T.DROP)]; R2.RATE=f.assign(l=(f.kind!='native')*1.).groupby(['con','Language_ID']).l.mean().unstack(); R2.LG.clear()
    P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str); modern=set(P[P.Semantic_field.str.contains('Modern',na=False)].Concepticon_ID.dropna()); F=T.words(); C.F=F; SA.concepts=wide
    W,K=SA.load(_a[2],modern); W=W[W.l.isin(REC)]; K['IE']=collections.defaultdict(set)
    for c,x in F[F.l.isin(IE)][['con','Form']].itertuples(index=False): K['IE'][c].add(x)
    Mg,g=SA.glosses(); rows=[]; csv.field_size_limit(10**9)
    for r in csv.DictReader(open(_a[2]+'jambu/forms_full.csv',encoding='utf8')):
        if not r['Gloss'] or r['Status']=='rejected': continue
        if r['Language_ID']=='Indo-Aryan':
            b_=re.search(r'\[(.*?)\]',re.sub('<.*?>','',r['Etymology']),flags=re.S); b_=b_.group(1) if b_ else ''
            k_='OIA-Drav' if re.search(r'←\s*Drav|Dravid',b_) else 'OIA-other' if re.search(r'\bMu\.|Munda|non-?Aryan|non-?Indo|unknown origin|foreign',b_) and '√' not in b_ else None
            if not k_ and '√' in b_: k_='ROOTPOOL'
            if k_ in ('OIA-other','ROOTPOOL') and 'Vedic' not in r['Tags']: k_=None
            if k_: rows+=[(k_,c,n,SA.indological(r['Form'])) for c,n in wide(Mg,g,r['Gloss'])]
        if r['Language_ID']=='Tamil': rows+=[('Tamil',c,n,SA.indological(r['Form'])) for c,n in wide(Mg,g,r['Gloss'])]
        if r['Language_ID']=='PDr': rows+=[('Proto-Dravidian',c,n,SA.indological(r['Form'])) for c,n in wide(Mg,g,r['Gloss'])]
    rows+=[('Sumerian',c,n,SA.indological(x['cf'])) for x in json.load(open(EXT+'epsd2_src.json')) if ' ' not in x['cf'] and int(x['freq'] or 0)>=2 for c,n in wide(Mg,g,x['gw'])]
    W=pd.concat([W,pd.DataFrame(rows,columns=['l','con','mean','Form'])],ignore_index=True); W=W[~W.con.isin(modern)]; W['c']=[tuple(cd(x)) for x in W.Form]; W=W[[ok(c) for c in W.c]].drop_duplicates(['l','con','c']).reset_index(drop=True)
    pi,_,_=explain(W,K,['IE']); pa,_,_=explain(W,K,RS.ALL); gone=pd.Series(False,index=W.index); 
    W['fld']=[field(x) for x in W['mean']]; oth=W[W.l=='OIA-other'].drop_duplicates(['c','con']); pool=W[W.l=='ROOTPOOL'].drop_duplicates(['c','con']); W=W[W.l!='ROOTPOOL']; rs=np.random.default_rng(5); want=oth.fld.value_counts().sort_index(); smp=[]
    for i in range(5):
        part=[pool[pool.fld==f].iloc[rs.permutation((pool.fld==f).sum())[:n]] for f,n in want.items()]; x=pd.concat(part).assign(l=f'OIA-root{i}'); smp.append(x)
    print('fields of the unknown-origin words',want.to_dict(),'| baseline sample sizes',[len(x) for x in smp],'of',len(oth),flush=True); W=pd.concat([W]+smp,ignore_index=True); pm,_,_=explain(W,K,['Indo-Aryan']); tb=R2.TAB[M]
    def best(srcs):
        D_=collections.defaultdict(list)
        for s_ in srcs:
            for c_,fs in sorted(K[s_].items()):
                for f_ in sorted(fs):
                    q_=tuple(cd(f_))
                    if ok(q_): D_[c_].append(np.array(q_))
        return np.array([max((S2.score(np.array(c_),y_,*tb,.6) for y_ in D_.get(k_,())),default=-99.) for c_,k_ in zip(W.c,W.con)])
    nb=W.l.isin([x for x in REC if x!='Tamil']).values; smod=np.where(nb&(pm<=.05),1.,0.); bm=best(['Indo-Aryan']); bo=best(['Old Indo-Aryan'])
    gone=pd.Series(nb&(pm<=.05)&(bm>=bo),index=W.index); kept=nb&(pm<=.05)&(bm<bo); print('kept although like a modern word, because closer to an old form:',{l:int(kept[(W.l==l).values].sum()) for l in REC},flush=True); print('neighbour words removed as modern Indo-Aryan:',{l:round(float(gone[W.l==l].mean()),3) for l in REC},flush=True)
    rr=np.random.default_rng(2); Wk=W[~gone.values]; base=Wk.iloc[rr.permutation(len(Wk))].groupby(['l','con']).head(6)[['l','con','mean','Form']]
    nf=base.assign(f=base.l.map(FA)).groupby('con').f.nunique(); base=base[base.con.isin(nf[nf>=2].index)]; print(base.groupby('l').agg(words=('con','size'),meanings=('con','nunique')).to_string(),flush=True)
    PR=[(a,b) for a in OIA for b in REC]; PD={dd:[(a,b) for a,b in PR if not a.startswith('OIA-root') or a==f'OIA-root{dd}'] for dd in range(5)}; sh=lambda x,y:len(set(base.con[base.l==x])&set(base.con[base.l==y])); print('shared meanings',{f'{x}~{y}':sh(x,y) for x,y in PR if x in OIA},flush=True)
    r=np.random.default_rng(31); cons=sorted(set(base.con)); add=[base]; need=[]
    for d in range(5):
        keep=set(r.choice(cons,int(.8*len(cons)),replace=False)); x=base[base.con.isin(keep)]; add.append(x.assign(l=x.l+f'@{d}')); need+=[(M,)+tuple(sorted((a+f'@{d}',b+f'@{d}'))) for a,b in PD[d]]
        for l in G: FA[l+f'@{d}']=FA[l]
    C.F=pd.concat(add,ignore_index=True); R2.LG.clear()
    for l in sorted(set(C.F.l)): C.lang(l)
    def lk(pair):
        R2.LEAVE=[]; one=lambda l:np.ones(len(C.lang(l)['L']),bool); o=[]
        for p,po in Q.post([R2.Pair(M,pair[0],pair[1],one(pair[0]),one(pair[1]),7,0)])[0]:
            for (i,j),v in zip(p.links,po): X,Y=C.lang(p.a),C.lang(p.b); o.append((p.a,X['Form'][p.ia[i]],p.b,Y['Form'][p.ib[j]],X['mean'][p.ia[i]],float(v)))
        return o
    with mp.get_context('fork').Pool(2) as q: Z=dict(zip(need,q.imap(T.pair,need,chunksize=4))); L=[x for v in q.map(lk,[p for p in PR if p[0]=='OIA-other'],chunksize=1) for x in v]
    zz=lambda a,b,dd:Z[(M,)+tuple(sorted((a+f'@{dd}',b+f'@{dd}')))]; rows=[]
    for b_ in REC:
        o=[zz('OIA-other',b_,dd) for dd in range(5)]; k=[zz(f'OIA-root{dd}',b_,dd) for dd in range(5)]; dv=[zz('OIA-Drav',b_,dd) for dd in range(5)]
        rows.append(dict(neighbour=b_,unknown=round(float(np.median(o)),1),matched_inherited=round(float(np.median(k)),1),dravidian=round(float(np.median(dv)),1),unknown_passes=int(sum(x>8.1 for x in o)),inherited_passes=int(sum(x>8.1 for x in k)),unknown_beats_inherited=int(sum(x>y for x,y in zip(o,k))),each_unknown=' '.join(f'{x:.1f}' for x in o),each_inherited=' '.join(f'{x:.1f}' for x in k)))
    R=pd.DataFrame(rows); R.to_csv(out+'_pairs.csv',index=False); print(R.to_string())
    d=pd.DataFrame(L,columns=['a','word_a','b','word_b','meaning','prob']).sort_values('prob',ascending=False)
    for (a,b),v in d.groupby(['a','b'],sort=False): print(a,b,'links at .5 or more:',int((v.prob>=.5).sum()),'|','; '.join(f'{x.word_a}~{x.word_b}={x.meaning} {x.prob:.2f}' for x in v.head(14).itertuples()))
