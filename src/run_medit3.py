"""Direct Greek loan, or not? Follow-up to run_medit.py and run_medit2.py. FROZEN before running.
Section 36 could not tell a word Latin took from Greek from a word both took from a lost language. Idea: Greek loans in Latin follow a regular pattern of
sound replacement. Learn that pattern from the loans Lewis & Short marks with their Greek original, then ask of any Latin-Greek pair how well it fits.
  train/test  Latin entries of type "greek" with the Greek word given after "=": 80 percent to learn from, 20 percent held out (seed 36)
  model       alignment of the two sound strings; log-odds of each aligned sound pair and of gaps against chance, learned in three rounds
  fit         total log-odds of the best alignment divided by the length of the longer word
  A held-out direct loans   B the same with the Greek words shuffled   C the 28 Latin-Greek pairs named in Wigman's chapter 4 (REF of run_medit.py)
  D the Latin-Greek pairs of section 36 that linked at .75 or more among Latin nouns not marked as Greek (read from the log of run_medit2.py)
GOALS 1 the fit separates A from B: area under the curve at least .95
      2 Wigman's pairs fit the loan pattern worse than real loans: area under the curve A against C at least .80, and one-sided rank test p below .01
REPORTED the share of C and of D below the fifth percentile of A ("too irregular for a plain Greek loan"), and C split by Lewis & Short's own mark.
Known limit: Wigman chose his words partly for being irregular, so goal 2 checks that the fit reproduces his judgment, not that the judgment is right.
python run_medit3.py <perseus pdllex folder> <log of run_medit2.py>"""
import sys,re,glob,unicodedata,collections,math
import numpy as np
from scipy.stats import mannwhitneyu
_p,_log=sys.argv[1],sys.argv[2]; sys.argv=['x']
import classical as K, greek as G
REF=dict(buxus='πύξος',grumus='κρῶμαξ',taeda='δαΐς',citrus='κέδρος',menta='μίνθα',lens='λάθυρος',cantherius='κανθήλιος',orca='ὕρχη',calx='χάλιξ',adeps='ἄλειφαρ',sirpe='σίλφιον',balaena='φάλλαινα',carbasus='κάρπασος',cupressus='κυπάρισσος',ficus='σῦκον',rosa='ῥόδον',cucumis='σικύα',mulus='μύκλος',gramiae='γλάμων',hirundo='χελιδών',supparum='σίφαρος',frigo='φρύγω',calix='κύλιξ',pirum='ἄπιον',racemus='ῥάξ',fascinus='βάσκανος',funda='σφενδόνη',laurus='δάφνη')
gs=lambda w:(lambda s:''.join(s).replace('ʰ','') if s else None)(G.sounds(w,stem=True))
def loans():
    o={}
    for f in sorted(glob.glob(_p+'lat/ls/*.xml')):
        for e in re.findall(r'<entryFree.*?</entryFree>',open(f,encoding='utf8').read(),flags=re.S):
            if 'type="greek"' not in e[:300]: continue
            k=re.search(r'key="([^"]*)"',e[:300]); m=re.search(r'=\s*<foreign lang="greek">([^<]*)</foreign>',e[:1200])
            if not k or not m or k.group(1)[:1].isupper(): continue
            k0=re.sub('[^a-z]','',k.group(1).lower()); w=m.group(1).strip().split(' ')[0].strip(',.;'); s=gs(w) if w and w==w.lower() else None
            if s and len(k0)>=3 and len(s)>=2: o[k0]=(K.latin_sounds(k0),s)
    return o
def align(a,b,S,gap):
    n,m=len(a),len(b); D=np.zeros((n+1,m+1)); B=np.zeros((n+1,m+1),int)
    for i in range(1,n+1): D[i,0]=D[i-1,0]+gap(a[i-1],None); B[i,0]=1
    for j in range(1,m+1): D[0,j]=D[0,j-1]+gap(None,b[j-1]); B[0,j]=2
    for i in range(1,n+1):
        for j in range(1,m+1):
            c=(D[i-1,j-1]+S(a[i-1],b[j-1]),D[i-1,j]+gap(a[i-1],None),D[i,j-1]+gap(None,b[j-1])); B[i,j]=int(np.argmax(c)); D[i,j]=c[B[i,j]]
    i,j=n,m; cols=[]
    while i or j:
        if i and j and B[i,j]==0: cols.append((a[i-1],b[j-1])); i-=1; j-=1
        elif i and (B[i,j]==1 or not j): cols.append((a[i-1],None)); i-=1
        else: cols.append((None,b[j-1])); j-=1
    return D[n,m],cols
