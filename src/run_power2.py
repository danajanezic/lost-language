"""Sensitivity of the South Asian search, done again as issue #19 asks. FROZEN before running. Lists of run_sanskrit2.py with the hash-order fix.
Changes from run_power.py:
 1 mixed stand-ins (rule of run_robust3.py): 15 from the Caucasus, Siberia and Southeast Asia and 15 from the Americas and Oceania, drawn once
 2 stand-in scores are computed again against every planted list
 3 each draw keeps a random 80 percent of the meanings
 4 a CONTROL for every planted draw: the same meanings get the same number of inserted words, but each inserted word is the donor-language word of a
   different meaning, so the lists gain overlap in meanings without gaining related words
 5 smaller numbers: 0, 3, 6, 10, 20 meanings, five draws each
A list is supported if no stand-in fits the other three as well. A draw is FOUND if at least three of the four lists are supported.
GOALS 1 nothing planted: found in 0 of 5   2 control insertions: found in at most 1 of 20
QUESTION the smallest number of really related meanings found in at least 4 of 5 draws
python run_power2.py <ids cldf folder> <out prefix> <south asia data folder> <word table of run_southasia>"""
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
    AR=lambda *a:[l for l in sorted(T.AREA) if T.AREA[l] in a and FA[l] not in {FA[x] for x in G4}]; r=np.random.default_rng(88); FARL=AR('N America','S America','Oceania'); NEAR=AR('Caucasus','Siberia','SE Asia')
    F0=T.words()[['l','con','mean','Form']]; SP=[str(x) for x in r.permutation(NEAR)[:15]]+[str(x) for x in r.permutation(FARL)[:15]]; base=pd.concat([base[base.l.isin(G4)],F0[F0.l.isin(SP)]],ignore_index=True); cons=sorted(set(base.con)); print('stand-ins',len(SP),flush=True)
    J=[(k,dr,kind) for k in (0,3,6,10,20) for dr in range(5) for kind in (('real','control') if k else ('none',))]; add=[]; need=[]; names={}
    for k,dr,kind in J:
        if kind!='control': keep=set(r.choice(cons,int(.8*len(cons)),replace=False)); ch=sorted(set(r.choice(pool,k,replace=False))) if k else []; perm={l:list(r.permutation(sorted(A[SRC[l]]))) for l in G4}
        tag=f'#{k}.{dr}.{kind}'
        for l in G4:
            x=base[(base.l==l)&base.con.isin(keep)]; put=[c for c in ch if c in A[SRC[l]]]; x=x[~x.con.isin(put)]
            words=[A[SRC[l]][c] if kind=='real' else A[SRC[l]][[q for q in perm[l] if q!=c][i]] for i,c in enumerate(put)]
            add.append(pd.concat([x,pd.DataFrame(dict(l=l,con=put,mean='planted',Form=words))]).assign(l=l+tag)); FA[l+tag]=FA[l]
        if kind!='control':
            for s in SP: x=base[(base.l==s)&base.con.isin(keep)]; add.append(x.assign(l=f'{s}#{k}.{dr}')); FA[f'{s}#{k}.{dr}']=FA[s]
        need+=[tuple(sorted((x+tag,y+tag))) for x,y in itertools.combinations(G4,2)]+[tuple(sorted((f'{s}#{k}.{dr}',y+tag))) for s in SP for y in G4]
    C.F=pd.concat(add,ignore_index=True); R2.LG.clear(); need=sorted(set(need))
    for l in sorted(set(C.F.l)): C.lang(l)
    print(len(need),'pairs',flush=True); Z={}
    with mp.get_context('fork').Pool(2) as q:
        for i,(kk,zz) in enumerate(zip(need,q.imap(T.pair,[(M,)+n for n in need],chunksize=8))):
            Z[kk]=zz
            if i%500==499: print(i+1,flush=True)
    z=lambda x,y:Z.get(tuple(sorted((x,y))),0.); rows=[]
    for k,dr,kind in J:
        tag=f'#{k}.{dr}.{kind}'; sup={}
        for x in G4: o=[y for y in G4 if y!=x]; me=sum(z(x+tag,y+tag) for y in o); st=max(sum(z(f'{s}#{k}.{dr}',y+tag) for y in o) for s in SP); sup[x]=(round(me,2),round(st,2),me>st)
        n=sum(v[2] for v in sup.values()); rows.append(dict(planted=k,kind=kind,draw=dr,supported=n,found=n>=3,**{x:f'{v[0]}/{v[1]}' for x,v in sup.items()}))
    R=pd.DataFrame(rows); R.to_csv(out+'_draws.csv',index=False); print(R.groupby(['planted','kind']).agg(draws=('found','size'),found=('found','sum'),supported=('supported','mean')).to_string()); print(R.to_string())
