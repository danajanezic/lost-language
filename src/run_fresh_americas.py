"""Whole chain on lists never touched: claim, then explained or not. FROZEN, committed and pushed before running.
The nine American lists of the series that no script or table of this repository names: Yuwana, Ninam (Shirishana variety), Baure,
Mashco Piro, Yavitero, Ese Ejja (Huarayo), Pacahuara, Canela, Upper Chehalis (six families). All ordered pairs of different families.
A claimed pair's common layer should be Spanish or Portuguese. RULE of section 222, unchanged (share over meanings the donor list
contains, 5 or more present; EXPLAINED at .15 and two words above the best control list). Donor lists from the series.
A = Spanish, Portuguese, Italian, French. B = Central Thai, Hausa, Hawaiian, Russian. CONTROL = German, Swedish, Welsh, Polish.
Known source: English.
CHECKS over claimed pairs with a reading: Q1 with A at least 85 percent EXPLAINED. Q2 with B at least 85 percent NOT EXPLAINED.
  GOAL both, with at least 10 such pairs; fewer is VOID.
Declared: I do not know how much Spanish or Portuguese these lists hold; several are of little-contacted peoples, so few claims and a
void result are likely. Baure, Pacahuara and Ese Ejja are neighbours in Bolivia and may share local words no donor holds, which would
count as misses of Q1. Upper Chehalis is in North America and should share nothing with the rest.
python run_fresh_americas.py <ids cldf folder> <out prefix> <northeuralex cldf folder> x"""
import sys,os; _ids,_out,_nel=sys.argv[1:4]
import find_layer as FL
import numpy as np,pandas as pd, realdata as D
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ip=pd.read_csv(_ids+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
    F=pd.read_csv(_nel+'/forms.csv',dtype=str,low_memory=False); L=pd.read_csv(_nel+'/languages.csv',dtype=str); P=pd.read_csv(_nel+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID; idn=L.set_index('Name').ID.to_dict()
    tmp=os.path.dirname(os.path.abspath(_out))+'/fa_tmp/'; os.makedirs(tmp,exist_ok=True); MS={}
    def sl(name):
        assert (il.Name==name).sum()==1,name; fn=tmp+'i_'+name.replace(' ','_').replace('(','').replace(')','')+'.csv'
        if not os.path.exists(fn): d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False)
        if name not in MS: MS[name]=set(pd.read_csv(fn,dtype=str).meaning)
        return fn
    def nl(name):
        assert name in idn,name; fn=tmp+'n_'+name.replace(' ','_').replace('(','').replace(')','')+'.csv'
        if not os.path.exists(fn):
            d=F[(F.Language_ID==idn[name])&F.Segments.notna()].copy(); d['meaning']=d.Parameter_ID.map(P); d=d.dropna(subset=['meaning']); d['form']=[''.join(D.segs(x)) for x in d.Segments]; d.drop_duplicates(['form','meaning'])[['form','meaning']].to_csv(fn,index=False)
        return fn
    U=['Yuwana','Ninam (Shirishana variety)','Baure','Mashco Piro','Yavitero','Ese Ejja (Huarayo)','Pacahuara','Canela','Upper Chehalis']; fam=il.set_index('Name').Family.to_dict()
    p1=[(x,y) for x in U for y in U if x!=y and fam[x]!=fam[y]]; B=['Central Thai','Hausa','Hawaiian','Russian']; CT=['German','Swedish','Welsh','Polish']; en=sl('English'); nl=sl
    G=[('fresh Americas',p1,['Spanish','Portuguese','Italian','French'])]; print(len(p1),flush=True)
    out=[]; cache={}
    for tag,pairs,A in G:
        for x,y in pairs:
            r=FL.main(nl(x),nl(y),[en],tmp+'o',quiet=True); ms=list(r['data'].iloc[r['candidates']].meaning.astype(str)); row=dict(group=tag,ranked=x,witness=y,candidates=len(ms),claimed=bool(r['claimed']))
            if r['claimed']:
                st={}
                for d in A+B+CT:
                    if (x,d) not in cache: q=FL.main(nl(x),sl(d),[en],tmp+'o',quiet=True); cache[(x,d)]=set(q['data'].iloc[q['candidates']].meaning.astype(str))
                    pr=[m for m in ms if m in MS[d]]; st[d]=(len(pr),sum(m in cache[(x,d)] for m in pr))
                rd=lambda S: [d for d in S if st[d][0]>=5]; shr=lambda d: st[d][1]/st[d][0]; cs=max([shr(d) for d in rd(CT)],default=0.)
                for k,S in (('a',A),('b',B)):
                    ok=rd(S)
                    if not ok: row[k+'_reading']=False; continue
                    b=max(ok,key=shr); row.update({k+'_reading':True,k+'_best':b,k+'_present':st[b][0],k+'_held':st[b][1],k+'_share':round(shr(b),2),k+'_explained':bool(shr(b)-cs>=.15-1e-9 and st[b][1]-cs*st[b][0]>=2-1e-9)})
                row['control']=round(cs,2)
            out.append(row); print(row,flush=True)
    o=pd.DataFrame(out); o.to_csv(_out+'_fresh_americas.csv',index=False); pd.set_option('display.width',280); print(o.to_string(index=False))
    c=o[o.claimed&(o.get('a_reading')==True)&(o.get('b_reading')==True)] if 'a_reading' in o else o.iloc[:0]; n=len(c); q1=int(c.a_explained.astype(bool).sum()) if n else 0; q2=int((~c.b_explained.astype(bool)).sum()) if n else 0
    print(f"pairs {len(o)} | claimed {int(o.claimed.sum())} | with a reading {n} | Q1 {q1} of {n} | Q2 {q2} of {n} | GOAL {'VOID' if n<10 else 'MET' if q1/n>=.85 and q2/n>=.85 else 'MISSED'}"); print('DONE')
