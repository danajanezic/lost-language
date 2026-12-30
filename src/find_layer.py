"""The parts of this project that passed their tests, as one tool. Two vocabularies in, three answers out.
  python find_layer.py <ids cldf folder> <out prefix> A.csv B.csv [KNOWN1.csv KNOWN2.csv ...] [--more]
A.csv is the language under study, B.csv another language that may have borrowed from the same sources, KNOWN*.csv the vocabularies of sources
already known for A (optional). Each file has the columns form and meaning: form in broad phonetic spelling (IPA symbols are read as IPA), meaning any
label that is written the same way in all files (a number or a short gloss). The two languages should not be related to each other.
Give forms in sounds, not in a historical spelling such as English or French: with English spelled, 42 percent of its loans in five languages were
listed, with English pronounced 55 percent (section 98).
Use the same kind of transcription on both sides, and write a lateral as l whatever its friction: Ket's lateral fricative against Russian l
cost that pair a third of its findable loans (section 125).
ANSWERS
 1 BORROWED WORDS (<out>_borrowed.csv). Words of A that fit B's word for the same meaning far better than B's other words; list cut by the
   Benjamini-Hochberg rule at 10 percent. Tested in REPORT.md section 65: on 841 language pairs 92.5 percent of listed words were known loans, and
   pairs with nothing in common gave no list. Mostly recent, little-reshaped loans. The tool does not say where they came from.
   With --more as a last argument the list is used as its own seeds and the search run again (section 85): about a sixth more of the shared words
   are found (69 against 59 percent on 79 pairs) and the list is a little less clean (87 against 90 percent loans). Off by default.
   With --more the candidates (answer 3) are scored with that learned table as well (section 112): 9 percent more loan words listed on 79 pairs
   (84.5 against 85.7 percent of candidates loans; 10 words in all on 79 shuffled pairs), and on an old layer with a reconstructed donor list
   59 against 50 of 89 loans.
 2 IS THERE A SHARED LAYER THAT THE KNOWN SOURCES DO NOT EXPLAIN? Printed as DETECTED or not detected. Words a known source explains are removed;
   the number of remaining words with a chance value of .01 or less is compared with 20 shuffles of the meanings
   (among the words that have a counterpart, so that as many words are compared under the shuffle as for real; issue #58); detected if above all 20 and more
   than 5 standard deviations over their mean. Tested in sections 68, 76 and 77: at this bar an alarm on 4.7 percent of 300 pairs with no shared layer by the labels (most of those alarms being real sharing under two labels); by number of words sharing a source word (section 82): over forty, 52 of 52 pairs detected; 21 to 40, two times in three; 11 to 20, 38 percent; ten or fewer, rarely. With no KNOWN
   file this answers only "is there a shared layer at all".
 3 CANDIDATES (<out>_candidates.csv). The unexplained words ranked by fit, cut where shuffled words scoring as high average a tenth of the list.
   Tested in sections 88 and 89: with nothing shared the list is nearly empty (about one false word in ten cases); on 79 pairs with a shared
   layer it named 70 percent of the words the two languages share and 86 percent of the candidates were loans. That holds where both languages
   kept the words roughly sound for sound (Spanish, Russian, Arabic layers); for layers rebuilt syllable by syllable (Chinese words in Vietnamese
   and Japanese) it names one word in ten. Longer and a little less clean than list 1.
COLUMNS of both files: row (the word's place in A.csv after unusable forms are dropped), form, meaning; counterpart and chance_value from the
general table; counterpart_seeded and chance_value_seeded from the table learned with --more (empty without it); winning_pass (which of the two
is the stronger); evidence = -log10 of the smaller chance value, empty for words a known source explains. The candidates are the words with
evidence, sorted by evidence from high to low, equal values in row order, cut where shuffled words scoring as high are a tenth (review issue #70).
When the source is on no list, compare the ranked language with OTHER BORROWERS of that source. Several of them may go into one witness
file or be run one by one: on the one panel where both were done the two gave the same verdicts (7 of 8 groups; sections 141, 160),
and a witness that does not carry the source can hide what another shows (section 143). Taking the best of several single runs
gives several chances; its error rate has not been calibrated.
A witness list in ordinary spelling instead of sounds cost a half to nearly all of the candidates (English: 145 against 303; Hawaiian's
English words 12 against 58; sections 173 to 175). Convert such a list to sounds first, even by a rough rule.
KNOWN SOURCES are a choice (sections 158, 159). Without them the tool claims nine layers in ten and also the international words two
lists share through third languages. With the languages everyone borrowed from given as known sources it claimed none of 72 pairs
without a layer, and lost 6 of 26 claimed layers, mostly those the witness shows only as a relative or fellow carrier of the source
(Portuguese words against Spanish, Arabic words against Persian); where the witness is the recorded source, 17 of 18 stayed.
One widely borrowed language as known source did as well against the false layers as three (a description of one benchmark, section 164).
A known source that is kin to the witness takes the layer with it (Dutch words of Indonesian, English known: not detected, section 165).
For an OLD layer run with --more as well: the pair's own correspondences about double the list for worn regular layers (Latin words of
Welsh, Breton, Albanian) and changed no control of 21 (section 147).
Between related languages --more also brings in more inherited words (about a quarter of what it adds for Welsh and Breton, section 148).
A claim says that the two lists share a layer. It does NOT say which way the words went: the ranked language may be the lender
(Indonesian against a list holding Ceq Wong, section 145).
A close relative of the ranked language given as known source takes much of the inheritance out of the list (a filter for reading,
not a verdict: 7 of 9 purely inherited pairs were still claimed, section 168).
Between RELATED languages a claim means shared vocabulary beyond chance, inherited or borrowed: the tool cannot tell which (Lithuanian with
Sanskrit is claimed, section 138).
The standard deviations printed for answer 2 run HIGH by about a fifth to a half: the shuffle ignores that short words go with frequent
meanings in both lists (section 156). Near the bar of 5 the figure is weak by itself; the candidate list is what carries a claim.
If all 20 shuffles give the same count (tiny lists) no deviation can be stated: z is empty, 'zero_variance' is set and nothing is detected.
A layer is CLAIMED ('claimed') when answer 2 stands at more than 4 standard deviations and the candidate list holds seven words or more
(section 185: none of 60 fresh controls; adopted there). The earlier, stricter rule is returned beside it as 'claimed_strict': answer 2
says DETECTED (more than 5 deviations and above every shuffle) and ten candidates or more (section 136: on 28 controls the detector alone
fired once, that rule never). The two differ only between those lines (Ossetic with Tsakhur, section 186: 4.5 deviations, 26 candidates).
A candidate list of one or two words is no finding: pairs with their meanings shuffled give such a list in about one run in six (section 128).
What decides its reach (sections 92 to 114): a word is listed when its source, or the other borrower's copy of it, stands on the other list in sounds
under the same meaning; then layers over a thousand years old are listed like recent ones (sections 97, 99, 104, 110, 111). Where the sources have
dropped out of the other list (old Germanic words in Finnic against any Germanic list) it names one to three words in a hundred.
Naming the source (sections 214, 215): the tool itself does not. For a claimed pair, run_name_source.py ranks donor lists that you give
by how many of the pair's shared words each also holds; the true source came first in 49 of 53 pairs, ahead of sister languages, when
the layer held more than a dozen words. It can only rank lists that are given: if the true source is not among them, the nearest
relative given comes first. Whether ANY given list accounts for the layer (sections 216 to 219, run_unexplained.py): take the best donor's share of the pair's shared
words and set it beside what unrelated control lists reach on the same pair. With no holder of the words among the lists the share never
passed .22 (102 pairs in four runs). With the source or a carrier among them it was .23 to 1.0 when the donor lists
came from the pair's own collection (all but three of 71 pairs at .30 or more) and .18 to .44 when they came from another collection
(Spanish), lower still for Arabic met through a modern standard list. No fixed line fits all of these: compare, do not threshold.
Count the share only over the shared words whose meaning the donor list contains (a short donor list otherwise looks empty: section 221),
and call the layer explained when the best donor is .15 and two words above the best control list: 46 of 46 pairs with a holder offered and
44 of 46 without, across two collections (section 222, run_margin3.py; pairs seen before, two layers).
The list that comes first is the one whose forms are nearest: for words that travelled, the carrier (Persian), not the origin (section 218).
What the tool cannot do (sections 59 to 69): name a source that is not among the lists given; list the words of an old, reshaped layer with any certainty; see a layer when a
"known" source itself borrowed from the unknown one (section 75: give such a neighbour as B, never as KNOWN)."""
import sys; _a=sys.argv[1:]; _o=_a[1]
import run_standins as T
from run_standins import C,R2
import collections,numpy as np,pandas as pd,shared2 as S2, adapt as AD
import re as _re
CYR_FIX=True   # read the palochka as a mark, not as the vowel i, and read the extra letters of Azerbaijani Cyrillic (section 176)
_AZ={'ә':'æ','Ә':'æ','ү':'ü','Ү':'ü','ҹ':'ʤ','Ҹ':'ʤ','һ':'h','Һ':'h','ғ':'ɣ','Ғ':'ɣ','ө':'ö','Ө':'ö','ҝ':'ɟ','Ҝ':'ɟ','ј':'j','Ј':'j'}
SYM_FIX=True   # letters of the series' transcriptions that the shared cleaning drops get their sounds (section 177)
_SYM={'ɩ':'i','ι':'i','φ':'f','δ':'d','ϑ':'θ','þ':'θ','ß':'s','λ':'l','ƛ':'l','ᵐ':'m','ᵑ':'ŋ','ĳ':'ij'}
def prep(w):
    """Before the shared cleaning: in a word written in Cyrillic, the palochka (typed as Ӏ, ӏ, the Cyrillic letter І or a Latin capital I)
    marks the consonant before it and is no sound of its own; and seven letters of Azerbaijani Cyrillic get their sounds.
    Caution (section 187): a list that writes a real vowel with a CAPITAL Cyrillic І (Ukrainian, Belarusian or Kazakh in capitals) would
    lose it here; no list of the series does. Set CYR_FIX=False for such data."""
    w=str(w)
    if SYM_FIX: w=''.join(_SYM.get(c,_SYM.get(c.lower(),c)) for c in w)
    if not CYR_FIX or not _re.search('[\u0400-\u04ff]',w): return w
    return ''.join(_AZ.get(c,c) for c in _re.sub('[\u04c0\u04cf\u0406I]','',w))
