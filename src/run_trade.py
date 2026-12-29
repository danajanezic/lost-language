"""South Asia and Mesopotamia with trade goods included. FROZEN before running. Pair score and model of run_standins.py.
Why: earlier runs matched dictionary glosses only to the 1,300 meanings of the survey, which has no "sesame", "ivory" or "carnelian". Now any short gloss
(one or two words) that is not a survey meaning becomes a meaning of its own, so words for goods can be compared.
Lists: Vedic words of Turner's dictionary minus those explained by other old Indo-European languages; Proto-Dravidian; Burushaski minus words explained by known
sources; Sumerian (ePSD2, single words attested twice or more); Akkadian (Oracc glossaries). At most two different words per meaning.
No far-away stand-ins have such glosses, so the test is: evidence of a pair against shuffled meanings must pass 8.1 (the level fixed in section 9)
in at least four of five draws that each keep a random 80 percent of the meanings.
GOALS (known contact must be seen)  1 Sumerian with Akkadian passes   2 Vedic rest with Proto-Dravidian passes
QUESTION does any of the six pairs between Mesopotamia (Sumerian, Akkadian) and South Asia (Vedic rest, Proto-Dravidian, Burushaski) pass?
Also listed, as candidates for specialists and not as results: the most likely word links between the two sides, and whatever is linked for
sesame, ivory, elephant, peacock, cotton, carnelian and lapis lazuli, which scholars have discussed as possible Indus words.
python run_trade.py <ids cldf folder> <out prefix> <south asia data folder> <word table of run_southasia>"""
import sys,re,json
import run_southasia as RS
from run_southasia import T,Q,C,R2,R1,S2,SA,M,FA,ST,cd,ok,explain,thin
import csv,itertools,collections,numpy as np,pandas as pd,multiprocessing as mp
from paths import EXT
IE=['Avestan','Ancient Greek','Latin','Hittite','Gothic','Lithuanian','Old Church Slavonic','Old Irish','Tocharian A','Tocharian B','Armenian (Eastern variety)']
G=['Sanskrit','Proto-Dravidian','Burushaski','Sumerian','Akkadian']; WEST=['Sumerian','Akkadian']; FA.update({'Proto-Dravidian':'Dravidian','Sumerian':'Sumerian','Akkadian':'Semitic','Burushaski':'Burushaski',**{l:'Indo-European' for l in IE+['Sanskrit','Persian','English','Portuguese']}})
STOP={'kind','sort','type','name','thing','something','part','one','make','made','who','what','that','this','not','etc','esp','particular','certain','small','large','be','do'}
def wide(Mg,g,gl):
    gl=re.split(r'\bDED|<i>Voc',str(gl))[0]; o=[]
    for s in re.split(r'[;,/.]| or ',gl)[:8]:
        k=g(s)
        if k in Mg: o+=sorted(Mg[k],key=str)[:2]
        elif re.fullmatch(r'[a-z]{3,}( [a-z]{3,})?',k) and len(k)<=20 and not set(k.split())&STOP: o.append(('g:'+k,k))
    return list(dict.fromkeys(o))[:4]
