"""The method goes first; the specialists' marks are used only afterwards. FROZEN before running.
Sections 35 to 41 started from a specialist's list of Latin words. Here no list of lost-language words is used on either side. What is used is what a
worker on a real case would have: words known to be inherited, and loans known to come from a written language.
  tested    every Latin headword of Lewis & Short that is not a proper name and is not marked as a Greek loan, with meanings matched as before
  partners  every Greek headword of Liddell-Scott with a matched meaning
  loan model     sound replacements learned from 80 percent of the Latin words Lewis & Short gives with their Greek original (as run_medit3.py)
  cognate model  learned from inherited pairs: Latin words with an Indo-European source in de Vaan, paired with the best-fitting Greek word of the same
                 meaning that Wiktionary tags as inherited; found in three rounds, starting from plain likeness; one fifth held out
  general model  learned from both sets of pairs together
Steps for each Latin word: 1 best general fit among Greek words that share a meaning with it (at most 200, drawn at random). 2 the same against as many
Greek words drawn at random, 40 times; the word is RELATED if its fit beats all 40 (only words in the top fifth by fit are put through this).
3 a related pair is a PLAIN LOAN if its loan fit is at or above the fifth percentile of held-out loans, else INHERITED if its cognate fit is at or above
the fifth percentile of held-out cognate pairs, else RESIDUE. The residue is the method's own list of candidates for a lost common source.
CHECKS afterwards, fixed now:
  E1 Wigman's Latin words with a Greek counterpart are over-represented in the residue: odds ratio at least 5 and one-sided exact test p below .01
  E2 his words without a Greek counterpart are not (p above .05)
  E3 among related pairs whose Greek word carries a Wiktionary tag, the share tagged as of unknown or substrate origin is higher in the residue than among
     the pairs called inherited (one-sided exact test p below .01)
python run_blind.py <ids cldf folder> <out prefix> <south asia data folder> <perseus pdllex folder> <BrillEDL.ttl>"""
import sys; _pp=sys.argv[4]; _vp=sys.argv[5]; _out=sys.argv[2]
import run_medit as MD
from run_medit import RS,SA,wide,K,G,GR,NO,tagged,_p
_sv=sys.argv; sys.argv=['x',_pp,'x']
import run_medit3 as R3
sys.argv=_sv
import re,unicodedata,collections,numpy as np,pandas as pd,multiprocessing as mp
from scipy.stats import fisher_exact
def vaan(path):
    t=open(path,encoding='utf8').read(); ent={}; ety={}; lang={}
    for bl in re.split(r'\n\n(?=<)',t):
        h=re.match(r'<([^>]*)>',bl)
        if not h: continue
        u=h.group(1)
        if 'ontolex:LexicalEntry' in bl:
            l=re.search(r'rdfs:label\s+"([^"]*)"',bl); e=re.search(r'lemonEty:etymology\s+<([^>]*)>',bl)
            if l: ent[u]=(l.group(1),e.group(1) if e else None)
        elif 'lemonEty:Etymology' in bl and 'crm:E89' in bl:
            x=re.search(r'lemonEty:etymon\s+(.*?) ;',bl,flags=re.S); ety[u]=re.findall(r'<([^>]*)>',x.group(1)) if x else []
        elif 'lemonEty:Etymon' in bl:
            l=re.search(r'lime:language\s+"([^"]*)"',bl); lang[u]=l.group(1) if l else '?'
    return {l:('PIE' in {lang.get(x) for x in ety.get(e,[])}) for l,e in ent.values()}
nrm=lambda w: re.sub('[^a-z]','',''.join(c for c in unicodedata.normalize('NFD',w.lower()) if not unicodedata.combining(c))).replace('v','u').replace('j','i')
mk=lambda S,gap: (lambda a,b: R3.align(a,b,S,gap)[0]/max(len(a),len(b)))
def one(k):
    s=LS[k]; c=CAND[k]; f=[(GEN(s,GS[g]),g) for g in c]; best,g=max(f); return k,g,best,len(c)
def calib(a):
    k,best,n=a; r=np.random.default_rng(abs(hash(k))%2**32); s=LS[k]
    for _ in range(40):
        if max(GEN(s,GS[GL[j]]) for j in r.integers(0,len(GL),n))>=best: return k,False
    return k,True
