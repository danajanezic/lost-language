"""How many shared loans would the South Asian lists need before the method sees them? FROZEN before running.
Lists and rules of run_sanskrit2.py. Four lists stand for possible borrowers from a lost language: the Sanskrit rest, Proto-Dravidian, Burushaski, Sumerian.
REAL loans are planted in them: Arabic loans that Swahili, Hausa, Kanuri and Tarifiyt Berber took, each in the shape its own language gave it
(World Loanword Database labels). Sanskrit gets the Swahili shapes, Proto-Dravidian the Hausa, Burushaski the Kanuri, Sumerian the Berber ones.
So the sound changes are those of real borrowing, not invented noise. Arabic is not in the learning.
For k = 0, 10, 20, 40, 80 meanings (drawn from meanings where at least three of the four have such a loan), 10 draws each: a planted word replaces
the list's own words for that meaning, only where that language really has the loan. A draw counts as FOUND if at least three of the four lists are
supported (at most one of 38 stand-ins fits the other three as well). Stand-in scores are taken from the unplanted lists.
GOALS  1 with nothing planted: not found
       2 with 80 meanings planted: found in at least 8 of 10 draws
QUESTION the smallest k found in at least 8 of 10 draws. If the method is this sensitive and still finds nothing real, fewer shared words than that survive in these lists.
python run_power.py <ids cldf folder> <out prefix> <south asia data folder> <word table of run_southasia>"""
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
    G4=['Sanskrit','Proto-Dravidian','Burushaski','Sumerian']; SRC=dict(zip(G4,['Swahili','Hausa','Kanuri','TarifiytBerber'])); import realdata as D
    Wd=pd.read_csv(EXT+'wold/forms.csv',dtype=str); B=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str); B=B[(B.Source_relation=='immediate')&B.Source_languoid.fillna('').str.contains('Arabic')]; Wd=Wd[Wd.ID.isin(B.Target_Form_ID)&Wd.Segments.notna()&Wd.Language_ID.isin(SRC.values())]; Wd['con']=Wd.Parameter_ID.map(P.set_index('ID').Concepticon_ID); Wd=Wd.dropna(subset=['con']); Wd['w']=[''.join(D.segs(s)) for s in Wd.Segments]
    A={l:Wd[Wd.Language_ID==l].drop_duplicates('con').set_index('con').w.to_dict() for l in SRC.values()}; base=C.F; have=set.intersection(*[set(base[base.l==l].con) for l in G4]); pool=sorted(c for c in set().union(*A.values()) if sum(c in a for a in A.values())>=3 and c not in modern); print('Arabic loans per language',{l:len(a) for l,a in A.items()},'meanings to draw from',len(pool),'of which all four lists have the meaning',len(set(pool)&have),flush=True)
    J=[(k,dr) for k in (0,10,20,40,80) for dr in range(10 if k else 1)]; add=[]; r=np.random.default_rng(77); names={}
    for k,dr in J:
        ch=set(r.choice(pool,k,replace=False)) if k else set()
        for l in G4:
            n=f'{l}#{k}.{dr}' if k else l; names[k,dr,l]=n
            if not k: continue
            x=base[base.l==l]; put=[c for c in sorted(ch) if c in A[SRC[l]]]; x=x[~x.con.isin(put)]; add.append(pd.concat([x,pd.DataFrame(dict(l=l,con=put,mean='planted',Form=[A[SRC[l]][c] for c in put]))]).assign(l=n)); FA[n]=FA[l]
    C.F=pd.concat([base]+add,ignore_index=True); R2.LG.clear(); need=sorted({tuple(sorted((names[k,dr,x],names[k,dr,y]))) for k,dr in J for x,y in itertools.combinations(G4,2)}|{tuple(sorted((s,y))) for s in ST for y in G4})
    for l in {l for n in need for l in n}: C.lang(l)
    print(len(need),'pairs',flush=True); Z={}
    with mp.get_context('fork').Pool(2) as q:
        for kk,zz in zip(need,q.imap(T.pair,[(M,)+n for n in need],chunksize=8)): Z[kk]=zz
    z=lambda x,y:Z.get(tuple(sorted((x,y))),0.); rows=[]
    for k,dr in J:
        pv={}
        for x in G4: o=[y for y in G4 if y!=x]; me=sum(z(names[k,dr,x],names[k,dr,y]) for y in o); pv[x]=(1+sum(sum(z(s,y) for y in o)>=me for s in ST))/(1+len(ST))
        n=sum(v<=.052 for v in pv.values()); rows.append(dict(planted=k,draw=dr,supported=n,found=n>=3,**{x:round(v,3) for x,v in pv.items()},pairs=' '.join(f'{x[:4]}~{y[:4]}:{z(names[k,dr,x],names[k,dr,y]):.1f}' for x,y in itertools.combinations(G4,2))))
    R=pd.DataFrame(rows); R.to_csv(out+'_draws.csv',index=False); print(R.groupby('planted').agg(draws=('found','size'),found=('found','sum'),supported=('supported','mean')).to_string()); print(R.to_string())