def links(ls):
    R2.LEAVE=[]; one=lambda l:np.ones(len(C.lang(l)['L']),bool); o=[]
    for p,po in Q.post([R2.Pair(M,x,y,one(x),one(y),7,0) for x,y in itertools.combinations(ls,2)])[0]:
        for (i,j),v in zip(p.links,po): X,Y=C.lang(p.a),C.lang(p.b); i,j=p.ia[i],p.ib[j]; o.append((p.a,X['Form'][i],p.b,Y['Form'][j],X['mean'][i],float(v)))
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
        if r['Language_ID']=='PDr': rows+=[('Proto-Dravidian',c,n,SA.indological(r['Form'])) for c,n in wide(Mg,g,r['Gloss'])]
    rows+=[('Sumerian',c,n,SA.indological(x['cf'])) for x in json.load(open(EXT+'epsd2_src.json')) if ' ' not in x['cf'] and int(x['freq'] or 0)>=2 for c,n in wide(Mg,g,x['gw'])]
    W=pd.concat([W,pd.DataFrame(rows,columns=['l','con','mean','Form'])],ignore_index=True); W=W[~W.con.isin(modern)]; W['c']=[tuple(cd(x)) for x in W.Form]; W=W[[ok(c) for c in W.c]].drop_duplicates(['l','con','c']).reset_index(drop=True)
    pi,_,_=explain(W,K,['IE']); pa,_,_=explain(W,K,RS.ALL); gone=((W.l=='Sanskrit')&(pi<=.05))|((W.l=='Burushaski')&(pa<=.05)); print('removed: Sanskrit',round(gone[W.l=='Sanskrit'].mean(),3),'Burushaski',round(gone[W.l=='Burushaski'].mean(),3),flush=True)
    base=thin(W,gone.values)[['l','con','mean','Form']]; n=base.groupby('l').agg(words=('con','size'),meanings=('con','nunique'),goods=('con',lambda v:v.str.startswith('g:').sum())); print(n.to_string())
    sh=lambda x,y:len(set(base.con[base.l==x])&set(base.con[base.l==y])); print('shared meanings',{f'{x[:4]}~{y[:4]}':sh(x,y) for x,y in itertools.combinations(G,2)},flush=True)
    r=np.random.default_rng(31); cons=sorted(set(base.con)); add=[base]; need=[]
    for d in range(5):
        keep=set(r.choice(cons,int(.8*len(cons)),replace=False)); x=base[base.con.isin(keep)]; add.append(x.assign(l=x.l+f'@{d}')); need+=[(M,)+tuple(sorted((a+f'@{d}',b+f'@{d}'))) for a,b in itertools.combinations(G,2)]
        for l in G: FA[l+f'@{d}']=FA[l]
    C.F=pd.concat(add,ignore_index=True); R2.LG.clear()
    for l in sorted(set(C.F.l)): C.lang(l)
    with mp.get_context('fork').Pool(2) as q: Z=dict(zip(need,q.imap(T.pair,need,chunksize=4))); L=q.map(links,[G],chunksize=1)[0]
    rows=[]
    for a,b in itertools.combinations(G,2): v=[Z[(M,)+tuple(sorted((a+f'@{d}',b+f'@{d}')))] for d in range(5)]; rows.append(dict(a=a,b=b,across=(a in WEST)!=(b in WEST),median=round(float(np.median(v)),2),draws_passed=int(sum(x>8.1 for x in v)),passed=sum(x>8.1 for x in v)>=4,each=' '.join(f'{x:.1f}' for x in v)))
    R=pd.DataFrame(rows); R.to_csv(out+'_pairs.csv',index=False); print(R.to_string())
    d=pd.DataFrame(L,columns=['a','word_a','b','word_b','meaning','prob']); d=d[d.a.isin(WEST)!=d.b.isin(WEST)].sort_values('prob',ascending=False); d.to_csv(out+'_candidates.csv',index=False)
    print('CANDIDATES across the two sides, most likely first:'); print('; '.join(f'{x.a[:4]} {x.word_a}~{x.b[:4]} {x.word_b}={x.meaning} {x.prob:.2f}' for x in d.head(40).itertuples()))
    print('DISCUSSED GOODS:'); k=d[d.meaning.str.contains('sesame|ivory|elephant|peacock|cotton|carnelian|lapis',case=False,na=False)]; print('; '.join(f'{x.a[:4]} {x.word_a}~{x.b[:4]} {x.word_b}={x.meaning} {x.prob:.2f}' for x in k.head(40).itertuples()) or 'no pair of words shares one of these meanings')
    for m_ in ('sesame','ivory','elephant','peacock','cotton','carnelian','lapis'): x=base[base['mean'].str.contains(m_,case=False,na=False)]; print(m_,'|','; '.join(f'{a[:4]}:{b}' for a,b in x[['l','Form']].itertuples(index=False)))
