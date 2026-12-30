"""Half-blind test: a specialist's list on the Greek side only. FROZEN and committed before running.
The fully blind runs (sections 42 to 45) failed or nearly so, and the runs with a specialist's list on both sides (35, 46) passed. This is the case in
between, and the one a real problem is likely to offer: one language has been worked through by a specialist, the other has not.
  Greek   only the words Wiktionary marks as of substrate or unknown origin (after Beekes), as in section 35
  Latin   every simple word (Word Formation Latin) not marked as a Greek loan; nothing is said about which Latin words are of unknown origin
  RELATED a Latin word linked to one of those Greek words by the shared-source model at .5 or more (blocks as in run_blind3.py)
  LEFTOVER related, and the pair's fit to the Greek loan pattern is below the fifth percentile of held-out real loans. No "inherited" class is needed:
          the Greek words are non-inherited to begin with.
CHECKS on the leftover, with marks that were not used to make it:
  E1 Wigman's Latin words with a Greek counterpart are over-represented in it: odds ratio at least 5 and exact test p below .01
  E2 his words without a Greek counterpart are not: p above .05
  E4 among leftover words that de Vaan's dictionary covers, words without an Indo-European source are commoner than among all tested Latin words that it
     covers: exact test p below .01
python run_half.py <ids cldf folder> <out prefix> <south asia data folder> <perseus pdllex folder> <BrillEDL.ttl> <WFL derivational_db.sql>"""
import sys; _wfl=sys.argv[6]; sys.argv=sys.argv[:6]
import run_blind as RB
from run_blind import MD,RS,SA,wide,K,G,GR,NO,tagged,_p,R3,vaan,nrm,mk,_vp,_out
from run_medit import T,Q,C,R2,R1,S2,M,FA,cd,ok,EXT
import re,collections,itertools,numpy as np,pandas as pd,multiprocessing as mp
from scipy.stats import fisher_exact
NL,NG=4,10
NC=16   # the meanings are also dealt into 16 groups, each scored apart: whole blocks at once ran out of memory (two starts were killed, no output)
def lk(pair):
    R2.LEAVE=[]; one=lambda l:np.ones(len(C.lang(l)['L']),bool); o=[]
    for p,po in Q.post([R2.Pair(M,pair[0],pair[1],one(pair[0]),one(pair[1]),7,0)])[0]:
        for (i,j),v in zip(p.links,po):
            if v>=.5: X,Y=C.lang(p.a),C.lang(p.b); x,y=X['Form'][p.ia[i]],Y['Form'][p.ib[j]]; o.append(((x,y) if p.a.startswith('L') else (y,x))+(X['mean'][p.ia[i]],float(v)))
    return o
