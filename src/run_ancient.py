"""Ancient contact with a known answer. The model, levels and scores are those of run_confirm5.py; nothing is tuned here. FROZEN before running.
Meanings of the modern world (survey field 'Modern world') are left out everywhere.
A. SOUTHEAST ASIA. Hidden donor: Sanskrit and Pali (borrowed from about 2,000 to 600 years ago). Sets of three: a Tai language, an Austroasiatic language long
   under Indian influence (Surin Khmer or Nyakur) and Indonesian: 7 x 2 = 14 sets. Known complication: Thai and Khmer also borrowed from each other, and
   Nyakur borrowed from Thai, so a pair can share words without Sanskrit. That is why every language must have support.
   Controls (40): the same slots filled with languages of the same families without that influence, or with a far-away language in place of Indonesian.
B. ANCIENT NEAR EAST. Hidden donor: Akkadian (about 2500 to 500 BCE). One main set: Sumerian, Elamite, Hittite, Ancient Aramaic. One wider set adds Ancient Greek,
   Armenian and Avestan. Known complications: Aramaic is related to Akkadian; loans also ran from Sumerian to Akkadian; Hittite has Hurrian loans.
   Controls (40): one of the four with three far-away languages.
Rule: three languages, pooled evidence above 8.1 and every language above 14.7. Four or more: pooled above 9.7 and at least half, and at least three, above 14.7.
GOALS: A found in 80 percent or more of the 14 sets; B main set found; 10 percent or fewer of the controls of each; at least half of the reported links in found
sets really go back to the hidden donor (checked by hand). Word lists: IDS; Indonesian from WOLD (loan labels not used); Sumerian from ePSD2 (single words
attested 5 times or more whose gloss equals an IDS meaning). In the Aramaic list the sign used for the throat sound ayin is read as a glottal stop.
python run_ancient.py <ids cldf folder> <out prefix>
RERUN after a loader fix, rules and goals unchanged: the survey writes some sounds as pairs ("ú/u"), and the first runs cut words there
(nearly all Hausa and Kanuri words, 29 percent of White Hmong and 7 percent of Indonesian)."""
import os,sys,json,re,itertools,collections; os.environ['OMP_NUM_THREADS']='1'
_ids,_out=sys.argv[1:3]; sys.argv=['x',_ids,_out]
import numpy as np,pandas as pd,multiprocessing as mp
import run_confirm4 as Q, run_confirm as C, run_shared2 as R2, run_shared as R1, support as SU
from paths import EXT
import realdata as D
TAI=['Central Thai','Shan','Tai Khün','Tai Lü','Khamuang (Chiang Mai variety)','Southern Tai (Songkhla variety)','Thai (Korat variety)']; MK=['Surin Khmer','Nyakur']; NOTAI=['Hlai (Baoting variety)','Lakkia','Southern Kam','Sui','Mulam','Maonan']; NOMK=['Bulang','Wa','Phong','Mang Ch','Cuoi','Hanoi Vn']; ISL=['Tongan','Maori','Rotuman','Rapa Nui','Marquesan','Tuamotuan']
NE={'Sumerian':'Sumerian','Elamite':'Elamite','Hittite':'Indo-European','Ancient Aramaic':'Afroasiatic'}; WIDE={**NE,'Ancient Greek':'Indo-European','Armenian (Eastern variety)':'Indo-European','Avestan':'Indo-European'}
FA=Q.FAMI; FA.update({**{l:'Tai-Kadai' for l in TAI+NOTAI},**{l:'Austroasiatic' for l in MK+NOMK},'Indonesian':'Austronesian',**WIDE}); INDIC=['Sanskrit','Pali','Spanish','Russian','Arabic']
def words():
    P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str); modern=set(P[P.Semantic_field.str.contains('Modern',na=False)].Concepticon_ID.dropna()); Q.reload_forms(); F=C.F[['l','con','mean','Form']].copy()
    F.loc[F.l=='Ancient Aramaic','Form']=F.Form[F.l=='Ancient Aramaic'].str.replace('ʁ','ʔ')
    W=pd.read_csv(EXT+'wold/forms.csv',dtype=str); W=W[(W.Language_ID=='Indonesian')&W.Segments.notna()]; P=P.set_index('ID'); I=pd.DataFrame(dict(l='Indonesian',con=W.Parameter_ID.map(P.Concepticon_ID),mean=W.Parameter_ID.map(P.Name).str.replace('^the ','',regex=True),Form=[''.join(D.segs(s)) for s in W.Segments])).dropna()
    g=lambda x: re.sub(r'\(.*?\)|^the |^to ','',str(x).lower()).strip(); M=collections.defaultdict(set)
    for r in C.P.itertuples():
        for p in re.split('[,/;]',str(r.Name).lower()):
            if g(p): M[g(p)].add((r.Concepticon_ID,r.Name))
    S=[('Sumerian',c,m,x['cf']) for x in json.load(open(EXT+'epsd2_src.json')) if ' ' not in x['cf'] and int(x['freq'] or 0)>=5 for c,m in sorted(M.get(g(x['gw']),()),key=str)]; F=pd.concat([F,I,pd.DataFrame(S,columns=['l','con','mean','Form'])],ignore_index=True); return F[~F.con.isin(modern)&F.con.notna()]
