"""Trade goods, fourth version: related meanings. FROZEN before running. As run_trade3.py, with two changes made after the sesame check failed:
 1 a short gloss gives a meaning for EVERY noun in it, not only its main noun, so "sesame oil" is filed under oil and under sesame
 2 spelling variants of a word are no longer dropped; up to six words per meaning are kept at random
GOALS 1 Sumerian with Akkadian passes   2 Akkadian ellu and a Tamil word el or en, "sesame", among the 20 most likely links across the two sides
QUESTION does any pair between Mesopotamia and South Asia pass (above 8.1 in at least four of five draws)?
The goal on Sanskrit and Dravidian is dropped: five runs could not see that contact, and that is reported as a limit instead.
The first start was stopped before any score was seen because it would have run for hours. For speed only, with goals unchanged: pairs inside South Asia
are not scored (no goal or question uses them), and each list keeps only words whose meaning also occurs on the other side (or, for Sumerian and Akkadian,
in each other), since other words cannot form a link.
python run_trade4.py <ids cldf folder> <out prefix> <south asia data folder> <word table of run_southasia>"""
import sys,re,json
import meaning as MN
import run_southasia as RS
from run_southasia import T,Q,C,R2,R1,S2,SA,M,FA,ST,cd,ok,explain,thin
import csv,itertools,collections,numpy as np,pandas as pd,multiprocessing as mp
from paths import EXT
IE=['Avestan','Ancient Greek','Latin','Hittite','Gothic','Lithuanian','Old Church Slavonic','Old Irish','Tocharian A','Tocharian B','Armenian (Eastern variety)']
G=['Sanskrit','Proto-Dravidian','Tamil','Burushaski','Sumerian','Akkadian']; WEST=['Sumerian','Akkadian']; FA.update({'Proto-Dravidian':'Dravidian','Tamil':'Dravidian','Sumerian':'Sumerian','Akkadian':'Semitic','Burushaski':'Burushaski',**{l:'Indo-European' for l in IE+['Sanskrit','Persian','English','Portuguese']}})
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
    W,K=SA.load(_a[2],modern); W=W[W.l.isin(['Akkadian','Burushaski'])]; K['IE']=collections.defaultdict(set)
    for c,x in F[F.l.isin(IE)][['con','Form']].itertuples(index=False): K['IE'][c].add(x)
    Mg,g=SA.glosses(); rows=[]; csv.field_size_limit(10**9)
    for r in csv.DictReader(open(_a[2]+'jambu/forms_full.csv',encoding='utf8')):
        if not r['Gloss'] or r['Status']=='rejected': continue
        if r['Language_ID']=='Indo-Aryan' and 'Vedic' in r['Tags']: rows+=[('Sanskrit',c,n,SA.indological(r['Form'])) for c,n in wide(Mg,g,r['Gloss'])]
        if r['Language_ID']=='Tamil': rows+=[('Tamil',c,n,SA.indological(r['Form'])) for c,n in wide(Mg,g,r['Gloss'])]
        if r['Language_ID']=='PDr': rows+=[('Proto-Dravidian',c,n,SA.indological(r['Form'])) for c,n in wide(Mg,g,r['Gloss'])]
    rows+=[('Sumerian',c,n,SA.indological(x['cf'])) for x in json.load(open(EXT+'epsd2_src.json')) if ' ' not in x['cf'] and int(x['freq'] or 0)>=2 for c,n in wide(Mg,g,x['gw'])]
    W=pd.concat([W,pd.DataFrame(rows,columns=['l','con','mean','Form'])],ignore_index=True); W=W[~W.con.isin(modern)]; W['c']=[tuple(cd(x)) for x in W.Form]; W=W[[ok(c) for c in W.c]].drop_duplicates(['l','con','c']).reset_index(drop=True)
    pi,_,_=explain(W,K,['IE']); pa,_,_=explain(W,K,RS.ALL); gone=((W.l=='Sanskrit')&(pi<=.05))|(W.l.isin(['Burushaski','Tamil'])&(pa<=.05)); print('removed: Sanskrit',round(gone[W.l=='Sanskrit'].mean(),3),'Burushaski',round(gone[W.l=='Burushaski'].mean(),3),flush=True)
    rr=np.random.default_rng(2); Wk=W[~gone.values]; base=Wk.iloc[rr.permutation(len(Wk))].groupby(['l','con']).head(6)[['l','con','mean','Form']]; cw=set(base.con[base.l.isin(WEST)]); ce=set(base.con[~base.l.isin(WEST)]); base=base[np.where(base.l.isin(WEST),base.con.isin(ce)|base.con.isin(set(base.con[base.l=='Sumerian'])&set(base.con[base.l=='Akkadian'])),base.con.isin(cw))]; n=base.groupby('l').agg(words=('con','size'),meanings=('con','nunique'),goods=('con',lambda v:v.str.startswith('w:').sum())); print(n.to_string())
    sh=lambda x,y:len(set(base.con[base.l==x])&set(base.con[base.l==y])); print('shared meanings',{f'{x[:4]}~{y[:4]}':sh(x,y) for x,y in itertools.combinations(G,2)},flush=True)
    r=np.random.default_rng(31); cons=sorted(set(base.con)); add=[base]; need=[]
    for d in range(5):
        keep=set(r.choice(cons,int(.8*len(cons)),replace=False)); x=base[base.con.isin(keep)]; add.append(x.assign(l=x.l+f'@{d}')); need+=[(M,)+tuple(sorted((a+f'@{d}',b+f'@{d}'))) for a,b in itertools.combinations(G,2) if FA[a]!=FA[b] and ((a in WEST)!=(b in WEST) or (a in WEST and b in WEST))]
        for l in G: FA[l+f'@{d}']=FA[l]
    C.F=pd.concat(add,ignore_index=True); R2.LG.clear()
    for l in sorted(set(C.F.l)): C.lang(l)
    with mp.get_context('fork').Pool(2) as q: Z=dict(zip(need,q.imap(T.pair,need,chunksize=4))); L=q.map(links,[G],chunksize=1)[0]
    rows=[]
    for a,b in [p for p in itertools.combinations(G,2) if FA[p[0]]!=FA[p[1]] and (p[0] in WEST or p[1] in WEST)]: v=[Z[(M,)+tuple(sorted((a+f'@{d}',b+f'@{d}')))] for d in range(5)]; rows.append(dict(a=a,b=b,across=(a in WEST)!=(b in WEST),median=round(float(np.median(v)),2),draws_passed=int(sum(x>8.1 for x in v)),passed=sum(x>8.1 for x in v)>=4,each=' '.join(f'{x:.1f}' for x in v)))
    R=pd.DataFrame(rows); R.to_csv(out+'_pairs.csv',index=False); print(R.to_string())
    d=pd.DataFrame(L,columns=['a','word_a','b','word_b','meaning','prob','con']); d=d[d.a.isin(WEST)!=d.b.isin(WEST)].sort_values('prob',ascending=False); d.to_csv(out+'_candidates.csv',index=False)
    print('CANDIDATES across the two sides, most likely first:'); print('; '.join(f'{x.a[:4]} {x.word_a}~{x.b[:4]} {x.word_b}={x.meaning} {x.prob:.2f}' for x in d.head(40).itertuples()))
    d=d.reset_index(drop=True); ses='w:'+MN.IDX['sesame'][0]; s=d[(d.con==ses)]; print('GOAL 3 sesame links and their rank among',len(d),'links:',[(x.a,x.word_a,x.b,x.word_b,round(x.prob,3),i+1) for i,x in s.iterrows()])
    gc={'w:'+MN.IDX[w][0] for w in ('sesame','ivory','elephant','peacock','cotton','carnelian','lapis_lazuli') if w in MN.IDX}; k=d[d.con.isin(gc)|d.meaning.str.contains('elephant|cotton',na=False)]; print('DISCUSSED GOODS:'); print('; '.join(f'{x.a[:4]} {x.word_a}~{x.b[:4]} {x.word_b}={x.meaning} {x.prob:.2f} rank {i+1}' for i,x in k.head(30).iterrows()) or 'none')
