"""Explained or not, by comparison with control lists instead of a fixed line. FROZEN, committed and pushed before running.
Section 219: no fixed line on the best donor's share fits every run; what separated "source offered" from "not offered" was the
comparison. Recounted from the saved tables of sections 216 to 219 (no new run): MARGIN = the best candidate donor's share of a pair's
shared words minus the best share among source-less lists. MARGIN of .10 or more: 53 of 53, 18 of 18 and 14 of 14 pairs with the
source offered (sections 216, 218, 219), 11 of 17 for Arabic through a modern standard list (section 217).
RULE for a claimed pair, a set of CANDIDATE donor lists and a fixed panel of CONTROL lists that cannot be the source: the layer is
EXPLAINED by the candidates if MARGIN is .10 or more, otherwise NOT EXPLAINED by them.
TEST two groups, each pair read twice, once with candidates that include the source (A) and once with candidates that do not (B):
  GROUP 1, across collections: the 25 claimed Spanish pairs of the series (section 214), in spelling, with donor lists from
    NorthEuraLex, in sounds. A = Spanish, Portuguese, Italian, French. B = Turkish, Hindi, Finnish, Standard Arabic.
    CONTROL = German, Russian, Mandarin Chinese, Swedish. Known source: the series' English list.
  GROUP 2, new pairs in NorthEuraLex: Chukchi, Nivkh, Nanai, Northern Yukaghir, Buryat, Northern Khanty, Aleut, each ranked against
    the next two in that order (14 pairs of seven families), whose common layer can only be Russian. Known source English.
    A = Russian, Ukrainian, Polish, Bulgarian. B = Turkish, Hindi, Standard Arabic, Korean. CONTROL = German, Mandarin Chinese,
    Swedish, Latin. Pairs not claimed are left out.
CHECKS Q1 with candidates A at least 85 percent of the claimed pairs EXPLAINED. Q2 with candidates B at least 85 percent NOT EXPLAINED.
  GOAL both.
Declared: the .10 was read off sections 216 to 219; group 1's pairs are known but have never met a NorthEuraLex list, and spelling
against sounds is the hardest crossing tried; group 2's pairs have not been run at all, and some may share words of local contact
(Chukchi with Yupik-like neighbours, Nanai with Buryat) that no candidate holds, which would count as a miss of Q1.
python run_margin.py <ids cldf folder> <out prefix> <northeuralex cldf folder> <results folder>"""
import sys,os; _ids,_out,_nel,_res=sys.argv[1:5]
import find_layer as FL
import numpy as np,pandas as pd, realdata as D
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ip=pd.read_csv(_ids+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
    F=pd.read_csv(_nel+'/forms.csv',dtype=str,low_memory=False); L=pd.read_csv(_nel+'/languages.csv',dtype=str); P=pd.read_csv(_nel+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID; idn=L.set_index('Name').ID.to_dict()
    tmp=os.path.dirname(os.path.abspath(_out))+'/mar_tmp/'; os.makedirs(tmp,exist_ok=True)
    def sl(name):
        assert (il.Name==name).sum()==1,name; fn=tmp+'i_'+name.replace(' ','_').replace('(','').replace(')','')+'.csv'
        if not os.path.exists(fn): d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False)
        return fn
    def nl(name):
        assert name in idn,name; fn=tmp+'n_'+name.replace(' ','_').replace('(','').replace(')','')+'.csv'
        if not os.path.exists(fn):
            d=F[(F.Language_ID==idn[name])&F.Segments.notna()].copy(); d['meaning']=d.Parameter_ID.map(P); d=d.dropna(subset=['meaning']); d['form']=[''.join(D.segs(x)) for x in d.Segments]; d.drop_duplicates(['form','meaning'])[['form','meaning']].to_csv(fn,index=False)
        return fn
    a=pd.read_csv(_res+'/name_source.csv'); a=a[(a.truth=='Spanish')&a.claimed]; C2=['Chukchi','Nivkh','Nanai','Northern Yukaghir','Buryat','Northern Khanty','Aleut']
    G=[('1 series pairs, NorthEuraLex donors',sl,list(zip(a.ranked,a.witness)),['Spanish','Portuguese','Italian','French'],['Turkish','Hindi','Finnish','Standard Arabic'],['German','Russian','Mandarin Chinese','Swedish'],sl('English')),
       ('2 NorthEuraLex',nl,[(C2[i],C2[(i+k)%7]) for i in range(7) for k in (1,2)],['Russian','Ukrainian','Polish','Bulgarian'],['Turkish','Hindi','Standard Arabic','Korean'],['German','Mandarin Chinese','Swedish','Latin'],nl('English'))]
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
                ct=max(sh[d] for d in CT); row['control']=round(ct,2); row['a_best']=max(A,key=lambda d:sh[d]); row['a_share']=round(max(sh[d] for d in A),2); row['b_share']=round(max(sh[d] for d in B),2); row['a_margin']=round(row['a_share']-ct,2); row['b_margin']=round(row['b_share']-ct,2)
            out.append(row); print(row,flush=True)
    o=pd.DataFrame(out); o.to_csv(_out+'_margin.csv',index=False); pd.set_option('display.width',250); print(o.to_string(index=False)); c=o[o.claimed]; g=c.groupby('group').apply(lambda d: pd.Series(dict(pairs=len(d),A_explained=int((d.a_margin>=.10).sum()),B_not=int((d.b_margin<.10).sum())))); print(g.to_string())
    q1=int((c.a_margin>=.10).sum()); q2=int((c.b_margin<.10).sum()); n=len(c)
    print(f"claimed {n} of {len(o)} | Q1 A explained {q1} of {n} = {q1/n:.2f} (needed .85) | Q2 B not explained {q2} of {n} = {q2/n:.2f} (needed .85) | GOAL {'MET' if q1/n>=.85 and q2/n>=.85 else 'MISSED'}"); print('DONE')
