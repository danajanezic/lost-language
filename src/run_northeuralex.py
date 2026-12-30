"""The conditional claim in a third collection that no section has used. FROZEN, committed and pushed before running.
NorthEuraLex (107 lists of northern Eurasia in one phonetic transcription, about 1,000 meanings each; lexibank/northeuralex at commit
e9a8119, CC BY 4.0) holds lists of Standard Arabic, Russian and Mandarin themselves, so cases can be defined by a first stage, and it
has many families, so each case can come from a different family.
THE CLAIM (sections 201, 202): when the ranked list and the witnesses each hold a large layer of one source (40 words or more that the
tool lists against the source itself), then with the source withheld at least one witness gives a claim; lists with no common source
get none.
STAGE 1 for each source, every list not of the source's family (Afro-Asiatic, Indo-European, Sino-Tibetan) is run against the source
  list. Known sources: English for Russian; English and Russian for Arabic and Mandarin (Russian words are in most lists of the region).
  A list qualifies with a claim and 40 candidates or more. CASE = for each family, its qualifying list with the most candidates:
  one case per family, so that the cases of a source are unrelated to each other.
STAGE 2 each case against the other cases of the same source, up to four, largest first, one by one, the source withheld, same known
  sources. SAID = at least one claim (section 185's rule).
CONTROLS each case against four lists one by one, same known sources, SAID by the same rule: for Arabic and Mandarin cases Kalaallisut,
  Central Siberian Yupik, Basque, Welsh; for Russian cases Kalaallisut, Basque, Tamil, Welsh.
CHECKS Q1 Arabic and Russian each have at least 3 cases. Q2 at least 80 percent of the Arabic and Russian cases SAID.
  Q3 no control SAID (all three sources). GOAL all three. Mandarin is run and reported but is not in Q1 or Q2: its layers in Japanese
  and Korean are old and reshaped, where sections 203 to 205 found the method to fail.
Declared: in this region the borrowers are also donors to each other (Persian to Turkic and the Caucasus, Turkic to the Caucasus and
Uralic), so a claim between two cases of Arabic may rest on Persian or Turkic words as well: a shared layer whose source is not given,
not necessarily the one of stage 1 (section 205). Stage 1 counts any shared layer with the source list, which for Russian includes
international words. Nothing of this collection has been run before; no development was done on it.
python run_northeuralex.py <northeuralex cldf folder> <out prefix> x x"""
import sys,os; _nel,_out=sys.argv[1:3]; sys.argv=['x','/root/claude-science-work/claude-042486f3/.cache/span/ids/cldf/',_out,'x','x']
import find_layer as FL
import numpy as np,pandas as pd, realdata as D
if __name__=='__main__':
    F=pd.read_csv(_nel+'/forms.csv',dtype=str,low_memory=False); L=pd.read_csv(_nel+'/languages.csv',dtype=str); P=pd.read_csv(_nel+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
    tmp=os.path.dirname(os.path.abspath(_out))+'/nel_tmp/'; os.makedirs(tmp,exist_ok=True); idn=L.set_index('Name').ID.to_dict(); fam=L.set_index('Name').Family.to_dict()
    def lst(name):
        fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'
        if not os.path.exists(fn):
            d=F[(F.Language_ID==idn[name])&F.Segments.notna()].copy(); d['meaning']=d.Parameter_ID.map(P); d=d.dropna(subset=['meaning']); d['form']=[''.join(D.segs(x)) for x in d.Segments]; d.drop_duplicates(['form','meaning'])[['form','meaning']].to_csv(fn,index=False)
        return fn
    SRC={'Arabic':('Standard Arabic','Afro-Asiatic',['English','Russian'],['Kalaallisut','Central Siberian Yupik','Basque','Welsh']),'Russian':('Russian','Indo-European',['English'],['Kalaallisut','Basque','Tamil','Welsh']),'Mandarin':('Mandarin Chinese','Sino-Tibetan',['English','Russian'],['Kalaallisut','Central Siberian Yupik','Basque','Welsh'])}
    st=[]
    for s,(sl,sf,kn,_) in SRC.items():
        K=[lst(x) for x in kn]
        for n in sorted(fam):
            if fam[n]==sf or n in kn or n==sl: continue
            r=FL.main(lst(n),lst(sl),K,tmp+'o',quiet=True); st.append(dict(source=s,ranked=n,family=fam[n],z=round(r['z'],1),candidates=len(r['candidates']),qualifies=bool(r['claimed'] and len(r['candidates'])>=40))); print('stage1',st[-1],flush=True)
    s1=pd.DataFrame(st); s1.to_csv(_out+'_northeuralex_stage1.csv',index=False); res=[]
    def run(a,ws,kind,s,K,n):
        single=0; best=0; per=[]
        for w in ws:
            r=FL.main(lst(a),lst(w),K,tmp+'o',quiet=True); single+=int(r['claimed']); best=max(best,len(r['candidates'])); per.append(f"{w}:{len(r['candidates'])}{'*' if r['claimed'] else ''}")
        row=dict(kind=kind,source=s,ranked=a,family=fam[a],against_source=n,witnesses=' | '.join(per),single_claims=single,most_candidates=best,said=bool(single>0)); print(row,flush=True); return row
    CASES={}
    for s,(sl,sf,kn,ctrl) in SRC.items():
        q=s1[(s1.source==s)&s1.qualifies].sort_values('candidates',ascending=False); c=q.drop_duplicates('family'); CASES[s]=list(zip(c.ranked,c.candidates)); K=[lst(x) for x in kn]
        for a,n in CASES[s]:
            ws=[w for w,_ in CASES[s] if w!=a][:4]
            if ws: res.append(run(a,ws,'case',s,K,n))
            res.append(run(a,[x for x in ctrl if x!=a],'control',s,K,n))
    o=pd.DataFrame(res); o.to_csv(_out+'_northeuralex.csv',index=False); print(s1[s1.qualifies].sort_values(['source','candidates'],ascending=[True,False]).to_string(index=False)); print(o.to_string(index=False))
    c=o[(o.kind=='case')&o.source.isin(['Arabic','Russian'])]; k=o[o.kind=='control']; q1={s:len(CASES[s]) for s in SRC}; ok1=q1['Arabic']>=3 and q1['Russian']>=3; q2=int(c.said.sum()); q3=int(k.said.sum()); m=o[(o.kind=='case')&(o.source=='Mandarin')]
    print(f"Q1 cases per source {q1} (needed 3 for Arabic and for Russian) | Q2 Arabic and Russian cases said {q2} of {len(c)} (needed 80 percent) | Q3 controls said {q3} of {len(k)} (needed 0) | GOAL {'MET' if ok1 and len(c) and q2/len(c)>=.8 and q3==0 else 'MISSED'} | reported: Mandarin cases said {int(m.said.sum())} of {len(m)}"); print('DONE')
