"""Explained or not, with the donor's share counted only over meanings the donor list contains. FROZEN, committed and pushed before running.
Section 221 failed because the donor list lacked most of the meanings of the shared words (975 entries against 1,698), not because of
the comparison. This run turns the crossing round: ranked pairs from NorthEuraLex (sounds), donor lists from the series (spelling),
which are the longer lists. These pairs have been run before within NorthEuraLex; none has met a donor list of the series.
For a claimed pair and a donor list d: PRESENT = the pair's shared words whose meaning d's list contains; HELD = those that are also
  candidates of the ranked list against d; SHARE = HELD / PRESENT. A donor with PRESENT under 5 gives NO READING.
RULE the pair is EXPLAINED by a set of donor lists if the best SHARE in the set is at least .15 above the best control SHARE and that
  donor's HELD is at least 2 more than the best control SHARE times its PRESENT. If no list of the set gives a reading: NO READING.
GROUP 1, Russian: the 19 claimed pairs of section 215, the claimed pairs of section 220's group 2 and those of section 221's group 2
  less the two Georgian and Kazakh pairs. A = Russian, Polish, Bulgarian, Czech.
GROUP 2, the older layer of section 218 (Persian the carrier there): its 18 claimed pairs. A = Persian, Azerbaijani.
Both groups: B = Basque, Central Thai, Hausa, Hawaiian. CONTROL = German, Swedish, Latin, Welsh. Known source: English (NorthEuraLex).
CHECKS over the claimed pairs with a reading: Q1 with A at least 85 percent EXPLAINED. Q2 with B at least 85 percent NOT EXPLAINED.
  GOAL both, and at least 12 pairs with a reading in each group; fewer in a group is VOID for that group and the goal.
Declared: the pairs are not new, only the donor lists and the crossing are; Hausa holds Arabic words and may truly hold part of group
2's layer, which would count as a miss of Q2; group 1's pairs share few ranked lists (about 19), so the pairs are not independent.
python run_margin3.py <ids cldf folder> <out prefix> <northeuralex cldf folder> <results folder>"""
import sys,os; _ids,_out,_nel,_res=sys.argv[1:5]
import find_layer as FL
import numpy as np,pandas as pd, realdata as D
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ip=pd.read_csv(_ids+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
    F=pd.read_csv(_nel+'/forms.csv',dtype=str,low_memory=False); L=pd.read_csv(_nel+'/languages.csv',dtype=str); P=pd.read_csv(_nel+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID; idn=L.set_index('Name').ID.to_dict()
    tmp=os.path.dirname(os.path.abspath(_out))+'/mar_tmp/'; os.makedirs(tmp,exist_ok=True); MS={}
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
    cl=lambda f,g=None: [(x,y) for x,y in zip(*[(lambda d: (d.ranked,d.witness))((lambda d: d[d.claimed&((d.group==g) if g else True)])(pd.read_csv(_res+'/'+f)))][0])]
    p1=cl('name_source_nel.csv')+cl('margin.csv','2 NorthEuraLex')+[p for p in cl('margin2.csv','2 NorthEuraLex') if not set(p)<={'Georgian','Kazakh'}]; p2=cl('three_way_nel.csv')
    B=['Basque','Central Thai','Hausa','Hawaiian']; CT=['German','Swedish','Latin','Welsh']; en=nl('English')
    G=[('1 Russian',p1,['Russian','Polish','Bulgarian','Czech']),('2 older layer',p2,['Persian','Azerbaijani'])]; print([(t,len(p)) for t,p,_ in G],flush=True)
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
    o=pd.DataFrame(out); o.to_csv(_out+'_margin3.csv',index=False); pd.set_option('display.width',280); print(o.to_string(index=False)); c=o[o.claimed&(o.a_reading==True)&(o.b_reading==True)]; ok=True
    for g,d in c.groupby('group'):
        n=len(d); q1=int(d.a_explained.astype(bool).sum()); q2=int((~d.b_explained.astype(bool)).sum()); ok&=n>=12; print(f"{g}: claimed {int(o[o.group==g].claimed.sum())}, with a reading {n} | Q1 {q1} of {n} | Q2 {q2} of {n}")
    n=len(c); q1=int(c.a_explained.astype(bool).sum()); q2=int((~c.b_explained.astype(bool)).sum())
    print(f"together {n} | Q1 {q1} of {n} = {q1/max(n,1):.2f} | Q2 {q2} of {n} = {q2/max(n,1):.2f} | GOAL {'VOID' if not ok or c.group.nunique()<2 else 'MET' if q1/n>=.85 and q2/n>=.85 else 'MISSED'}"); print('DONE')
