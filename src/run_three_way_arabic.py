"""The three-way reading on an older source and across collections: Arabic. FROZEN, committed and pushed before running.
Sections 214 to 216 tested naming and "unexplained" on Spanish and Russian, recent sources. Here the layer is Arabic, medieval, in
lists of the World Loanword Database, where no Arabic list exists; the donor lists that could explain it come from another collection
(NorthEuraLex), in another team's transcription. Nothing of this has been run.
PAIRS both directions of ten pairs of unrelated lists that sections 203, 206 and 208 found to share Arabic words: Swahili with Kanuri,
  Hausa with Kanuri, Hausa with Swahili, Indonesian with Swahili, Bezhta with Swahili, Archi with Hausa, Hausa with Indonesian, Bezhta
  with Indonesian, Indonesian with Kanuri, Archi with Swahili. Known source: the database's English list. Pairs not claimed are left out.
DONOR SET "WITHOUT" (no Semitic list, no list known as a borrower of Arabic): Dutch, Japanese, Thai, Mandarin Chinese, Vietnamese, Old
  High German, Hawaiian, Mapudungun (the database's lists).
DONOR SET "WITH": Standard Arabic, Modern Hebrew, Western Farsi, Turkish, Hindi (NorthEuraLex), and Dutch, Japanese, Thai, Mandarin
  Chinese (the database). Hebrew is Arabic's sister; Persian, Turkish and Hindi are themselves heavy borrowers of Arabic.
READING as sections 214 and 216: a donor's score is the number of the pair's candidate meanings under which the ranked list's word is
  also a candidate against that donor; best share under .30 = UNEXPLAINED; the single highest score NAMES the donor.
CHECKS Q1 with the set WITHOUT, at least 85 percent of the claimed pairs UNEXPLAINED. Q2 with the set WITH, at least 85 percent
  EXPLAINED. Q3 with the set WITH, Standard Arabic NAMED for at least 70 percent. GOAL all three.
Declared: Q3 is the hard one and may fail truthfully: Bezhta, Archi and Indonesian took many of their Arabic words through Persian,
Avar or Malay, and Persian, Turkish and Hindi hold the same words; a pair for which Persian comes first is counted against the goal.
The two collections write sounds by different conventions, which may lower every score.
python run_three_way_arabic.py <wold cldf folder> <out prefix> <northeuralex cldf folder> x"""
import sys,os; _wold,_out,_nel=sys.argv[1:4]; sys.argv=['x','/root/claude-science-work/claude-042486f3/.cache/span/ids/cldf/',_out,'x','x']
import find_layer as FL
import numpy as np,pandas as pd, realdata as D
if __name__=='__main__':
    P=pd.read_csv(_wold+'/parameters.csv',dtype=str).set_index('ID'); W=pd.read_csv(_wold+'/forms.csv',dtype=str)
    F=pd.read_csv(_nel+'/forms.csv',dtype=str,low_memory=False); L=pd.read_csv(_nel+'/languages.csv',dtype=str); NP=pd.read_csv(_nel+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID; idn=L.set_index('Name').ID.to_dict()
    tmp=os.path.dirname(os.path.abspath(_out))+'/twa_tmp/'; os.makedirs(tmp,exist_ok=True)
    def wl(l):
        fn=tmp+'w_'+l+'.csv'
        if not os.path.exists(fn):
            d=W[(W.Language_ID==l)&W.Segments.notna()].copy(); assert len(d),l; d['meaning']=d.Parameter_ID.map(P.Concepticon_ID); d=d.dropna(subset=['meaning']); d['form']=[''.join(D.segs(x)) for x in d.Segments]; d.drop_duplicates(['form','meaning'])[['form','meaning']].to_csv(fn,index=False)
        return fn
    def nl(name):
        fn=tmp+'n_'+name.replace(' ','_')+'.csv'
        if not os.path.exists(fn):
            d=F[(F.Language_ID==idn[name])&F.Segments.notna()].copy(); d['meaning']=d.Parameter_ID.map(NP); d=d.dropna(subset=['meaning']); d['form']=[''.join(D.segs(x)) for x in d.Segments]; d.drop_duplicates(['form','meaning'])[['form','meaning']].to_csv(fn,index=False)
        return fn
    U=[('Swahili','Kanuri'),('Hausa','Kanuri'),('Hausa','Swahili'),('Indonesian','Swahili'),('Bezhta','Swahili'),('Archi','Hausa'),('Hausa','Indonesian'),('Bezhta','Indonesian'),('Indonesian','Kanuri'),('Archi','Swahili')]
    pairs=[p for a,b in U for p in ((a,b),(b,a))]; EN=[wl('English')]
    WITHOUT={d:wl(d) for d in ('Dutch','Japanese','Thai','MandarinChinese','Vietnamese','OldHighGerman','Hawaiian','Mapudungun')}
    WITH={**{d:nl(d) for d in ('Standard Arabic','Modern Hebrew','Western Farsi','Turkish','Hindi')},**{d:wl(d) for d in ('Dutch','Japanese','Thai','MandarinChinese')}}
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
    o=pd.DataFrame(out); o.to_csv(_out+'_three_way_arabic.csv',index=False); pd.set_option('display.width',260); print(o.to_string(index=False)); c=o[o.claimed]; n=len(c)
    q1=int((c.without_share<.30).sum()); q2=int((c.with_share>=.30).sum()); q3=int((c.with_named=='Standard Arabic').sum()); print(c.with_named.value_counts().to_dict())
    print(f"claimed {n} of {len(o)} | Q1 WITHOUT: unexplained {q1} of {n} (needed 85 percent) | Q2 WITH: explained {q2} of {n} (needed 85 percent) | Q3 Arabic named {q3} of {n} (needed 70 percent) | GOAL {'MET' if n and q1/n>=.85 and q2/n>=.85 and q3/n>=.70 else 'MISSED'}"); print('DONE')
