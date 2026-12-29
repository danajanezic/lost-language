"""South Asia and Mesopotamia with the older-loan model and the mixed stand-in rule. FROZEN before running.
Lists of run_sanskrit2.py with the hash-order fix: the Vedic Sanskrit rest, Proto-Dravidian, Burushaski and Santali (known sources removed) on one side;
Sumerian, Akkadian and Elamite on the other. Models: 'old' (learned from Arabic and Chinese loans, section 25) and 'free' for comparison.
Rule of run_robust3.py: 30 stand-ins (15 from the Caucasus, Siberia and Southeast Asia, 15 from the Americas and Oceania), four random outsiders, five draws of
80 percent of the meanings. A language is supported in a draw if no stand-in fits its partners as well; it counts if so in at least four draws.
Two kinds of partners are scored separately:
  ACROSS  only the languages of the other side. This is the Indus question: Sumerian and Akkadian are known to share words, so their own pair must not count.
  WITHIN  only the languages of the same side, as a check.
GOALS (checks that the set-up works)  1 within: Sumerian and Akkadian both supported  2 outsiders: at most 1 of 4 supported, across and within
QUESTION across, with the 'old' model: is any of the seven languages supported?  A yes would be a lead to examine word by word, not a finding.
python run_indus.py <ids cldf folder> <out prefix> <south asia data folder> <word table of run_southasia>"""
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
    EAST=['Sanskrit','Proto-Dravidian','Burushaski','Santali']; WEST=['Sumerian','Akkadian','Elamite']; GG=EAST+WEST; base=C.F; fam={FA[x] for x in GG}; r=np.random.default_rng(1616)
    AR=lambda *a:[l for l in sorted(T.AREA) if T.AREA[l] in a and FA[l] not in fam]; F0=T.words()[['l','con','mean','Form']]; n1=[str(x) for x in r.permutation(AR('Caucasus','Siberia','SE Asia'))]; n2=[str(x) for x in r.permutation(AR('N America','S America','Oceania'))]
    O=n1[:2]+n2[:2]; SP=n1[2:17]+n2[2:17]; print('stand-ins',len(SP),'outsiders',O,flush=True); R2.TAB['old']=R2.train_table(['Arabic','Chinese']); R2.LM['old']=R2.train_links('old',['Arabic','Chinese']); R2.RAW.clear()
    base=pd.concat([base[base.l.isin(GG)],F0[F0.l.isin(SP+O)]],ignore_index=True); cons=sorted(set(base.con)); add=[]; need=[]
    for dr in range(5):
        keep=set(r.choice(cons,int(.8*len(cons)),replace=False)); x=base[base.con.isin(keep)]; add.append(x.assign(l=x.l+f'@{dr}'))
        for l in GG+SP+O: FA[l+f'@{dr}']=FA[l]
        pr=[tuple(sorted((a+f'@{dr}',b+f'@{dr}'))) for a,b in itertools.combinations(GG+O,2) if FA[a]!=FA[b]]+[tuple(sorted((s+f'@{dr}',y+f'@{dr}'))) for s in SP for y in GG]; need+=[(mm,)+p for mm in ('free','old') for p in pr]
    C.F=pd.concat(add,ignore_index=True); R2.LG.clear(); need=sorted(set(need))
    for l in sorted(set(C.F.l)): C.lang(l)
    print(len(need),'pairs',flush=True); Z={}
    with mp.get_context('fork').Pool(2) as q:
        for i,(kk,zz) in enumerate(zip(need,q.imap(T.pair,need,chunksize=8))):
            Z[kk]=zz
            if i%500==499: print(i+1,flush=True)
    pd.DataFrame([k+(v,) for k,v in Z.items()],columns=['model','a','b','z']).to_csv(out+'_pairs.csv',index=False); rows=[]
    for mm in ('free','old'):
        for dr in range(5):
            z=lambda x,y:Z.get((mm,)+tuple(sorted((x+f'@{dr}',y+f'@{dr}'))),0.)
            for x in GG+O:
                for kind in ('across','within'):
                    side=EAST if x in EAST else WEST if x in WEST else None; ps=[]
                    if side is None: ps=[EAST,WEST] if kind=='across' else []          # an outsider is tried against each side in turn
                    else: ps=[[y for y in (WEST if side is EAST else EAST)]] if kind=='across' else [[y for y in side if y!=x and FA[y]!=FA[x]]]
                    for j,p in enumerate(ps):
                        if not p: continue
                        me=sum(z(x,y) for y in p); st=max(sum(z(s,y) for y in p) for s in SP); rows.append(dict(model=mm,draw=dr,language=x,outsider=x in O,partners=kind+('' if side else (' east',' west')[j]),evidence=round(me,2),best_standin=round(st,2),supported=bool(me>st)))
    R=pd.DataFrame(rows); R.to_csv(out+'_draws.csv',index=False); S=R.groupby(['model','partners','outsider','language'],sort=False).agg(draws_supported=('supported','sum'),evidence=('evidence','median'),best_standin=('best_standin','median')).reset_index(); S['supported']=S.draws_supported>=4; S.to_csv(out+'_summary.csv',index=False); print(S.sort_values(['model','partners','outsider']).to_string())
