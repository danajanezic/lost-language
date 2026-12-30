"""Does the lost-donor search know when to stay silent? FROZEN and committed before running.
Sections 59 to 64 asked for a good list in nearly every run, and missed. But in the runs that failed, the strict list was usually EMPTY, not wrong.
A method that lists a withheld donor's words where the two borrowers kept them close, and lists nothing where they did not, is usable "provided there
is enough data". That claim is different from the earlier ones (reliability when it speaks, not coverage) and is tested here by itself.
SEARCH, unchanged from section 61: one witness, general table, finer chance value against all the witness's words, list = Benjamini-Hochberg 10 percent.
RUNS, chosen by rule and not by hand: every ordered pair of languages of the World Loanword Database such that
  - both hold at least 40 words labelled with the same donor, donors being matched by the names in DON below;
  - neither language is Indo-European or a creole, and for a Malay donor neither is Austronesian (their own inherited words would resemble the donor);
  - the two are in different families (FAM below) and neither names the other in 5 or more of its loan labels;
  - the pair was not scored by any earlier section (DONE below).
A listed word counts as RIGHT if its label names a donor (by DON) that at least 5 of the witness's labels also name: a source the two share. Words
without a label count as wrong.
CHECKS over all runs together:
  R1 of the runs that list 10 words or more, at least 80 percent have 80 percent or more of the list right
  R2 at least a third of the runs list 10 words or more (staying silent everywhere must not pass)
  C  with the witness's meanings shuffled (seed 0), at most one run lists more than 5 words
GOAL: all three.
python run_reliable.py <ids cldf folder> <out prefix> x x"""
import sys; _or=sys.argv[2]
import run_withheld as H
from run_withheld import *
import adapt as AD, itertools
DON=['Arabic','Chinese','Spanish','Russian','English','French','Malay','Portuguese','Persian','Hindi','Latin','Dutch','German','Swahili','Hausa','Quechua','Turk','Mongol','Nahuatl']
FAM={'Archi':'ND','Bezhta':'ND','CeqWong':'AA','Vietnamese':'AA','Gawwada':'AfA','Hausa':'AfA','Iraqw':'AfA','TarifiytBerber':'AfA','Hawaiian':'AN','Indonesian':'AN','Malagasy':'AN','Takia':'AN','Qeqchi':'May','ZinacantanTzotzil':'May','MandarinChinese':'ST','Manange':'ST',
     'English':'IE','Dutch':'IE','OldHighGerman':'IE','Romanian':'IE','LowerSorbian':'IE','SeliceRomani':'IE','SeychellesCreole':'creole','Saramaccan':'creole'}
DONE='Yaqui-Otomi Wichi-Mapudungun ImbaburaQuechua-Qeqchi Sakha-Ket KildinSaami-Bezhta ZinacantanTzotzil-Kalina Swahili-Hausa Vietnamese-Japanese Yaqui-Wichi Yaqui-Qeqchi Otomi-Mapudungun Otomi-ImbaburaQuechua Wichi-Otomi Wichi-ZinacantanTzotzil Mapudungun-Yaqui Mapudungun-Qeqchi ImbaburaQuechua-ZinacantanTzotzil ImbaburaQuechua-Wichi ZinacantanTzotzil-Otomi Sakha-KildinSaami Sakha-Bezhta Ket-KildinSaami Ket-Bezhta Swahili-Kanuri Swahili-TarifiytBerber TarifiytBerber-Hausa Yaqui-ImbaburaQuechua Yaqui-ZinacantanTzotzil Otomi-Qeqchi Wichi-Qeqchi Mapudungun-ImbaburaQuechua Mapudungun-ZinacantanTzotzil CeqWong-Malagasy Archi-Swahili WhiteHmong-Vietnamese Kanuri-TarifiytBerber Hawaiian-Japanese Hawaiian-Hausa Hawaiian-Swahili Japanese-Swahili Archi-Sakha Archi-KildinSaami'.split()
DONE={frozenset(x.split('-')) for x in DONE}
if __name__=='__main__':
    R2.TAB[M]=R2.train_table(T.MODEL[M]); P_,g_=R2.TAB[M][0],R2.TAB[M][1]; P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str).set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    langs=sorted(set(Wall.Language_ID)); cache={l:H.words(l,P,Wall,Ball) for l in langs if FAM.get(l) not in ('IE','creole')}
    cnt={l:{d:int(cache[l][0].label.str.contains(d).sum()) for d in DON} for l in cache}; names={l:int(0) for l in cache}; runs=[]
    for a,b in itertools.permutations(sorted(cache),2):
        if frozenset((a,b)) in DONE or (FAM.get(a,a)==FAM.get(b,b)): continue
        if cache[a][0].label.str.contains(b[:5]).sum()>=5 or cache[b][0].label.str.contains(a[:5]).sum()>=5: continue
        sh=[d for d in DON if cnt[a][d]>=40 and cnt[b][d]>=40 and not (d=='Malay' and 'AN' in (FAM.get(a),FAM.get(b)))]
        if sh: runs.append((a,b,sh))
    print(len(runs),'runs chosen by the rule',flush=True); out=[]
    for rec,wit,sh in runs:
        Wd,RA,rl=cache[rec]; Wp,A,la=cache[wit]; lab=Wd.label.values; shared=[d for d in DON if cnt[wit][d]>=5]; right=np.array([any(d in x for d in shared) for x in lab]); ac=Wp.con.values
        p,_=AD.adapted(RA,rl,Wd.con.values,A,la,ac,P_,g_,adapt=False); L,m=AD.bh(p); ps,_=AD.adapted(RA,rl,Wd.con.values,A,la,np.random.default_rng(0).permutation(ac),P_,g_,adapt=False); Ls,_=AD.bh(ps); k=len(L); s=float(right[L].mean()) if k else float('nan')
        print(f'{rec} against {wit} (shared: {"+".join(sh)}): list {k}'+(f', right {int(right[L].sum())} ({s:.2f})' if k else '')+f' | shuffled {len(Ls)}'+('' if k<10 else ' | wrong: '+'; '.join(f'{Wd.Form[i]} [{lab[i] or "-"}]' for i in L[~right[L]][:6])),flush=True)
        out.append(dict(recipient=rec,witness=wit,shared='+'.join(sh),ranked=m,listed=k,right=int(right[L].sum()) if k else 0,share=round(s,3) if k else None,shuffled_list=len(Ls)))
    D_=pd.DataFrame(out); D_.to_csv(_or+'_reliable.csv',index=False); sp=D_[D_.listed>=10]; r1=float((sp.share>=.8).mean()) if len(sp) else 0.; r2=len(sp)/len(D_); c=int((D_.shuffled_list>5).sum())
    print(f'RUNS {len(D_)} | with a list of 10 or more: {len(sp)} ({r2:.2f}) | of those, 80% or more right: {int((sp.share>=.8).sum())} ({r1:.2f}) | runs with a shuffled list over 5: {c}'); print(f'R1 {"yes" if r1>=.8 else "no"} | R2 {"yes" if r2>=1/3 else "no"} | C {"yes" if c<=1 else "no"} | GOAL {"MET" if (r1>=.8 and r2>=1/3 and c<=1) else "NOT met"}')