def learn(pairs):
    S=lambda x,y:2. if x==y else -1.; gap=lambda x,y:-1.
    for _ in range(3):
        cnt=collections.Counter(); ca=collections.Counter(); cb=collections.Counter()
        for a,b in pairs:
            for x,y in align(a,b,S,gap)[1]: cnt[(x,y)]+=1; ca[x]+=1; cb[y]+=1
        N=sum(cnt.values()); V=len(ca)*len(cb); lo={k:math.log((v+.1)/(N+.1*V))-math.log(ca[k[0]]/N)-math.log(cb[k[1]]/N) for k,v in cnt.items()}; floor=math.log(.1/(N+.1*V))+2*math.log(20)
        S=lambda x,y,lo=lo,f=floor:lo.get((x,y),f); gap=lambda x,y,lo=lo,f=floor:lo.get((x,y),f)
    return S,gap
auc=lambda hi,lo: mannwhitneyu(hi,lo,alternative='greater').statistic/(len(hi)*len(lo))
if __name__=='__main__':
    L=loans(); ks=sorted(L); r=np.random.default_rng(36); r.shuffle(ks); cut=int(.8*len(ks)); tr=[L[k] for k in ks[:cut]]; te=[L[k] for k in ks[cut:]]; print('direct loans with their Greek original:',len(L),'| learn',len(tr),'| held out',len(te))
    S,gap=learn(tr); fit=lambda a,b: align(a,b,S,gap)[0]/max(len(a),len(b))
    A=np.array([fit(a,b) for a,b in te]); pb=r.permutation(len(te)); B=np.array([fit(te[i][0],te[j][1]) for i,j in enumerate(pb) if i!=j])
    marked={k for k in REF if k in L}; C={k:fit(K.latin_sounds(k),gs(g)) for k,g in REF.items()}; Cv=np.array(list(C.values()))
    t=float(np.percentile(A,5)); print(f'fit: held-out loans median {np.median(A):.2f}, fifth percentile {t:.2f} | shuffled median {np.median(B):.2f} | Wigman pairs median {np.median(Cv):.2f}')
    print(f'GOAL 1 area under the curve, loans against shuffled: {auc(A,B):.3f}'); u=mannwhitneyu(A,Cv,alternative='greater'); print(f'GOAL 2 area under the curve, loans against Wigman pairs: {auc(A,Cv):.3f}, p = {u.pvalue:.2g}')
    print('Wigman pairs below the fifth percentile of real loans:',int((Cv<t).sum()),'of',len(Cv),'| share of shuffled pairs below it:',round(float((B<t).mean()),3))
    for name,ks_ in (('marked as Greek loan by Lewis & Short',sorted(marked)),('not marked',sorted(set(REF)-marked))): print(' ',name,':',' '.join(f'{k} {C[k]:.2f}{"*" if C[k]<t else ""}' for k in ks_),'| below:',sum(C[k]<t for k in ks_),'of',len(ks_))
    line=[l for l in open(_log,encoding='utf8') if l.startswith('LatMain GreekNon')][0].split('|',1)[1]; back={k0:s for k0,t_,noun,s,gl in K.latin(_p)}; D=[]
    for it in line.split(';'):
        m=re.match(r'\s*(\S+)~(\S+?)=(.*) ([01]\.\d\d)\s*$',it)
        if m and float(m.group(4))>=.75 and m.group(1) in back: D.append((m.group(1),m.group(2),m.group(3),fit(back[m.group(1)],m.group(2))))
    low=[d for d in D if d[3]<t]; print('section 36 candidates read:',len(D),'| below the fifth percentile of real loans:',len(low)); print('  too irregular for a plain loan:','; '.join(f'{a}~{b} ({c}) {v:.2f}' for a,b,c,v in sorted(low,key=lambda x:x[3]))); print('  regular, like a plain loan:','; '.join(f'{a}~{b} {v:.2f}' for a,b,c,v in sorted(D,key=lambda x:-x[3]) if v>=t))
