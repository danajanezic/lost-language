"""Early Sanskrit as a borrower, second version. FROZEN before running. Same rules, goals and questions as run_sanskrit.py, with two changes
made because that run shared too few meanings and used the classical language:
 1 Sanskrit is now the oldest layer: headwords of Turner's comparative dictionary that he marks as Vedic (Jambu tags containing "Vedic")
 2 dictionary glosses are matched to survey meanings over their first eight senses instead of three (all lists that come from glosses)
The first run's results were seen before this one was written.
python run_sanskrit2.py <ids cldf folder> <out prefix> <south asia data folder> <word table of run_southasia>"""
import sys; _w=sys.argv[4]
import run_southasia as RS
from run_southasia import T,Q,C,R2,R1,S2,SA,M,FA,ST,cd,ok,explain,thin
import csv,itertools,collections,numpy as np,pandas as pd,multiprocessing as mp
from paths import EXT
IE=['Avestan','Ancient Greek','Latin','Hittite','Gothic','Lithuanian','Old Church Slavonic','Old Irish','Tocharian A','Tocharian B','Armenian (Eastern variety)']
G=['Sanskrit','Proto-Dravidian','Burushaski','Santali','Sumerian','Akkadian','Elamite']; FA.update({'Proto-Dravidian':'Dravidian',**{l:'Indo-European' for l in IE}})
def links(ls):
    R2.LEAVE=[]; one=lambda l:np.ones(len(C.lang(l)['L']),bool); o=[]
    for p,po in Q.post([R2.Pair(M,x,y,one(x),one(y),7,0) for x,y in itertools.combinations(ls,2)])[0]:
        for (i,j),v in zip(p.links,po):
            if v>=.5: X,Y=C.lang(p.a),C.lang(p.b); i,j=p.ia[i],p.ib[j]; o.append((p.a,X['Form'][i],p.b,Y['Form'][j],X['mean'][i],float(v)))
    return o
if __name__=='__main__':
    _a=RS._a; out=_a[1]; Q.TAB=M; R2.TAB[M]=R2.train_table(T.MODEL[M]); R2.rates(); R2.LM[M]=R2.train_links(M,T.MODEL[M]); R2.RAW.clear(); f=R1.F[~R1.F.kind.isin(T.DROP)]; R2.RATE=f.assign(l=(f.kind!='native')*1.).groupby(['con','Language_ID']).l.mean().unstack(); R2.LG.clear()
    P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str); modern=set(P[P.Semantic_field.str.contains('Modern',na=False)].Concepticon_ID.dropna()); FA.update({l:'Indo-European' for l in ('Sanskrit','Persian','English','Portuguese')}); F=T.words(); C.F=F; assert set(IE+['Sanskrit'])<=set(F.l),set(IE)-set(F.l)
    K={'IE':collections.defaultdict(set)}
    for c,x in F[F.l.isin(IE)][['con','Form']].itertuples(index=False): K['IE'][c].add(x)
    def wide(Mg_,g_,gl):
        import re; gl=re.split(r'\bDED|<i>Voc',str(gl))[0]; o=[]
        for s_ in re.split(r'[;,/.]| or ',gl)[:8]:
            k=g_(s_)
            if k in Mg_: o+=sorted(Mg_[k],key=str)[:2]
        return list(dict.fromkeys(o))[:4]
    SA.concepts=wide
    W,_=SA.load(_a[2],modern); W=W[W.l.isin(['Sumerian','Akkadian','Elamite'])]; Mg,g=SA.glosses(); rows=[]; csv.field_size_limit(10**9)
    for r in csv.DictReader(open(_a[2]+'jambu/forms_full.csv',encoding='utf8')):
        if r['Language_ID']=='Indo-Aryan' and r['Gloss'] and 'Vedic' in r['Tags']: rows+=[('Sanskrit',c,n,SA.indological(r['Form'])) for c,n in SA.concepts(Mg,g,r['Gloss'])]
        if r['Language_ID']=='PDr' and r['Gloss'] and r['Status']!='rejected':
            rows+=[('Proto-Dravidian',c,n,SA.indological(r['Form'])) for c,n in SA.concepts(Mg,g,r['Gloss'])]
    old=pd.read_csv(_w); old=old[old.l.isin(['Burushaski','Santali'])&~(old.p_all<=.05)][['l','con','mean','Form']].astype(str)
    W=pd.concat([W,pd.DataFrame(rows,columns=['l','con','mean','Form']),old,F[F.l.isin(ST)][['l','con','mean','Form']]],ignore_index=True); W=W[~W.con.isin(modern)]; W['c']=[tuple(cd(x)) for x in W.Form]; W=W[[ok(c) for c in W.c]].drop_duplicates(['l','con','c']).reset_index(drop=True)
    p,_,src=explain(W,K,['IE']); W['p_ie']=p; W['ie_word']=src; s=W.l=='Sanskrit'; t=W.l.isin(ST); print('explained by Indo-European: Sanskrit',round((p[s]<=.05).mean(),3),'of',s.sum(),'; stand-ins',round((p[t]<=.05).mean(),3),'; Proto-Dravidian',round((p[W.l=='Proto-Dravidian']<=.05).mean(),3),flush=True)
    W[s].drop(columns='c').to_csv(out+'_sanskrit_words.csv',index=False); gone=(s&(p<=.05)).values; C.F=thin(W,gone)[['l','con','mean','Form']]; R2.LG.clear()
    for l in G+ST: C.lang(l)
    print({l:len(C.lang(l)['L']) for l in G},flush=True); need=sorted({tuple(sorted(q)) for q in itertools.combinations(G,2)}|{tuple(sorted((x,y))) for x in ST for y in G}); print(len(need),'pairs',flush=True); Z={}
    with mp.get_context('fork').Pool(2) as q:
        L=q.map(links,[G],chunksize=1)[0]
        for i,(k,z) in enumerate(zip(need,q.imap(T.pair,[(M,)+n for n in need],chunksize=8))): Z[k]=z
    d=pd.DataFrame(L,columns=['a','word_a','b','word_b','meaning','prob']); d.to_csv(out+'_links.csv',index=False); pd.DataFrame([k+(v,) for k,v in Z.items()],columns=['a','b','z']).to_csv(out+'_pairs.csv',index=False); z=lambda x,y:Z.get(tuple(sorted((x,y))),0.)
    def pv(x,oth): me=sum(z(x,y) for y in oth); st=np.array([sum(z(v,y) for y in oth) for v in ST]); return round(me,2),round((1+(st>=me).sum())/(1+len(st)),3),round(st.mean(),2),round(st.max(),2)
    print('GOAL 2  Sanskrit rest against Proto-Dravidian',pv('Sanskrit',['Proto-Dravidian']),' Proto-Dravidian against Sanskrit rest',pv('Proto-Dravidian',['Sanskrit']))
    print('QUESTION 3 whole group'); [print('  ',x,pv(x,[y for y in G if y!=x])) for x in G]
    print('QUESTION 4'); [print('  ',x,'against Sanskrit rest + Proto-Dravidian',pv(x,['Sanskrit','Proto-Dravidian'])) for x in ('Sumerian','Akkadian','Elamite','Burushaski','Santali')]
    print(' '.join(f'{x}~{y}:{z(x,y):.1f}' for x,y in itertools.combinations(G,2))); e=d[d.prob>=.7]; print(len(e),'links',e.groupby(['a','b']).size().to_dict())
    for (a,b),v in e.groupby(['a','b']): print(a,b,'; '.join(f'{r.word_a}~{r.word_b}={r.meaning}' for r in v.sort_values('prob',ascending=False).head(25).itertuples()))
