"""The corrected claim in another collection, with a recent and an old source. FROZEN, committed and pushed before running.
THE CLAIM as section 201 leaves it: when the ranked list and the witnesses each hold a LARGE layer of one source (40 words or more that
the tool lists against the source itself), then with the source withheld at least one witness gives a claim; lists with no common source
get none. It was counted after the fact (17 of 17) and needs lists not used in sections 194, 200 and 201.
Here the lists are those of the World Loanword Database (41 lists, in sounds), not used in any of those sections.
SOURCES Spanish (the series' Spanish list stands for it in stage 1) and Chinese (the database's Mandarin list stands for it). Spanish is
  recent. The Chinese layers of Japanese, Vietnamese, Thai and Hmong are old (most over a thousand years) and Mandarin is a descendant
  of their source, not the source: this is the old-source case that sections 140 and 178 could not define.
STAGE 1 every list of the database except English, Mandarin, Dutch and the two creoles, and except lists of the source's own family
  (Indo-European for Spanish, Sino-Tibetan for Chinese; families are written out in the script), is run against each source list,
  known source English (the database's list). CASE of a source = the tool claims a layer AND lists 40 candidates or more.
STAGE 2 each case against the other cases of the same source that belong to other families, up to four, largest first, one by one, the
  source list withheld, known source English. SAID = at least one claim.
CONTROLS each case against the cases of the OTHER source (up to four, largest first), known source English; SAID by the same rule.
CHECKS Q1 at least 3 cases of at least 3 families for each source. Q2 at least 80 percent of all cases SAID. Q3 no control SAID.
  GOAL all three.
Declared before running: it is not known how many lists pass stage 1, least of all for Chinese, where Mandarin has changed much since
the loans were made (Sino-Japanese gaku against Mandarin xue); if fewer than three do, the old-source half fails at Q1 and that is the
finding. Thai and Vietnamese are neighbours and share words directly; Hmong and Mandarin likewise. Pairs of the database were run in
earlier sections under other rules (sections 58 to 173), so single outcomes may be remembered there; none was run under this design.
python run_conditional_wold.py <ids cldf folder> <out prefix> <wold cldf folder> x"""
import sys,os; _ids,_out,_wold=sys.argv[1:4]
import find_layer as FL
import numpy as np,pandas as pd, realdata as D
if __name__=='__main__':
    P=pd.read_csv(_wold+'/parameters.csv',dtype=str).set_index('ID'); W=pd.read_csv(_wold+'/forms.csv',dtype=str)
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ip=pd.read_csv(_ids+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
    tmp=os.path.dirname(os.path.abspath(_out))+'/cwold_tmp/'; os.makedirs(tmp,exist_ok=True)
    def wl(l):
        d=W[(W.Language_ID==l)&W.Segments.notna()].copy(); d['meaning']=d.Parameter_ID.map(P.Concepticon_ID); d=d.dropna(subset=['meaning']); d['form']=[''.join(D.segs(x)) for x in d.Segments]; d=d.drop_duplicates(['form','meaning']); fn=tmp+'w_'+l+'.csv'; d[['form','meaning']].to_csv(fn,index=False); return fn
    def idl(name):
        d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+'i_'+name+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    fam={'Archi':'Nakh-Daghestanian','Bezhta':'Nakh-Daghestanian','CeqWong':'Austroasiatic','Vietnamese':'Austroasiatic','Gawwada':'Afro-Asiatic','Hausa':'Afro-Asiatic','Iraqw':'Afro-Asiatic','TarifiytBerber':'Afro-Asiatic','Gurindji':'Pama-Nyungan','Hawaiian':'Austronesian','Indonesian':'Austronesian','Malagasy':'Austronesian','Takia':'Austronesian','Hup':'Nadahup','ImbaburaQuechua':'Quechuan','Japanese':'Japonic','Kalina':'Cariban','Kanuri':'Saharan','Ket':'Yeniseian','KildinSaami':'Uralic','LowerSorbian':'Indo-European','Romanian':'Indo-European','SeliceRomani':'Indo-European','OldHighGerman':'Indo-European','Manange':'Sino-Tibetan','Mapudungun':'Araucanian','Oroqen':'Tungusic','Otomi':'Otomanguean','Qeqchi':'Mayan','ZinacantanTzotzil':'Mayan','Sakha':'Turkic','Swahili':'Atlantic-Congo','Thai':'Tai-Kadai','WhiteHmong':'Hmong-Mien','Wichi':'Matacoan','Yaqui':'Uto-Aztecan'}
    RELATED={'Spanish':'Indo-European','Chinese':'Sino-Tibetan'}   # a list of the source's own family is not eligible for that source
    SRC={'Spanish':idl('Spanish'),'Chinese':wl('MandarinChinese')}; EN=[wl('English')]
    POOL=[l for l in sorted(W.Language_ID.unique()) if l not in ('English','MandarinChinese','Dutch','Saramaccan','SeychellesCreole')]
    st=[]
    for src,f in SRC.items():
        for l in POOL:
            if fam[l]==RELATED[src]: continue
            r=FL.main(wl(l),f,EN,tmp+'o',quiet=True); st.append(dict(source=src,ranked=l,family=fam.get(l,l),z=round(r['z'],1),candidates=len(r['candidates']),case=bool(r['claimed'] and len(r['candidates'])>=40))); print('stage1',st[-1],flush=True)
    s1=pd.DataFrame(st); s1.to_csv(_out+'_cwold_stage1.csv',index=False); C={src:s1[(s1.source==src)&s1.case].sort_values('candidates',ascending=False) for src in SRC}
    both=set(C['Spanish'].ranked)&set(C['Chinese'].ranked); res=[]
    def run(a,ws,kind,src):
        single=0; best=0; per=[]
        for w in ws:
            r=FL.main(wl(a),wl(w),EN,tmp+'o',quiet=True); single+=int(r['claimed']); best=max(best,len(r['candidates'])); per.append(f"{w}:{len(r['candidates'])}{'*' if r['claimed'] else ''}")
        row=dict(kind=kind,source=src,ranked=a,witnesses=' '.join(per),single_claims=single,most_candidates=best,said=bool(single>0)); print(row,flush=True); return row
    for src in SRC:
        other=[x for x in SRC if x!=src][0]
        for a in C[src].ranked:
            if a in both: continue
            ws=[w for w in C[src].ranked if w!=a and w not in both and fam.get(w,w)!=fam.get(a,a)][:4]
            if ws: res.append(run(a,ws,'case',src))
            cs=[w for w in C[other].ranked if w not in both and w!=a][:4]
            if cs: res.append(run(a,cs,'control',src))
    o=pd.DataFrame(res); o.to_csv(_out+'_cwold.csv',index=False); print(s1[s1.candidates>=15].to_string(index=False)); print(o.to_string(index=False))
    c=o[o.kind=='case'] if len(o) else o; k=o[o.kind=='control'] if len(o) else o; q1={src:(int((~C[src].ranked.isin(both)).sum()),C[src][~C[src].ranked.isin(both)].family.nunique()) for src in SRC}; ok1=all(n>=3 and f>=3 for n,f in q1.values()); n=len(c); q2=int(c.said.sum()) if n else 0; q3=int(k.said.sum()) if len(k) else 0
    print(f"Q1 cases and families per source {q1} (needed 3 and 3 each) | Q2 cases said {q2} of {n} (needed 80 percent) | Q3 controls said {q3} of {len(k)} (needed 0) | GOAL {'MET' if ok1 and n and q2/n>=.8 and q3==0 else 'MISSED'}"); print('DONE')
