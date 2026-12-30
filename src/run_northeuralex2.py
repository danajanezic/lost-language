"""Six more sources in NorthEuraLex, by one procedure. FROZEN, committed and pushed before running.
Section 210 ran Arabic, Russian and Mandarin in this collection. Here the same procedure is applied to six other possible donor lists,
chosen beforehand without running anything, and the procedure itself decides which of them can be tested:
SOURCES Tatar, Turkish, Western Farsi, German, Swedish, Khalkha Mongolian.
STAGE 1 for each source, every list not of the source's family against the source list; known sources English and Russian. A list
  qualifies with a claim and 40 candidates or more. CASE = for each family, its qualifying list with the most candidates.
  A source is TESTABLE if it has cases from at least three families.
STAGE 2 for each testable source, each case against the other cases of that source, up to four, largest first, one by one, the source
  withheld, same known sources. SAID = at least one claim (section 185's rule).
CONTROLS each case against Central Siberian Yupik, Tamil, Korean and Hokkaido Ainu one by one (a case that is one of these, or of the
  family of one, skips it), same known sources; SAID by the same rule.
CHECKS Q1 at least two sources are testable. Q2 at least 80 percent of the cases of testable sources SAID. Q3 no control SAID.
  GOAL all three.
Declared: nothing was run to choose these; it is not known how many are testable. In this region borrowers lend to each other, so two
cases of one source may share words from a third language (section 205): a claim is a shared layer whose source is not given, not
proof of the source of stage 1. Stage 1 counts any shared layer with the source list, cognates of a common donor included (Turkish and
Persian both hold Arabic). Cases of several sources may be the same list.
python run_northeuralex2.py <northeuralex cldf folder> <out prefix> x x"""
import sys,os; _nel,_out=sys.argv[1:3]; sys.argv=['x','/root/claude-science-work/claude-042486f3/.cache/span/ids/cldf/',_out,'x','x']
import find_layer as FL
import numpy as np,pandas as pd, realdata as D
if __name__=='__main__':
    F=pd.read_csv(_nel+'/forms.csv',dtype=str,low_memory=False); L=pd.read_csv(_nel+'/languages.csv',dtype=str); P=pd.read_csv(_nel+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
    tmp=os.path.dirname(os.path.abspath(_out))+'/nel2_tmp/'; os.makedirs(tmp,exist_ok=True); idn=L.set_index('Name').ID.to_dict(); fam=L.set_index('Name').Family.to_dict()
    def lst(name):
        fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'
        if not os.path.exists(fn):
            d=F[(F.Language_ID==idn[name])&F.Segments.notna()].copy(); d['meaning']=d.Parameter_ID.map(P); d=d.dropna(subset=['meaning']); d['form']=[''.join(D.segs(x)) for x in d.Segments]; d.drop_duplicates(['form','meaning'])[['form','meaning']].to_csv(fn,index=False)
        return fn
    CTRL=['Central Siberian Yupik','Tamil','Korean','Hokkaido Ainu']; KN=['English','Russian']
    SRC={x:(x,fam[x],KN,CTRL) for x in ('Tatar','Turkish','Western Farsi','German','Swedish','Khalkha Mongolian')}
    st=[]
    for s,(sl,sf,kn,_) in SRC.items():
        K=[lst(x) for x in kn]
        for n in sorted(fam):
            if fam[n]==sf or n in kn or n==sl: continue
            r=FL.main(lst(n),lst(sl),K,tmp+'o',quiet=True); st.append(dict(source=s,ranked=n,family=fam[n],z=round(r['z'],1),candidates=len(r['candidates']),qualifies=bool(r['claimed'] and len(r['candidates'])>=40))); print('stage1',st[-1],flush=True)
    s1=pd.DataFrame(st); s1.to_csv(_out+'_northeuralex2_stage1.csv',index=False); res=[]
    def run(a,ws,kind,s,K,n):
        single=0; best=0; per=[]
        for w in ws:
            r=FL.main(lst(a),lst(w),K,tmp+'o',quiet=True); single+=int(r['claimed']); best=max(best,len(r['candidates'])); per.append(f"{w}:{len(r['candidates'])}{'*' if r['claimed'] else ''}")
        row=dict(kind=kind,source=s,ranked=a,family=fam[a],against_source=n,witnesses=' | '.join(per),single_claims=single,most_candidates=best,said=bool(single>0)); print(row,flush=True); return row
    CASES={}; TEST=[]
    for s,(sl,sf,kn,ctrl) in SRC.items():
        q=s1[(s1.source==s)&s1.qualifies].sort_values('candidates',ascending=False); c=q.drop_duplicates('family'); CASES[s]=list(zip(c.ranked,c.candidates)); K=[lst(x) for x in kn]
        if len(CASES[s])<3: continue
        TEST.append(s)
        for a,n in CASES[s]:
            res.append(run(a,[w for w,_ in CASES[s] if w!=a][:4],'case',s,K,n)); res.append(run(a,[x for x in ctrl if x!=a and fam[x]!=fam[a]],'control',s,K,n))
    o=pd.DataFrame(res); o.to_csv(_out+'_northeuralex2.csv',index=False); print(s1[s1.qualifies].sort_values(['source','candidates'],ascending=[True,False]).to_string(index=False)); print(o.to_string(index=False) if len(o) else 'no testable source')
    c=o[o.kind=='case'] if len(o) else o; k=o[o.kind=='control'] if len(o) else o; q2=int(c.said.sum()) if len(c) else 0; q3=int(k.said.sum()) if len(k) else 0
    print({s:CASES[s] for s in SRC}); print(c.groupby('source',sort=False).said.agg(['sum','count']).to_string() if len(c) else '')
    print(f"Q1 testable sources {TEST} (needed 2) | Q2 cases said {q2} of {len(c)} (needed 80 percent) | Q3 controls said {q3} of {len(k)} (needed 0) | GOAL {'MET' if len(TEST)>=2 and len(c) and q2/len(c)>=.8 and q3==0 else 'MISSED'}"); print('DONE')
