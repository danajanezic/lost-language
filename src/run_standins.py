"""Self-calibrated support, for small numbers of loans. FROZEN before running.
Problem: run_ancient.py found none of its sets because the levels (14.7 per language) came from modern languages with many loans.
New rule, no level to tune: replace a language by each of 39 unrelated far-away stand-ins and measure how well each stand-in fits the OTHER languages of the
set (sum of its pair scores). A language is supported if at most one stand-in fits as well or better (p <= .05). A set of three is found if all three are
supported; a larger set if at least three and at least half are. A pair score is the evidence of run_confirm5.py for that pair against shuffled meanings.
Modern-world meanings are left out. Meaning scores leave out loans from the donors listed in DROP.
TESTS
 1 false alarms, languages of run_confirm4.py: 40 far-apart sets, 40 sets of two sharing languages plus an outsider. GOAL 10 percent or fewer, each.
 2 the two ancient cases of run_ancient.py. Already seen, so only a check that the rule repairs the failure, not proof.
 3 NEW ancient case: Chinese loans (mostly about 100 to 1000 CE) in Japanese, Vietnamese, White Hmong and Tai-Kadai languages: 19 sets of three.
   Chinese is left out of the learning (model learned from English, French, Spanish, Russian, Arabic). GOAL found in 80 percent or more.
   With 40 controls: two of these languages plus an outsider. GOAL 10 percent or fewer.
python run_standins.py <ids cldf folder> <out prefix> <sets of run_confirm4> <sets of run_ancient>
RERUN after a loader fix, rules and goals unchanged: the survey writes some sounds as pairs ("ú/u"), and the first runs cut words there
(nearly all Hausa and Kanuri words, 29 percent of White Hmong and 7 percent of Indonesian)."""
import os,sys,itertools,collections; os.environ['OMP_NUM_THREADS']='1'
_ids,_out,_p4,_pa=sys.argv[1:5]; sys.argv=['x',_ids,_out]
import numpy as np,pandas as pd,multiprocessing as mp
import run_ancient as A, run_confirm4 as Q, run_confirm as C, run_shared2 as R2, run_shared as R1
from paths import EXT
import realdata as D
FA=A.FA; DROP=['Sanskrit','Pali','Spanish','Russian','Arabic','Chinese']; MODEL={'free':Q.TRAIN,'nochinese':['English','French','Spanish','Russian','Arabic']}; NPERM=40; N=39
TK=['Central Thai','Zhuang-Longzhou','Sui','Southern Kam','Mulam','Maonan']; FA.update({**{l:'Tai-Kadai' for l in TK},'Japanese':'Japonic','Vietnamese':'Austroasiatic','WhiteHmong':'Hmong-Mien'})
AREA={**{l:'S America' for l in ['Yagua','Chorote','Ese Ejja','Waorani','Aché','Yagán','Selknam','Qawasqar','Kunza','Gününa Küne','Lengua','Nivaclé','Maca','Araona','Chácobo','Panare',"De'kwana",'Sirionó','Trumai','Itonama','Cayuvava','Tehuelche','Muisca','Barí','Goajiro']},
 **{l:'N America' for l in ['Zuni','Karok','Tlingit','Tsimshian','Northern Haida','Nuu-chah-nulth','Bella Coola']},**{l:'Oceania' for l in ['Tongan','Maori','Rotuman','Rapa Nui','Marquesan','Tuamotuan']},
 **{l:'SE Asia' for l in ['Nyakur','Mlabri','Mang Ch','Phong','Lakkia','Qau Kelao','Hlai (Baoting variety)','Southern Kam','Bulang','Wa','Sui','Mulam','Maonan','Dehong','Chut (Ruc variety)']},**{l:'Caucasus' for l in ['Andi','Botlikh','Tindi','Karata','Chamalal','Bagvalal','Godoberi','Hinuq','Hunzib','Rutul','Tsakhur','Aghul','Kryz','Budukh','Khinalug','Tsova-Tush']},
 **{l:'Siberia' for l in ['Nenets','Khanty','Selkup','Mansi']}}
CASE_AREA={'Southeast Asia':{'SE Asia','Oceania'},'China':{'SE Asia','Oceania'},'Near East':{'Caucasus','Siberia'}}
def standins(ls,seed,areas=()):
    """39 languages from other families and other parts of the world than every language of the set"""
    no={AREA[l] for l in ls if l in AREA}|set(areas); f={FA[l] for l in ls}; p=[l for l in sorted(AREA) if AREA[l] not in no and FA[l] not in f and l not in ls]; r=np.random.default_rng([seed,39]); return [p[i] for i in r.permutation(len(p))[:N]]
def words():
    F=A.words(); P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str); modern=set(P[P.Semantic_field.str.contains('Modern',na=False)].Concepticon_ID.dropna()); P=P.set_index('ID'); W=pd.read_csv(EXT+'wold/forms.csv',dtype=str); o=[F]
    for l in ('Japanese','WhiteHmong'):
        w=W[(W.Language_ID==l)&W.Segments.notna()]; o.append(pd.DataFrame(dict(l=l,con=w.Parameter_ID.map(P.Concepticon_ID),mean=w.Parameter_ID.map(P.Name).str.replace('^the ','',regex=True),Form=[''.join(D.segs(s)) for s in w.Segments])).dropna())
    F=pd.concat(o,ignore_index=True); return F[~F.con.isin(modern)]