M='free'; cd=lambda w: S2.code(list(C.clean(prep(w)))); okc=lambda c: len(c)>=2 and any(not S2.ISV[t] for t in c)
def load(path):
    d=pd.read_csv(path,dtype=str).dropna(subset=['form','meaning']); k=[cd(f)[:16] for f in d.form]; keep=[okc(x) for x in k]; d=d[keep].reset_index(drop=True); k=[x for x,q in zip(k,keep) if q]; A=np.zeros((len(k),16),np.int64); la=np.array([len(x) for x in k])
    for n,x in enumerate(k): A[n,:len(x)]=x
    o=collections.defaultdict(list)
    for n,c in enumerate(d.meaning): o[c].append(n)
    return d,A,la,o
ROUNDS=1
SEED_CROSS=False   # option --cross, with --more (section 205): when the strict list is under ten, start the learning step from the words at chance value .01 or less, scoring each half of the meanings with a table learned from the other half only. Safe on 112 controls; its gain is shown on one pair of lists only (Japanese and Vietnamese). Off by default.
SEED_LOOSE=False   # UNSAFE, kept for the record only (section 204): starting the learning step from the words at chance value .01 or less made it claim 2 of 112 control pairs and lengthened control lists from 4 words to 14. Do not turn on.
CLAIM_Z=4.; CLAIM_N=7   # a layer is claimed at more than CLAIM_Z deviations and CLAIM_N candidates or more (section 185; before: detected, i.e. more than 5 and above every shuffle, and ten: section 136, kept as claimed_strict)
def _claim(z,Cd): return bool(z==z and z>CLAIM_Z and len(Cd)>=CLAIM_N)
ENDS=.6      # cost of an unmatched sound at a word's end, as a share of its cost inside the word (development setting; see dev_ends.py)
KNOWN_COVER=False  # True: a word whose meaning a known list does not have is set aside too (it cannot be judged against that list)
KNOWN_LEVEL=.05  # a word is set aside if its chance value against a known list is at most this, divided by the number of known lists
def main(fa,fb,known,out,quiet=False,more=False):
    if M not in R2.TAB: R2.TAB[M]=R2.train_table(T.MODEL[M])
    P_,g_=R2.TAB[M][0],R2.TAB[M][1]; selfs=lambda X,lx: np.array([S2.score(X[n,:lx[n]],X[n,:lx[n]],P_,g_,ENDS) for n in range(len(lx))]); zmat=lambda RA,rl,A,la: S2.simmat(RA,rl,A,la,P_,g_,ENDS).astype(float)/np.maximum(np.minimum(selfs(RA,rl)[:,None],selfs(A,la)[None,:]),1e-6)
    Da,RA,rl,_=load(fa); Db,A,la,o=load(fb); con=Da.meaning.values; Z=zmat(RA,rl,A,la); p,best=AD.chance(Z,con,o); L,m=AD.bh(p); Da['chance_value']=p; Da['counterpart']=[Db.form[j] if j>=0 else '' for j in best]
    Z2=None
    bestL=np.array(best).copy()
    for _round in range(ROUNDS if more else 0):
        if more and len(L)<10 and SEED_CROSS:
            _seed=np.nonzero(np.nan_to_num(p,nan=2.)<=.01)[0]
            if len(_seed)>=15:
                import zlib as _zl
                fa_=np.bincount(np.concatenate([RA[n,:rl[n]] for n in range(len(rl))]),minlength=S2.K0)+1.; fb_=np.bincount(np.concatenate([A[n,:la[n]] for n in range(len(la))]),minlength=S2.K0)+1.; E=np.outer(fa_/fa_.sum(),fb_/fb_.sum()); e0=E*np.exp(P_); e0/=e0.sum()
                fold=np.array([_zl.crc32(str(m).encode())%2 for m in con]); den=np.maximum(np.minimum(selfs(RA,rl)[:,None],selfs(A,la)[None,:]),1e-6); Z2=np.zeros((len(rl),len(la)))
                for _f in (0,1):
                    Pm=P_.copy()
                    for _ in range(3):
                        C=np.zeros((S2.K0,S2.K0))
                        for n in _seed:
                            if fold[n]==_f: continue
                            for x,y in S2.align(RA[n,:rl[n]],A[bestL[n],:la[bestL[n]]],Pm,g_):
                                if x>=0 and y>=0: C[x,y]+=1
                        q=(C+50.*e0)/(C.sum()+50.); Pm=np.clip(P_+np.log(q/e0),-4,5)
                    _r=np.nonzero(fold==_f)[0]; Z2[_r]=S2.simmat(RA[_r],rl[_r],A,la,Pm,g_,ENDS).astype(float)/den[_r]
                p2,b2=AD.chance(Z2,con,o)
        if more and len(L)<10 and SEED_LOOSE:
            _seed=np.nonzero(np.nan_to_num(p,nan=2.)<=.01)[0]
            if len(_seed)>=15: L=np.array(sorted(set(L)|set(_seed)),dtype=int)
        if more and len(L)>=10:
            fa_=np.bincount(np.concatenate([RA[n,:rl[n]] for n in range(len(rl))]),minlength=S2.K0)+1.; fb_=np.bincount(np.concatenate([A[n,:la[n]] for n in range(len(la))]),minlength=S2.K0)+1.; E=np.outer(fa_/fa_.sum(),fb_/fb_.sum()); e0=E*np.exp(P_); e0/=e0.sum(); Pm=P_.copy()
            for _ in range(3):
                C=np.zeros((S2.K0,S2.K0))
                for n in L:
                    for x,y in S2.align(RA[n,:rl[n]],A[bestL[n],:la[bestL[n]]],Pm,g_):
                        if x>=0 and y>=0: C[x,y]+=1
                q=(C+50.*e0)/(C.sum()+50.); Pm=np.clip(P_+np.log(q/e0),-4,5)
            den=np.maximum(np.minimum(selfs(RA,rl)[:,None],selfs(A,la)[None,:]),1e-6); Z2=S2.simmat(RA,rl,A,la,Pm,g_,ENDS).astype(float)/den; p2,b2=AD.chance(Z2,con,o); L2,_=AD.bh(p2)
            for n in L2:
                if n not in set(L): bestL[n]=b2[n]; L=np.array(sorted(set(L)|set(L2)),dtype=int)
    Da['row']=np.arange(len(Da)); Da['chance_value_seeded']=p2 if Z2 is not None else np.nan; Da['counterpart_seeded']=[Db.form[j] if j>=0 else '' for j in b2] if Z2 is not None else ''
    keep=~np.isnan(p); expl=np.zeros(len(rl),bool)
    for k in known:
        Dk,KA,kl,ko=load(k); pk,_=AD.chance(zmat(RA,rl,KA,kl),con,ko); expl|=(pk<=KNOWN_LEVEL/len(known))|(KNOWN_COVER&np.isnan(pk))
    keep&=~expl; r01=int((p[keep]<=.01).sum()); sc=np.where(keep,-np.log10(np.clip(p,1e-300,1)),np.nan); s01=[]; sh=[]
    if Z2 is not None: sc=np.fmax(sc,np.where(keep,-np.log10(np.clip(p2,1e-300,1)),np.nan))
    Da['evidence']=sc; Da['winning_pass']=np.where((Da.chance_value_seeded.fillna(2.)<Da.chance_value.fillna(2.)).values,'seeded','plain'); COLS=['row','form','meaning','counterpart','chance_value','counterpart_seeded','chance_value_seeded','winning_pass','evidence']
    Da.iloc[L][COLS].to_csv(out+'_borrowed.csv',index=False)
    elig=np.nonzero(~np.isnan(p))[0]
    for s in range(20):
        c2=con.copy(); c2[elig]=con[elig][np.random.default_rng(s).permutation(len(elig))]; ps,_=AD.chance(Z,c2,o); s01.append(int((ps[keep&~np.isnan(ps)]<=.01).sum())); sh.append(np.where(keep,-np.log10(np.clip(ps,1e-300,1)),np.nan))
        if Z2 is not None: sh[-1]=np.fmax(sh[-1],np.where(keep,-np.log10(np.clip(AD.chance(Z2,c2,o)[0],1e-300,1)),np.nan))
    s01=np.array(s01); zv=bool(s01.std(ddof=1)==0)  # all 20 shuffles gave the same count: no spread to measure against (review issue #74)
    z=float('nan') if zv else (r01-s01.mean())/s01.std(ddof=1); det=bool((not zv) and r01>s01.max() and z>5)
    idx=np.nonzero(~np.isnan(sc))[0]; od=idx[np.argsort(-sc[idx],kind='stable')]; S=np.sort(np.concatenate([x[~np.isnan(x)] for x in sh])); kb=0
    for k in range(1,len(od)+1):
        if (len(S)-np.searchsorted(S,sc[od[k-1]],side='left'))/20<=.10*k: kb=k
    Cd=od[:kb]; Da.iloc[Cd][COLS].to_csv(out+'_candidates.csv',index=False)
    if not quiet:
        print(f'A: {len(rl)} words, {int((~np.isnan(p)).sum())} with a counterpart in B'); print(f'1 BORROWED WORDS: {len(L)} listed -> {out}_borrowed.csv'+('' if len(L)>=10 else '   (fewer than 10: treat as no finding)'))
        print(f'2 SHARED LAYER NOT EXPLAINED BY {len(known)} KNOWN SOURCE(S): {"DETECTED" if det else "not detected"}   (words explained and removed {int(expl.sum())}; at .01: {r01} words, shuffled mean {s01.mean():.1f}, highest {s01.max()}, {z:.1f} standard deviations)'+('   ZERO VARIANCE: every shuffle gave the same count, so no deviation can be stated and nothing is detected' if zv else ''))
        print(f'3 CANDIDATES: {len(Cd)} -> {out}_candidates.csv'); print('A LAYER IS CLAIMED' if _claim(z,Cd) else f'NO LAYER IS CLAIMED (a claim needs more than {CLAIM_Z:g} standard deviations in answer 2 and {CLAIM_N} candidates or more in answer 3: sections 136, 185)')
    return dict(borrowed=L,detected=det,claimed=_claim(z,Cd),claimed_strict=bool(det and len(Cd)>=10),z=float(z),zero_variance=zv,candidates=Cd,data=Da)
if __name__=='__main__':
    if '--cross' in _a[4:]: SEED_CROSS=True
    main(_a[2],_a[3],[x for x in _a[4:] if x not in ('--more','--cross')],_o,more='--more' in _a[4:])
