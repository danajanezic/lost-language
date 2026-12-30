"""The coverage-counted rule of section 222, unchanged, on the loanword database's pairs. FROZEN, committed and pushed before running.
RULE exactly as in run_margin3.py: a donor's SHARE is HELD / PRESENT over the pair's shared words whose meaning the donor list contains
  (PRESENT under 5: no reading); EXPLAINED by a set of donor lists if the best SHARE in the set is at least .15 above the best control
  SHARE and that donor's HELD is at least 2 more than the best control SHARE times its PRESENT.
GROUP 1, Spanish, a crossing not tried: the 14 claimed pairs of section 219 (loanword database, sounds) with donor lists from the
  series (spelling). A = Spanish, Portuguese, Italian, French. B = Central Thai, Hausa, Hawaiian, Russian.
  CONTROL = German, Swedish, Welsh, Polish.
GROUP 2, Arabic, the hardest case on record: the claimed pairs of section 217 less Hausa with Kanuri both ways (wrongly chosen there)
  = 15, with donor lists from NorthEuraLex. Section 217 found only 2 of 17 explained at the fixed .30 line, and review #115 pointed out
  that Arabic ranked first on pairs that missed that line. A = Standard Arabic, Western Farsi, Turkish. B = Finnish, Korean, Japanese,
  Russian. CONTROL = German, Swedish, Mandarin Chinese, Latin.
Known source in both: the loanword database's English list.
CHECKS over claimed pairs with a reading both ways: Q1 with A at least 85 percent EXPLAINED. Q2 with B at least 85 percent NOT EXPLAINED.
  GOAL both in each group, and at least 10 pairs with a reading in each group (fewer: VOID).
Declared: the pairs of both groups have been run before with other donor lists or another rule; group 2's Arabic is a modern standard
list standing for the Arabic that was borrowed centuries ago; each group rests on six or seven ranked lists.
python run_margin4.py <ids cldf folder> <out prefix> <northeuralex cldf folder> <results folder> <wold folder>"""
import sys,os; _ids,_out,_nel,_res,_wold=sys.argv[1:6]
import find_layer as FL
import numpy as np,pandas as pd, realdata as D
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ip=pd.read_csv(_ids+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
    F=pd.read_csv(_nel+'/forms.csv',dtype=str,low_memory=False); L=pd.read_csv(_nel+'/languages.csv',dtype=str); P=pd.read_csv(_nel+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID; idn=L.set_index('Name').ID.to_dict()
    WP=pd.read_csv(_wold+'/parameters.csv',dtype=str).set_index('ID'); W=pd.read_csv(_wold+'/forms.csv',dtype=str)
    tmp=os.path.dirname(os.path.abspath(_out))+'/mar4_tmp/'; os.makedirs(tmp,exist_ok=True); MS={}
    def reg(name,fn):
        if name not in MS: MS[name]=set(pd.read_csv(fn,dtype=str).meaning.dropna())
        return fn
    def sl(name):
        assert (il.Name==name).sum()==1,name; fn=tmp+'i_'+name.replace(' ','_')+'.csv'
        if not os.path.exists(fn): d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False)
        return reg(('s',name),fn)
    def nl(name):
        assert name in idn,name; fn=tmp+'n_'+name.replace(' ','_')+'.csv'
        if not os.path.exists(fn):
            d=F[(F.Language_ID==idn[name])&F.Segments.notna()].copy(); d['meaning']=d.Parameter_ID.map(P); d=d.dropna(subset=['meaning']); d['form']=[''.join(D.segs(x)) for x in d.Segments]; d.drop_duplicates(['form','meaning'])[['form','meaning']].to_csv(fn,index=False)
        return reg(('n',name),fn)
    def wl(l):
        fn=tmp+'w_'+l+'.csv'
        if not os.path.exists(fn):
            d=W[(W.Language_ID==l)&W.Segments.notna()].copy(); assert len(d),l; d['meaning']=d.Parameter_ID.map(WP.Concepticon_ID); d=d.dropna(subset=['meaning']); d['form']=[''.join(D.segs(x)) for x in d.Segments]; d.drop_duplicates(['form','meaning'])[['form','meaning']].to_csv(fn,index=False)
        return fn
    cl=lambda f: (lambda d: list(zip(d.ranked,d.witness)))((lambda d: d[d.claimed])(pd.read_csv(_res+'/'+f)))
    p1=cl('three_way_cross.csv'); p2=[p for p in cl('three_way_arabic.csv') if set(p)!={'Hausa','Kanuri'}]; assert len(p1)==14 and len(p2)==15; en=wl('English')
    G=[('1 Spanish, series donors',p1,sl,'s',['Spanish','Portuguese','Italian','French'],['Central Thai','Hausa','Hawaiian','Russian'],['German','Swedish','Welsh','Polish']),
       ('2 Arabic, NorthEuraLex donors',p2,nl,'n',['Standard Arabic','Western Farsi','Turkish'],['Finnish','Korean','Japanese','Russian'],['German','Swedish','Mandarin Chinese','Latin'])]
    out=[]; cache={}
    for tag,pairs,df,key,A,B,CT in G:
        for x,y in pairs:
            r=FL.main(wl(x),wl(y),[en],tmp+'o',quiet=True); ms=list(r['data'].iloc[r['candidates']].meaning.astype(str)); row=dict(group=tag,ranked=x,witness=y,candidates=len(ms),claimed=bool(r['claimed']))
            if r['claimed']:
                st={}
                for d in A+B+CT:
                    fn=df(d)
                    if (x,key,d) not in cache: q=FL.main(wl(x),fn,[en],tmp+'o',quiet=True); cache[(x,key,d)]=set(q['data'].iloc[q['candidates']].meaning.astype(str))
                    pr=[m for m in ms if m in MS[(key,d)]]; st[d]=(len(pr),sum(m in cache[(x,key,d)] for m in pr))
                rd=lambda S: [d for d in S if st[d][0]>=5]; shr=lambda d: st[d][1]/st[d][0]; cs=max([shr(d) for d in rd(CT)],default=0.)
                for k,S in (('a',A),('b',B)):
                    ok=rd(S)
                    if not ok: row[k+'_reading']=False; continue
                    b=max(ok,key=shr); row.update({k+'_reading':True,k+'_best':b,k+'_present':st[b][0],k+'_held':st[b][1],k+'_share':round(shr(b),2),k+'_explained':bool(shr(b)-cs>=.15-1e-9 and st[b][1]-cs*st[b][0]>=2-1e-9)})
                row['control']=round(cs,2)
            out.append(row); print(row,flush=True)
    o=pd.DataFrame(out); o.to_csv(_out+'_margin4.csv',index=False); pd.set_option('display.width',280); print(o.to_string(index=False)); c=o[o.claimed&(o.a_reading==True)&(o.b_reading==True)]; res=[]
    for g,d in c.groupby('group'):
        n=len(d); q1=int(d.a_explained.astype(bool).sum()); q2=int((~d.b_explained.astype(bool)).sum()); v='VOID' if n<10 else 'MET' if q1/n>=.85 and q2/n>=.85 else 'MISSED'; res.append(v); print(f"{g}: with a reading {n} | Q1 {q1} of {n} | Q2 {q2} of {n} | {v}")
    print('GOAL','MET' if res==['MET','MET'] else 'VOID' if 'VOID' in res and 'MISSED' not in res else 'MISSED'); print('DONE')
