"""Naming the source among donor lists, in the third collection and against its closest relatives. FROZEN, committed, pushed first.
Section 214 (the series, in spelling): Spanish named in 24 of 25 pairs, Russian in 7 of 9. Here the same procedure in NorthEuraLex
(sounds), for the Russian layer of section 210, with Russian's closest relatives among the donors.
PAIRS the 20 ordered pairs among the five cases of section 210 (Komi-Permyak, Itelmen, Sakha, Evenki, Ket), five unrelated families.
  Known source English only; Russian is not given as known and no pair is run against it except as one donor among twelve.
DONORS Russian, Ukrainian, Belarusian, Polish, Czech, Slovak, Bulgarian, Croatian, Slovene, German, Tatar, Finnish.
PROCEDURE as section 214: a donor's score is the number of the pair's candidate meanings that are also candidate meanings of the ranked
  list against that donor; NAMED = the single highest; a tie names nothing. A pair not claimed is left out and reported.
CHECK Russian is NAMED for at least 80 percent of the claimed pairs. That is the GOAL.
Declared: Ukrainian and Belarusian are very close to Russian, closer than Portuguese is to Spanish, and may tie with it; the five
lists were seen in section 210 with Russian known and withheld, not under this procedure.
python run_name_source_nel.py <northeuralex cldf folder> <out prefix> x x"""
import sys,os,itertools; _nel,_out=sys.argv[1:3]; sys.argv=['x','/root/claude-science-work/claude-042486f3/.cache/span/ids/cldf/',_out,'x','x']
import find_layer as FL
import numpy as np,pandas as pd, realdata as D
if __name__=='__main__':
    F=pd.read_csv(_nel+'/forms.csv',dtype=str,low_memory=False); L=pd.read_csv(_nel+'/languages.csv',dtype=str); P=pd.read_csv(_nel+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
    tmp=os.path.dirname(os.path.abspath(_out))+'/nsn_tmp/'; os.makedirs(tmp,exist_ok=True); idn=L.set_index('Name').ID.to_dict()
    def lst(name):
        assert name in idn,name; fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'
        if not os.path.exists(fn):
            d=F[(F.Language_ID==idn[name])&F.Segments.notna()].copy(); d['meaning']=d.Parameter_ID.map(P); d=d.dropna(subset=['meaning']); d['form']=[''.join(D.segs(x)) for x in d.Segments]; d.drop_duplicates(['form','meaning'])[['form','meaning']].to_csv(fn,index=False)
        return fn
    C=['Komi-Permyak','Itelmen','Sakha','Evenki','Ket']; DON=['Russian','Ukrainian','Belarusian','Polish','Czech','Slovak','Bulgarian','Croatian','Slovene','German','Tatar','Finnish']; EN=[lst('English')]; cache={}; out=[]
    def dm(x,d):
        if (x,d) not in cache: r=FL.main(lst(x),lst(d),EN,tmp+'o',quiet=True); cache[(x,d)]=set(r['data'].iloc[r['candidates']].meaning.astype(str))
        return cache[(x,d)]
    for x,y in itertools.permutations(C,2):
        r=FL.main(lst(x),lst(y),EN,tmp+'o',quiet=True); ms=list(r['data'].iloc[r['candidates']].meaning.astype(str)); row=dict(ranked=x,witness=y,candidates=len(ms),claimed=bool(r['claimed']))
        if r['claimed']:
            sc={d:sum(m in dm(x,d) for m in ms) for d in DON}; top=max(sc.values()); first=[d for d in DON if sc[d]==top]; row['named']=first[0] if len(first)==1 and top>0 else 'none'; row['right']=bool(row['named']=='Russian'); row['scores']=' '.join(f'{d}:{sc[d]}' for d in sorted(sc,key=sc.get,reverse=True)[:4])
        out.append(row); print(row,flush=True)
    o=pd.DataFrame(out); o.to_csv(_out+'_name_source_nel.csv',index=False); pd.set_option('display.width',250); print(o.to_string(index=False)); c=o[o.claimed]; n=int(c.right.sum())
    print(c.named.value_counts().to_dict()); print(f"claimed {len(c)} of {len(o)} | Russian named {n} of {len(c)} (needed 80 percent) | GOAL {'MET' if len(c) and n/len(c)>=.8 else 'MISSED'}"); print('DONE')