def study(a):
    part,kind,ls,sd=a; R2.LEAVE=list(ls)+['Thai']; one=lambda l:np.ones(len(C.lang(l)['L']),bool); pr=[R2.Pair(Q.TAB,x,y,one(x),one(y),sd,Q.NP) for x,y in itertools.combinations(ls,2) if FA[x]!=FA[y]]; z,zp,zl=SU.evidence(Q.TAB,pr,Q.NP); rows=[]
    for p,po in Q.post(pr)[0]:
        for (i,j),v in zip(p.links,po):
            if v>=.7: X,Y=C.lang(p.a),C.lang(p.b); rows.append((part,kind,'+'.join(ls),p.a,X['Form'][p.ia[i]],p.b,Y['Form'][p.ib[j]],X['mean'][p.ia[i]],X['con'][p.ia[i]],float(v)))
    R2.RAW.clear(); n=sum(v>Q.LS for v in zl.values()); k=len(ls); return dict(part=part,kind=kind,langs='+'.join(ls),k=k,z=z,supported=n,weakest_language=min(zl.values()),each=' '.join(f'{l}:{v:.1f}' for l,v in zl.items()),pairs=' '.join(f'{l}:{v:.1f}' for l,v in zp.items()),links=len(rows),found=bool(z>(Q.L3 if k==3 else Q.L8) and (n==k if k==3 else n>=max(3,k/2)))),rows
if __name__=='__main__':
    R2.TAB[Q.TAB]=R2.train_table(Q.TRAIN); f=R1.F[~R1.F.kind.isin(INDIC)]; R2.RATE=f.assign(l=(f.kind!='native')*1.).groupby(['con','Language_ID']).l.mean().unstack(); R2.LM[Q.TAB]=R2.train_links(Q.TAB,Q.TRAIN); R2.RAW.clear(); R2.LG.clear(); C.F=words(); r=np.random.default_rng(2028)
    J=[('Southeast Asia','shared',(a,b,'Indonesian'),i) for i,(a,b) in enumerate(itertools.product(TAI,MK))]; s=set(); one=lambda v:str(r.choice(v))
    while len(s)<40:
        c=(one(NOTAI),one(NOMK),'Indonesian') if len(s)%2==0 else (one(NOTAI),one(NOMK),one(ISL)); s.add(c)
    J+=[('Southeast Asia','control',c,i) for i,c in enumerate(sorted(s))]; J+=[('Near East','shared',tuple(NE),0),('Near East','wider',tuple(WIDE),1)]; far=[['Zuni','Karok','Tlingit','Tsimshian','Northern Haida'],['Yagua','Chorote','Ese Ejja','Waorani','Aché'],ISL,['Hlai (Baoting variety)','Lakkia','Sui']]; s=set()
    while len(s)<40: s.add(tuple([one(sorted(NE))]+[one(far[i]) for i in sorted(r.choice(4,3,replace=False))]))
    J+=[('Near East','control',c,i) for i,c in enumerate(sorted(s))]
    for l in {l for j in J for l in j[2]}: C.lang(l)
    print({l:len(C.lang(l)['L']) for l in list(WIDE)+['Indonesian']+MK+TAI},flush=True)
    with mp.get_context('fork').Pool(2) as p: o=p.map(study,J,chunksize=1)
    R=pd.DataFrame([x for x,_ in o]); R.to_csv(_out+'_sets.csv',index=False); L=pd.DataFrame([y for _,q in o for y in q],columns=['part','kind','langs','a','word_a','b','word_b','meaning','con','prob']); L.to_csv(_out+'_links.csv',index=False)
    print(R.groupby(['part','kind'],sort=False).agg(sets=('z','size'),found=('found','sum'),zmed=('z','median'),weak=('weakest_language','median'),links=('links','sum')).round(1).to_string()); print(R[R.kind!='control'][['langs','z','each','pairs','links','found']].to_string())