if __name__=='__main__':
    _a=RS._a; Q.TAB=M; R2.TAB[M]=R2.train_table(T.MODEL[M]); R2.rates(); R2.LM[M]=R2.train_links(M,T.MODEL[M]); R2.RAW.clear(); f=R1.F[~R1.F.kind.isin(T.DROP)]; R2.RATE=f.assign(l=(f.kind!='native')*1.).groupby(['con','Language_ID']).l.mean().unstack(); R2.LG.clear()
    P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str); modern=set(P[P.Semantic_field.str.contains('Modern',na=False)].Concepticon_ID.dropna()); F=T.words(); C.F=F; Mg,g=SA.glosses(); non,inh,sem=tagged(); rows=[]; GS={}; LS={}; loanmark=set()
    for let,s,gl in K.greek(_p,lambda w:G.sounds(w,stem=True)):
        m=wide(Mg,g,gl)
        if m: GS.setdefault(let,s); rows+=[('G',c,n,GS[let],let) for c,n in m]
    for k,t,noun,s,gl in K.latin(_p):
        if t=='greek': loanmark.add(k); continue
        m=wide(Mg,g,gl)
        if m and len(s)>=2: LS.setdefault(k,s); rows+=[('L',c,n,LS[k],k) for c,n in m]
    sql=open(_wfl,encoding='latin1').read(); lem={int(i_):nrm(l) for i_,l in re.findall(r"\((\d+),'((?:[^'\\]|\\.)*)',",'\n'.join(x for x in sql.split('\n') if x.startswith('INSERT INTO `lemmario`')))}; der={int(o) for i_,n_,o in re.findall(r"\((\d+),(\d+),(\d+),'",'\n'.join(x for x in sql.split('\n') if x.startswith('INSERT INTO `wfr_rel`')))}
    simple={l for i_,l in lem.items() if i_ not in der}-{l for i_,l in lem.items() if i_ in der}; tagset=set(non); print('WFL lemmas',len(lem),'| derived',len(der),'| simple',len(simple),flush=True)
    rows=[x for x in rows if (x[0]=='L' and nrm(x[4]) in simple) or (x[0]=='G' and x[4] in tagset)]
    W=pd.DataFrame(rows,columns=['l','con','mean','Form','key']); W=W[~W.con.isin(modern)&~W.key.isin(loanmark)]; W['c']=[tuple(cd(x)) for x in W.Form]; W=W[[ok(c) for c in W.c]].drop_duplicates(['l','con','c']).reset_index(drop=True)
    both=set(W.con[W.l=='L'])&set(W.con[W.l=='G']); W=W[W.con.isin(both)]; rr=np.random.default_rng(60); W=W.iloc[rr.permutation(len(W))]; W['blk']=W.groupby(['l','con']).cumcount()//6; W=W[((W.l=='L')&(W.blk<NL))|((W.l=='G')&(W.blk<NG))]; cm={c:i%NC for i,c in enumerate(sorted(set(W.con)))}; W['l']=W.l+W.blk.astype(str)+'m'+W.con.map(cm).astype(str)
    tested=set(W.key[W.l.str.startswith('L')]); print('Latin words tested',len(tested),'| Greek words',W.key[W.l.str.startswith('G')].nunique(),'| rows',len(W),flush=True)
    kl={C.clean(s):k for k,s in sorted(LS.items(),reverse=True) if k in tested}; kg={}
    for let in sorted(set(W.key[W.l.str.startswith('G')]),reverse=True): kg[C.clean(GS[let])]=let
    for l in set(W.l): FA[l]='Latin' if l[0]=='L' else 'Greek'
    C.F=W[['l','con','mean','Form']]; R2.LG.clear()
    for l in sorted(set(C.F.l)): C.lang(l)
    L=R3.loans(); ks=sorted(L); rl=np.random.default_rng(36); rl.shuffle(ks); cut=int(.8*len(ks)); Sl,gl_=R3.learn([L[k] for k in ks[:cut]]); LOAN=mk(Sl,gl_); tL=float(np.percentile([LOAN(a,b) for a,b in (L[k] for k in ks[cut:])],5))
    V=vaan(_vp); byn={}
    for k in sorted(LS): byn.setdefault(nrm(k),k)
    ie=sorted({byn[nrm(re.sub(r'\(.*?\)','',l.split(' (')[0]))] for l,has in V.items() if has and nrm(re.sub(r'\(.*?\)','',l.split(' (')[0])) in byn}); ginh=sorted(inh&set(GS)); gm=collections.defaultdict(set); lm=collections.defaultdict(set)
    for l,c,n,s,k in rows: (gm if l=='G' else lm)[k].add(c)
    byc=collections.defaultdict(list)
    for x in ginh:
        for c in gm[x]: byc[c].append(x)
    fit=mk(lambda x,y:2. if x==y else -1.,lambda x,y:-1.); prs=[]
    for rnd in range(3):
        sc=[]
        for k in ie:
            c=sorted({x for m in lm[k] for x in byc.get(m,())})
            if c: v,gk=max((fit(LS[k],GS[x]),x) for x in c); sc.append((v,k,gk))
        sc.sort(reverse=True); prs=sc[:max(60,len(sc)//4)]; S_,g_=R3.learn([(LS[k],GS[gk]) for v,k,gk in prs]); fit=mk(S_,g_)
    rc=np.random.default_rng(51); ix=rc.permutation(len(prs)); ho=[prs[i] for i in ix[:len(prs)//5]]; tr=[prs[i] for i in ix[len(prs)//5:]]; Sc,gc=R3.learn([(LS[k],GS[gk]) for v,k,gk in tr]); COG=mk(Sc,gc); tC=float(np.percentile([COG(LS[k],GS[gk]) for v,k,gk in ho],5)); print(f'inherited pairs {len(prs)} | loan line {tL:.2f} | cognate line {tC:.2f}',flush=True)
    PR=[(f'L{i}m{c}',f'G{j}m{c}') for c in range(NC) for i in range(NL) for j in range(NG) if f'L{i}m{c}' in R2.LG and f'G{j}m{c}' in R2.LG]
    LN=[]
    for n_,pr in enumerate(PR): LN+=lk(pr); (print('block pair',n_+1,'of',len(PR),'links so far',len(LN),flush=True) if n_%40==39 else None)   # one at a time: two at once ran out of memory and hung
    best={}
    for la,gr,mn,v in LN:
        k=kl.get(la); gk=kg.get(gr)
        if k and gk and (k not in best or v>best[k][1]): best[k]=(gk,v,mn)
    out=[]
    for k,(gk,v,mn) in sorted(best.items()):
        lf=LOAN(LS[k],GS[gk]); cf=COG(LS[k],GS[gk]); out.append(dict(latin=k,greek=gk,meaning=mn,prob=round(v,2),loan_fit=round(lf,2),cognate_fit=round(cf,2),cls='plain loan' if lf>=tL else 'inherited' if cf>=tC else 'residue',wigman='with Greek' if k in GR else 'without' if k in NO else '',greek_tag='unknown/substrate' if gk in non else 'inherited' if gk in inh else 'Semitic' if gk in sem else ''))
    D=pd.DataFrame(out); D.to_csv(_out+'_related.csv',index=False); print('links',len(LN),'| Latin words related',len(D)); print(D.cls.value_counts().to_string()); res=set(D.latin[D.cls=='residue'])
    def enr(st,name):
        st=set(st)&tested; a=len(st&res); b=len(res)-a; c=len(st)-a; d=len(tested)-len(st)-b; o,p=fisher_exact([[a,b],[c,d]],alternative='greater'); print(f'{name}: {a} of {len(st)} tested words are in the leftover of {len(res)}; among all other words {b} of {len(tested)-len(st)}; odds ratio {o:.1f}, p = {p:.2g}')
    enr(GR,'E1 Wigman, with a Greek counterpart'); enr(NO,'E2 Wigman, without'); VV={nrm(re.sub(r'\(.*?\)','',l.split(' (')[0])):has for l,has in V.items()}; cov=[k for k in tested if nrm(k) in VV]; a=sum(1 for k in res if nrm(k) in VV and not VV[nrm(k)]); b=sum(1 for k in res if nrm(k) in VV and VV[nrm(k)]); c=sum(1 for k in cov if not VV[nrm(k)])-a; d=sum(1 for k in cov if VV[nrm(k)])-b; o,p=fisher_exact([[a,b],[c,d]],alternative='greater'); print(f'E4 leftover words in de Vaan: {a} without an Indo-European source, {b} with; other tested words in de Vaan: {c} without, {d} with; odds ratio {o:.1f}, p = {p:.2g}')
    R_=D[D.cls=='residue'].sort_values('prob',ascending=False); print('related Wigman words:',' '.join(f'{x.latin}~{x.greek}:{x.cls}' for x in D[D.wigman!=''].itertuples())); print('leftover, all:','; '.join(f'{x.latin}~{x.greek} ({x.meaning}) {x.prob}' for x in R_.itertuples()))
