"""Half-blind ranking: a specialist's list on the Greek side only, and no yes-or-no links. FROZEN and committed before running.
Section 53 failed because the model becomes strict when one list is a whole vocabulary. A ranking has no such threshold. This is run_blind4.py with
two changes: the Greek side is only the words marked as of substrate or unknown origin (as in sections 35 and 53); and Latin words with a known
Indo-European source are NOT removed beforehand, so that de Vaan's dictionary can serve as a check. Words whose best pair fits the plain Greek loan
pattern are still removed.
  score  for each simple Latin word: how unlikely its best likeness to a Greek word of the same meaning is, given how like it the other Greek words are
CHECKS on the ranking, fixed now:
  E1 Wigman's words with a Greek counterpart rank higher than the other words: area under the curve at least .65 and one-sided rank test p below .01
  E2 his words without one do not (p above .05)
  E4 among ranked words that de Vaan covers, those without an Indo-European source rank higher than those with one: rank test p below .01
python run_half2.py <ids cldf folder> <out prefix> <south asia data folder> <perseus pdllex folder> <BrillEDL.ttl> <WFL derivational_db.sql>"""
import sys; _wfl=sys.argv[6]; sys.argv=sys.argv[:6]
import run_blind as RB
from run_blind import MD,RS,SA,wide,K,G,GR,NO,tagged,_p,R3,vaan,nrm,mk,_vp,_out
from run_medit import T,Q,C,R2,R1,S2,M,cd,ok,EXT
import re,collections,numpy as np,pandas as pd
from scipy.stats import fisher_exact,mannwhitneyu
if __name__=='__main__':
    # LOANSEED (default 36, the published run) varies the split of known loans, for issue #45
    R2.TAB[M]=R2.train_table(T.MODEL[M]); P_,g_=R2.TAB[M][0],R2.TAB[M][1]; Mg,g=SA.glosses(); non,inh,sem=tagged(); tagset=set(non)
    sql=open(_wfl,encoding='latin1').read(); lem={int(i_):nrm(l) for i_,l in re.findall(r"\((\d+),'((?:[^'\\]|\\.)*)',",'\n'.join(x for x in sql.split('\n') if x.startswith('INSERT INTO `lemmario`')))}; der={int(o) for i_,n_,o in re.findall(r"\((\d+),(\d+),(\d+),'",'\n'.join(x for x in sql.split('\n') if x.startswith('INSERT INTO `wfr_rel`')))}
    simple={l for i_,l in lem.items() if i_ not in der}-{l for i_,l in lem.items() if i_ in der}
    GS={}; GM=collections.defaultdict(set)
    for let,s,gl in K.greek(_p,lambda w:G.sounds(w,stem=True)):
        if let in tagset:
            m=wide(Mg,g,gl); c=tuple(cd(s))
            if m and ok(c): GS.setdefault(let,s); GM[let]|={x for x,n in m}
    LS={}; LM=collections.defaultdict(set); loanmark={k for k,t,noun,s,gl in K.latin(_p) if t=='greek'}
    for k,t,noun,s,gl in K.latin(_p):
        if k in loanmark or nrm(k) not in simple: continue
        m=wide(Mg,g,gl); c=tuple(cd(s))
        if m and ok(c): LS.setdefault(k,s); LM[k]|={x for x,n in m}
    V=vaan(_vp); ieset={nrm(re.sub(r'\(.*?\)','',l.split(' (')[0])) for l,has in V.items() if has}
    lk=sorted(LS); gk=sorted(GS); pack=lambda ws: (lambda cs:(np.array([list(c)+[0]*(16-len(c)) for c in cs],np.int64),np.array([len(c) for c in cs])))([tuple(cd(w))[:16] for w in ws])
    A,la=pack([LS[k] for k in lk]); B,lb=pack([GS[x] for x in gk]); ends=.6; Z=S2.simmat(A,la,B,lb,P_,g_,ends).astype(float); sa=np.array([S2.score(A[i,:la[i]],A[i,:la[i]],P_,g_,ends) for i in range(len(lk))]); sb=np.array([S2.score(B[j,:lb[j]],B[j,:lb[j]],P_,g_,ends) for j in range(len(gk))]); Z=Z/np.maximum(np.minimum(sa[:,None],sb[None,:]),1e-6)
    gi={x:j for j,x in enumerate(gk)}; byc=collections.defaultdict(list)
    for x in gk:
        for c in GM[x]: byc[c].append(gi[x])
    L=R3.loans(); ks=sorted(L); rl=np.random.default_rng(int(__import__('os').environ.get('LOANSEED','36'))); rl.shuffle(ks); cut=int(.8*len(ks)); Sl,gl_=R3.learn([L[k] for k in ks[:cut]]); LOAN=mk(Sl,gl_); tL=float(np.percentile([LOAN(a,b) for a,b in (L[k] for k in ks[cut:])],5)); rows=[]
    for i,k in enumerate(lk):
        c=sorted({j for m in LM[k] for j in byc.get(m,())})
        if not c: continue
        j=c[int(np.argmax(Z[i,c]))]; obs=Z[i,j]; rest=np.ones(len(gk),bool); rest[c]=False; q=((Z[i,rest]>=obs).sum()+1)/(rest.sum()+1); p=1-(1-q)**len(c)
        rows.append(dict(latin=k,greek=gk[j],likeness=round(float(obs),3),candidates=len(c),score=round(float(-np.log10(p)),3),known_inherited=nrm(k) in ieset,loan_fit=round(LOAN(LS[k],GS[gk[j]]),2),wigman='with Greek' if k in GR else 'without' if k in NO else '',greek_tag='unknown/substrate' if gk[j] in non else 'inherited' if gk[j] in inh else 'Semitic'))
    D=pd.DataFrame(rows); D['plain_loan']=D.loan_fit>=tL; D.to_csv(_out+'_scores.csv',index=False); print('Latin words scored',len(D),'| known inherited',int(D.known_inherited.sum()),'| plain loans',int((D.plain_loan&~D.known_inherited).sum()),flush=True)
    R=D[~D.plain_loan].sort_values('score',ascending=False).reset_index(drop=True); print('remaining',len(R))
    for name,lab in (('E1 Wigman, with a Greek counterpart','with Greek'),('E2 Wigman, without','without')):
        a=R.score[R.wigman==lab]; b=R.score[R.wigman!=lab]; u=mannwhitneyu(a,b,alternative='greater'); print(f'{name}: {len(a)} words, area under the curve {u.statistic/(len(a)*len(b)):.3f}, p = {u.pvalue:.2g}; in the top 100: {int((R.wigman.head(100)==lab).sum())}')
    VV={nrm(re.sub(r'\(.*?\)','',l.split(' (')[0])):has for l,has in V.items()}; R['vaan']=[VV.get(nrm(x)) for x in R.latin]; a=R.score[R.vaan==False]; b=R.score[R.vaan==True]; u=mannwhitneyu(a,b,alternative='greater'); print(f'E4 de Vaan: {len(a)} words without an Indo-European source against {len(b)} with; area under the curve {u.statistic/(len(a)*len(b)):.3f}, p = {u.pvalue:.2g}')
    print('top 60:','; '.join(f'{x.latin}~{x.greek} {x.score}{"*" if x.wigman=="with Greek" else ""}' for x in R.head(60).itertuples())); print('Wigman words with a Greek counterpart, rank of',len(R),':',' '.join(f'{x.latin}~{x.greek}:{x.Index+1}' for x in R[R.wigman=='with Greek'].itertuples()))