if __name__=='__main__':
    Mg,g=SA.glosses(); non,inh,sem=tagged(); r=np.random.default_rng(50)
    GM=collections.defaultdict(set); GS={}
    for let,s,gl in K.greek(_p,lambda w:G.sounds(w,stem=True)):
        m=wide(Mg,g,gl)
        if m: GS.setdefault(let,s); GM[let]|={c for c,n in m}
    LM=collections.defaultdict(set); LS={}; loanmark=set()
    for k,t,noun,s,gl in K.latin(_p):
        if t=='greek': loanmark.add(k); continue
        m=wide(Mg,g,gl)
        if m and len(s)>=2: LS.setdefault(k,s); LM[k]|={c for c,n in m}
    for k in loanmark: LS.pop(k,None); LM.pop(k,None)
    bycon=collections.defaultdict(list)
    for let in sorted(GM):
        for c in GM[let]: bycon[c].append(let)
    GL=sorted(GS); CAND={}
    for k in sorted(LS):
        c=sorted({x for m in LM[k] for x in bycon.get(m,())})
        if c: CAND[k]=c if len(c)<=200 else sorted(r.choice(c,200,replace=False))
    print('Latin words tested',len(CAND),'| Greek words',len(GL),flush=True)
    L=R3.loans(); ks=sorted(L); rl=np.random.default_rng(36); rl.shuffle(ks); cut=int(.8*len(ks)); ltr=[L[k] for k in ks[:cut]]; Sl,gl_=R3.learn(ltr); LOAN=mk(Sl,gl_); tL=float(np.percentile([LOAN(a,b) for a,b in (L[k] for k in ks[cut:])],5))
    V=vaan(_vp); byn={}
    for k in sorted(LS): byn.setdefault(nrm(k),k)
    ie=sorted({byn[nrm(re.sub(r'\(.*?\)','',l.split(' (')[0]))] for l,has in V.items() if has and nrm(re.sub(r'\(.*?\)','',l.split(' (')[0])) in byn}); ginh=inh&set(GS)
    fit=mk(lambda x,y:2. if x==y else -1.,lambda x,y:-1.); prs=[]
    for rnd in range(3):
        sc=[]
        for k in ie:
            c=[x for x in CAND.get(k,()) if x in ginh] or [x for m in LM[k] for x in bycon.get(m,()) if x in ginh]
            if c: v,gk=max((fit(LS[k],GS[x]),x) for x in sorted(set(c))); sc.append((v,k,gk))
        sc.sort(reverse=True); prs=sc[:max(60,len(sc)//4)]; S_,g_=R3.learn([(LS[k],GS[gk]) for v,k,gk in prs]); fit=mk(S_,g_)
    rc=np.random.default_rng(51); ix=rc.permutation(len(prs)); ho=[prs[i] for i in ix[:len(prs)//5]]; tr=[prs[i] for i in ix[len(prs)//5:]]; Sc,gc=R3.learn([(LS[k],GS[gk]) for v,k,gk in tr]); COG=mk(Sc,gc); tC=float(np.percentile([COG(LS[k],GS[gk]) for v,k,gk in ho],5))
    print('inherited pairs used',len(prs),'| examples',' '.join(f'{k}~{GS[gk]}' for v,k,gk in prs[:25]),flush=True); print(f'loan line {tL:.2f} | cognate line {tC:.2f}',flush=True)
    Sg,gg=R3.learn(ltr+[(LS[k],GS[gk]) for v,k,gk in tr]); GEN=mk(Sg,gg)
    with mp.get_context('fork').Pool(2) as q:
        B=q.map(one,sorted(CAND),chunksize=200); cutv=float(np.percentile([b[2] for b in B],80)); top=[(k,v,n) for k,gk,v,n in B if v>=cutv]; print('put through the chance test',len(top),flush=True); REL=dict(q.map(calib,top,chunksize=50))
    rows=[]
    for k,gk,v,n in B:
        if REL.get(k):
            lf=LOAN(LS[k],GS[gk]); cf=COG(LS[k],GS[gk]); rows.append(dict(latin=k,greek=gk,greek_sounds=GS[gk],general=round(v,2),loan_fit=round(lf,2),cognate_fit=round(cf,2),cls='plain loan' if lf>=tL else 'inherited' if cf>=tC else 'residue',wigman='with Greek' if k in GR else 'without' if k in NO else '',greek_tag='unknown/substrate' if gk in non else 'inherited' if gk in inh else 'Semitic' if gk in sem else ''))
    D=pd.DataFrame(rows); D.to_csv(_out+'_related.csv',index=False); print(D.cls.value_counts().to_string()); res=set(D.latin[D.cls=='residue']); allk=set(CAND)
    def enr(st,name):
        st=set(st)&allk; a=len(st&res); b=len(res)-a; c=len(st)-a; d=len(allk)-len(st)-b; o,p=fisher_exact([[a,b],[c,d]],alternative='greater'); print(f'{name}: {a} of {len(st)} tested words are in the residue of {len(res)}; among all other words {b} of {len(allk)-len(st)}; odds ratio {o:.1f}, p = {p:.2g}'); return a
    enr(GR,'E1 Wigman, with a Greek counterpart'); enr(NO,'E2 Wigman, without'); T_=D[D.greek_tag.isin(['unknown/substrate','inherited'])]; ct=pd.crosstab(T_.cls,T_.greek_tag); print(ct.to_string())
    g2=lambda c,t: int(ct.loc[c,t]) if c in ct.index and t in ct.columns else 0; o,p=fisher_exact([[g2('residue','unknown/substrate'),g2('residue','inherited')],[g2('inherited','unknown/substrate'),g2('inherited','inherited')]],alternative='greater'); print(f'E3 odds ratio {o:.1f}, p = {p:.2g}')
    R_=D[D.cls=='residue'].sort_values('general',ascending=False); print('residue, Wigman words:',' '.join(f'{x.latin}~{x.greek}' for x in R_[R_.wigman!=''].itertuples())); print('residue, top 80 others:','; '.join(f'{x.latin}~{x.greek} {x.general}' for x in R_[R_.wigman==''].head(80).itertuples()))
