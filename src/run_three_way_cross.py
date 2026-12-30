"""Does the reading survive a donor list from another collection? Spanish, across collections. FROZEN, committed, pushed first.
Section 217 (Arabic layers of the loanword database, donor lists from NorthEuraLex) failed on the "explained" side; section 218
showed that the age of the layer was not the reason. That leaves the crossing of collections, or the Arabic list itself. Here the
crossing is tested alone, with a recent source for which the same-collection result is known (sections 214, 216):
PAIRS the seven lists of the loanword database with large Spanish layers (section 202: Yaqui, Imbabura Quechua, Mapudungun, Zinacantan
  Tzotzil, Wichi, Otomi, Q'eqchi'), each ranked against the next two in that order (14 ordered pairs). Known source: the database's
  English list. Pairs not claimed are left out.
DONOR SET "WITH" (all from NorthEuraLex): Spanish, Portuguese, Catalan, Italian, French, Latin, German, Russian.
DONOR SET "WITHOUT" (NorthEuraLex): German, Russian, Finnish, Turkish, Mandarin Chinese, Hindi, Standard Arabic, Swedish.
READING as section 216: best donor's share under .30 = UNEXPLAINED; the single highest score NAMES the donor.
CHECKS Q1 WITH: at least 85 percent of the claimed pairs EXPLAINED. Q2 WITHOUT: at least 85 percent UNEXPLAINED.
  Q3 WITH: Spanish NAMED for at least 80 percent. GOAL all three.
Declared: if this passes, section 217's failure lies with the Arabic list or my choice of pairs there, not with crossing collections;
if it fails, donor lists must come from the pair's own collection. The seven lists were run against each other in section 202
(all claimed); they have not been run against any NorthEuraLex list.
python run_three_way_cross.py <wold cldf folder> <out prefix> <northeuralex cldf folder> x"""
import sys,os; _wold,_out,_nel=sys.argv[1:4]; sys.argv=['x','/root/claude-science-work/claude-042486f3/.cache/span/ids/cldf/',_out,'x','x']
import find_layer as FL
import numpy as np,pandas as pd, realdata as D
if __name__=='__main__':
    P=pd.read_csv(_wold+'/parameters.csv',dtype=str).set_index('ID'); W=pd.read_csv(_wold+'/forms.csv',dtype=str)
    F=pd.read_csv(_nel+'/forms.csv',dtype=str,low_memory=False); L=pd.read_csv(_nel+'/languages.csv',dtype=str); NP=pd.read_csv(_nel+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID; idn=L.set_index('Name').ID.to_dict()
    tmp=os.path.dirname(os.path.abspath(_out))+'/twc_tmp/'; os.makedirs(tmp,exist_ok=True)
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
    C=['Yaqui','ImbaburaQuechua','Mapudungun','ZinacantanTzotzil','Wichi','Otomi','Qeqchi']; pairs=[(C[i],C[(i+k)%7]) for i in range(7) for k in (1,2)]; EN=[wl('English')]
    WITH={d:nl(d) for d in ('Spanish','Portuguese','Catalan','Italian','French','Latin','German','Russian')}
    WITHOUT={d:nl(d) for d in ('German','Russian','Finnish','Turkish','Mandarin Chinese','Hindi','Standard Arabic','Swedish')}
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
    o=pd.DataFrame(out); o.to_csv(_out+'_three_way_cross.csv',index=False); pd.set_option('display.width',260); print(o.to_string(index=False)); c=o[o.claimed]; n=len(c)
    q1=int((c.with_share>=.30).sum()); q2=int((c.without_share<.30).sum()); q3=int((c.with_named=='Spanish').sum()); print(c.with_named.value_counts().to_dict())
    print(f"claimed {n} of {len(o)} | Q1 WITH: explained {q1} of {n} (needed 85 percent; lowest share {c.with_share.min()}, median {c.with_share.median()}) | Q2 WITHOUT: unexplained {q2} of {n} (needed 85 percent; highest share {c.without_share.max()}) | Q3 Spanish named {q3} of {n} (needed 80 percent) | GOAL {'MET' if n and q1/n>=.85 and q2/n>=.85 and q3/n>=.80 else 'MISSED'}"); print('DONE')
