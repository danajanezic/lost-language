"""The explained-or-unexplained reading on an older layer, within one collection. FROZEN, committed and pushed before running.
Section 217: with an Arabic list taken from another collection, pairs sharing Arabic words stayed "unexplained" even with the source
given. Two things differed from section 216 at once: the age of the layer and the collection of the donor list. Here only the age
differs: pairs and donors are all from NorthEuraLex.
PAIRS ranked = Lezgian, Avar, Dargwa, Lak, Chechen, Tsez (Nakh-Daghestanian); witness = Hindi, Burushaski, Northern Uzbek, Northern
  Pashto: 24 pairs of unrelated lists, far apart, whose common words can only be the Arabic and Persian vocabulary of the Islamic
  world (with Turkic for Uzbek). Known sources English and Russian. Pairs not claimed are left out.
DONOR SET "WITHOUT": German, Swedish, Latin, Mandarin Chinese, Finnish, Khalkha Mongolian, Korean, Tamil.
DONOR SET "WITH": Standard Arabic, Western Farsi, Turkish, Tatar, and German, Swedish, Latin, Mandarin Chinese.
READING as section 216: best donor's share of the pair's candidate words under .30 = UNEXPLAINED, otherwise EXPLAINED.
CHECKS Q1 with the set WITHOUT, at least 85 percent of the claimed pairs UNEXPLAINED. Q2 with the set WITH, at least 85 percent
  EXPLAINED. GOAL both. REPORTED which list is named.
Declared: the layer has several sources at once (Arabic, Persian, Turkic), so no single list is "the" source and naming is only
reported; Persian and Turkish hold the Arabic words too and may come first. None of these pairs has been run.
python run_three_way_nel.py <northeuralex cldf folder> <out prefix> x x"""
import sys,os; _nel,_out=sys.argv[1:3]; sys.argv=['x','/root/claude-science-work/claude-042486f3/.cache/span/ids/cldf/',_out,'x','x']
import find_layer as FL
import numpy as np,pandas as pd, realdata as D
if __name__=='__main__':
    F=pd.read_csv(_nel+'/forms.csv',dtype=str,low_memory=False); L=pd.read_csv(_nel+'/languages.csv',dtype=str); NP=pd.read_csv(_nel+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID; idn=L.set_index('Name').ID.to_dict()
    tmp=os.path.dirname(os.path.abspath(_out))+'/twn_tmp/'; os.makedirs(tmp,exist_ok=True)
    def wl(name):
        assert name in idn,name; fn=tmp+'n_'+name.replace(' ','_')+'.csv'
        if not os.path.exists(fn):
            d=F[(F.Language_ID==idn[name])&F.Segments.notna()].copy(); d['meaning']=d.Parameter_ID.map(NP); d=d.dropna(subset=['meaning']); d['form']=[''.join(D.segs(x)) for x in d.Segments]; d.drop_duplicates(['form','meaning'])[['form','meaning']].to_csv(fn,index=False)
        return fn
    pairs=[(a,b) for a in ('Lezgian','Avar','Dargwa','Lak','Chechen','Tsez') for b in ('Hindi','Burushaski','Northern Uzbek','Northern Pashto')]; EN=[wl('English'),wl('Russian')]
    WITHOUT={d:wl(d) for d in ('German','Swedish','Latin','Mandarin Chinese','Finnish','Khalkha Mongolian','Korean','Tamil')}
    WITH={d:wl(d) for d in ('Standard Arabic','Western Farsi','Turkish','Tatar','German','Swedish','Latin','Mandarin Chinese')}
    cache={}; out=[]
    def dm(x,d,f):
        if (x,d) not in cache: q=FL.main(wl(x),f,EN,tmp+'o',quiet=True); cache[(x,d)]=set(q['data'].iloc[q['candidates']].meaning.astype(str))
        return cache[(x,d)]
    for x,y in pairs:
        r=FL.main(wl(x),wl(y),EN,tmp+'o',quiet=True); ms=list(r['data'].iloc[r['candidates']].meaning.astype(str)); row=dict(ranked=x,witness=y,candidates=len(ms),claimed=bool(r['claimed']))
        if r['claimed']:
            for tag,S in (('without',WITHOUT),('with',WITH)):
                sc={d:sum(m in dm(x,d,f) for m in ms) for d,f in S.items() if d not in (x,y)}; top=max(sc.values()); first=[d for d in sc if sc[d]==top]
                row[tag+'_share']=round(top/len(ms),2); row[tag+'_named']=first[0] if len(first)==1 and top>0 else 'none'; row[tag+'_scores']=' '.join(f'{d}:{sc[d]}' for d in sorted(sc,key=sc.get,reverse=True)[:4])
        out.append(row); print(row,flush=True)
    o=pd.DataFrame(out); o.to_csv(_out+'_three_way_nel.csv',index=False); pd.set_option('display.width',260); print(o.to_string(index=False)); c=o[o.claimed]; n=len(c)
    q1=int((c.without_share<.30).sum()); q2=int((c.with_share>=.30).sum()); print(c.with_named.value_counts().to_dict())
    print(f"claimed {n} of {len(o)} | Q1 WITHOUT: unexplained {q1} of {n} (needed 85 percent; highest share {c.without_share.max()}) | Q2 WITH: explained {q2} of {n} (needed 85 percent; lowest share {c.with_share.min()}, median {c.with_share.median()}) | GOAL {'MET' if n and q1/n>=.85 and q2/n>=.85 else 'MISSED'}"); print('DONE')
