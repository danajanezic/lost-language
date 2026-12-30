"""Explained or not, second rule, on pairs not yet seen. FROZEN, committed and pushed before running.
Section 220 missed on the "not explained" side: a non-source list reached a share of .10 to .14, which on lists of 7 to 10 words
is one word. Found on that table after the fact (31 of 31 both sides there, which counts for nothing): require two words.
RULE for a claimed pair: EXPLAINED by the candidate donor lists if the best candidate holds at least 2 more of the pair's shared
words than the best control list AND its share exceeds the best control's share by .15 or more. Otherwise NOT EXPLAINED.
TEST each claimed pair read twice: candidates A = Russian, Ukrainian, Polish, Bulgarian (source among them);
  candidates B = Hindi, Korean, Japanese, Basque (source not among them). CONTROL = German, Mandarin Chinese, Swedish, Latin.
  All donor lists from NorthEuraLex. Known source: English.
  GROUP 1, across collections: the claimed Russian pairs of the series (section 214), in spelling, never read with NorthEuraLex donors.
  GROUP 2, NorthEuraLex lists never used as ranked lists: Tundra Nenets, Kalmyk, Abkhaz, Southern Yukaghir, Central Siberian Yupik,
    Georgian, Kazakh; all 42 ordered pairs less Kalmyk-Kazakh and Abkhaz-Georgian both ways (local contact declared beforehand) = 38.
    Pairs not claimed are left out.
CHECKS Q1 with A at least 85 percent EXPLAINED. Q2 with B at least 85 percent NOT EXPLAINED. GOAL both, and at least 12 claimed
  pairs in all; fewer is VOID.
Declared: section 220 says at most half of such new pairs get claimed; a claimed pair of group 2 whose common words are not Russian
(Turkic words in Kalmyk or Georgian and Kazakh, say) counts as a miss of Q1; Southern Yukaghir is related to a list of section 220.
python run_margin2.py <ids cldf folder> <out prefix> <northeuralex cldf folder> <results folder>"""
import sys,os; _ids,_out,_nel,_res=sys.argv[1:5]
import find_layer as FL
import numpy as np,pandas as pd, realdata as D
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ip=pd.read_csv(_ids+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
    F=pd.read_csv(_nel+'/forms.csv',dtype=str,low_memory=False); L=pd.read_csv(_nel+'/languages.csv',dtype=str); P=pd.read_csv(_nel+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID; idn=L.set_index('Name').ID.to_dict()
    tmp=os.path.dirname(os.path.abspath(_out))+'/mar_tmp/'  # same lists as run_margin.py; os.makedirs(tmp,exist_ok=True)
    def sl(name):
        assert (il.Name==name).sum()==1,name; fn=tmp+'i_'+name.replace(' ','_').replace('(','').replace(')','')+'.csv'
        if not os.path.exists(fn): d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False)
        return fn
    def nl(name):
        assert name in idn,name; fn=tmp+'n_'+name.replace(' ','_').replace('(','').replace(')','')+'.csv'
        if not os.path.exists(fn):
            d=F[(F.Language_ID==idn[name])&F.Segments.notna()].copy(); d['meaning']=d.Parameter_ID.map(P); d=d.dropna(subset=['meaning']); d['form']=[''.join(D.segs(x)) for x in d.Segments]; d.drop_duplicates(['form','meaning'])[['form','meaning']].to_csv(fn,index=False)
        return fn
    a=pd.read_csv(_res+'/name_source.csv'); a=a[(a.truth=='Russian')&a.claimed]; C2=['Tundra Nenets','Kalmyk','Abkhaz','Southern Yukaghir','Central Siberian Yupik','Georgian','Kazakh']; bad=[{'Kalmyk','Kazakh'},{'Abkhaz','Georgian'}]
    A=['Russian','Ukrainian','Polish','Bulgarian']; B=['Hindi','Korean','Japanese','Basque']; CT=['German','Mandarin Chinese','Swedish','Latin']
    G=[('1 series pairs, NorthEuraLex donors',sl,list(zip(a.ranked,a.witness)),A,B,CT,sl('English')),('2 NorthEuraLex',nl,[(x,y) for x in C2 for y in C2 if x!=y and {x,y} not in bad],A,B,CT,nl('English'))]; assert len(G[1][2])==38
    out=[]
    for tag,lf,pairs,A,B,CT,en in G:
        cache={}
        for x,y in pairs:
            r=FL.main(lf(x),lf(y),[en],tmp+'o',quiet=True); ms=list(r['data'].iloc[r['candidates']].meaning.astype(str)); row=dict(group=tag,ranked=x,witness=y,candidates=len(ms),claimed=bool(r['claimed']))
            if r['claimed']:
                sh={}
                for d in A+B+CT:
                    if (x,d) not in cache: q=FL.main(lf(x),nl(d),[en],tmp+'o',quiet=True); cache[(x,d)]=set(q['data'].iloc[q['candidates']].meaning.astype(str))
                    sh[d]=sum(m in cache[(x,d)] for m in ms)/len(ms)
                n=len(ms); ct=max(sh[d] for d in CT); am=max(sh[d] for d in A); bm=max(sh[d] for d in B); row.update(control=round(ct,2),a_best=max(A,key=lambda d:sh[d]),b_best=max(B,key=lambda d:sh[d]),a_share=round(am,2),b_share=round(bm,2),a_words=round((am-ct)*n),b_words=round((bm-ct)*n)); row['a_explained']=bool(row['a_words']>=2 and am-ct>=.15-1e-9); row['b_explained']=bool(row['b_words']>=2 and bm-ct>=.15-1e-9)
            out.append(row); print(row,flush=True)
    o=pd.DataFrame(out); o.to_csv(_out+'_margin2.csv',index=False); pd.set_option('display.width',250); print(o.to_string(index=False)); c=o[o.claimed]; n=len(c)
    if n: print(c.groupby('group').apply(lambda d: pd.Series(dict(pairs=len(d),A_explained=int(d.a_explained.sum()),B_not=int((~d.b_explained.astype(bool)).sum())))).to_string())
    q1=int(c.a_explained.sum()) if n else 0; q2=int((~c.b_explained.astype(bool)).sum()) if n else 0
    print(f"claimed {n} of {len(o)} | Q1 {q1} of {n} | Q2 {q2} of {n} | GOAL {'VOID' if n<12 else 'MET' if q1/n>=.85 and q2/n>=.85 else 'MISSED'}"); print('DONE')