def pair(a):
    m,x,y=a; R2.LEAVE=[x,y,'Thai','Vietnamese']; one=lambda l:np.ones(len(C.lang(l)['L']),bool); p=R2.Pair(m,x,y,one(x),one(y),7,NPERM); s=lambda f,b: R2.stat(R2.lr(m,f,b),b) if len(b) else 0.
    o=s(p.x,p.bor); n=np.array([s(f,b) for f,b in p.null]); R2.RAW.clear(); return (o-n.mean())/max(n.std(),1.)
if __name__=='__main__':
    for m,tr in MODEL.items():
        R2.TAB[m]=R2.train_table(tr); R2.rates(); R2.LM[m]=R2.train_links(m,tr); R2.RAW.clear()
    f=R1.F[~R1.F.kind.isin(DROP)]; R2.RATE=f.assign(l=(f.kind!='native')*1.).groupby(['con','Language_ID']).l.mean().unstack(); R2.LG.clear(); C.F=words(); T=[]
    p=pd.read_csv(_p4); p=p[p.part=='new']
    for s in ('far apart','two plus outsider'): T+=[('1 modern controls',s,'free',tuple(l.split('+')),()) for l in p[p.sphere==s].langs]
    a=pd.read_csv(_pa); T+=[('2 ancient, seen',f'{q.part} {q.kind}','free',tuple(q.langs.split('+')),CASE_AREA[q.part]) for q in a[a.kind!='control'].itertuples()]
    ch=[('Japanese','Vietnamese',t) for t in TK]+[('Japanese','WhiteHmong',t) for t in TK]+[('Vietnamese','WhiteHmong',t) for t in TK]+[('Japanese','Vietnamese','WhiteHmong')]; T+=[('3 ancient, new','Chinese','nochinese',c,CASE_AREA['China']) for c in ch]
    r=np.random.default_rng(404); s=set(); pool=['Japanese','Vietnamese','WhiteHmong']+TK; out=[l for l in sorted(AREA) if AREA[l] in ('N America','S America','Caucasus')]
    while len(s)<40:
        x,y=sorted(str(v) for v in r.choice(pool,2,replace=False))
        if FA[x]!=FA[y]: s.add((x,y,str(r.choice(out))))
    T+=[('3 ancient, new','two plus outsider','nochinese',c,CASE_AREA['China']) for c in sorted(s)]; T=[t+(standins(t[3],i,t[4]),) for i,t in enumerate(T)]; print('stand-ins per set',min(len(t[5]) for t in T),flush=True)
    need=set()
    for _,_,m,ls,_,st in T:
        need|={(m,)+tuple(sorted((x,y))) for x,y in itertools.combinations(ls,2) if FA[x]!=FA[y]}|{(m,)+tuple(sorted((x,y))) for x in st for y in ls}
    need=sorted(need); print(len(T),'sets',len(need),'pairs',flush=True)
    for l in {l for n in need for l in n[1:]}: C.lang(l)
    Z={}; 
    with mp.get_context('fork').Pool(2) as q:
        for i,(k,z) in enumerate(zip(need,q.imap(pair,need,chunksize=8))):
            Z[k]=z
            if i%200==199: pd.DataFrame([k+(z,) for k,z in Z.items()],columns=['model','a','b','z']).to_csv(_out+'_pairs.csv',index=False); print(i+1,flush=True)
    pd.DataFrame([k+(z,) for k,z in Z.items()],columns=['model','a','b','z']).to_csv(_out+'_pairs.csv',index=False); rows=[]
    for part,kind,m,ls,_,st in T:
        z=lambda x,y: Z.get((m,)+tuple(sorted((x,y))),0.); pv={}
        for x in ls: o=[y for y in ls if y!=x and FA[y]!=FA[x]]; me=sum(z(x,y) for y in o); pv[x]=(1+sum(sum(z(s_,y) for y in o)>=me for s_ in st))/(1+len(st))
        n=sum(v<=.05 for v in pv.values()); k=len(ls); rows.append(dict(part=part,kind=kind,langs='+'.join(ls),supported=n,found=n==k if k==3 else n>=max(3,k/2),p=' '.join(f'{l}:{v:.3f}' for l,v in pv.items()),pairs=' '.join(f'{x}~{y}:{z(x,y):.1f}' for x,y in itertools.combinations(ls,2) if FA[x]!=FA[y])))
    R=pd.DataFrame(rows); R.to_csv(_out+'_sets.csv',index=False); print(R.groupby(['part','kind'],sort=False).agg(sets=('found','size'),found=('found','sum'),supported=('supported','mean')).round(2).to_string()); print(R[R.part!='1 modern controls'][['kind','p','found']].to_string())
