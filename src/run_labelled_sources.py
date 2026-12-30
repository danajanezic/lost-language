"""Four other sources, cases defined by the database's own loan labels. FROZEN, committed and pushed before running.
Section 202 could not set up an old source because the first stage needs a list of the source and Mandarin is a poor stand-in. The World
Loanword Database labels each loan with its source, so a case can be defined without any source list and without the tool:
CASE of a source = a list with 40 or more words that the database labels as borrowed directly from that source (label exactly
  "Arabic", "Chinese", "English" or "Russian"; no other label is merged in), the list not being of the source's own family
  (Afro-Asiatic for Arabic, Sino-Tibetan for Chinese, Indo-European for English and Russian).
By the database's counts, read before writing this: Arabic: Swahili 386, Kanuri 188, Archi 62 (Hausa 180 is Afro-Asiatic and left out).
  Chinese: Japanese 674, Vietnamese 302, White Hmong 158, Oroqen 63. English: Hawaiian 201, Japanese 123, Hausa 95, Seychelles Creole
  94, Swahili 80. Russian: Sakha 284, Kildin Saami 241, Ket 108, Bezhta 100, Archi 60.
No list of Arabic, Chinese, English or Russian is given in stage 2; Arabic and Chinese are old sources, and no Arabic list exists here.
STAGE 2 each case against the other cases of the same source that belong to other families, up to four, largest first, one by one.
  Known source: the database's English list, except for the English cases, which get none. SAID = at least one claim (section 185's rule).
CONTROLS each case against Yaqui, Imbabura Quechua, Mapudungun and Zinacantan Tzotzil one by one (large Spanish layers, section 202),
  known source English; SAID by the same rule.
CHECKS Q1 each source has at least 3 cases of at least 3 families (true by the counts above; checked by the script).
  Q2 at least 80 percent of all cases SAID. Q3 no control SAID. GOAL all three.
Declared: "40 labelled loans" is a different condition from section 201's "40 words listed against the source": the labels count loans
under any meaning, whether or not another list has that meaning. Outcomes already seen: Vietnamese against Japanese claimed, Japanese
against Vietnamese not, Hmong against either not (section 202); Swahili with Hausa and Kanuri with Swahili are in the tool's self-test.
The Chinese group is therefore expected to do worst. Swahili, Japanese, Archi and Hausa stand in two groups each. A control can meet
words that Spanish itself took from Arabic (sugar); such a claim would count against the goal all the same.
python run_labelled_sources.py <ids cldf folder> <out prefix> <wold cldf folder> x"""
import sys,os; _ids,_out,_wold=sys.argv[1:4]
import find_layer as FL
import numpy as np,pandas as pd, realdata as D
if __name__=='__main__':
    P=pd.read_csv(_wold+'/parameters.csv',dtype=str).set_index('ID'); W=pd.read_csv(_wold+'/forms.csv',dtype=str); B=pd.read_csv(_wold+'/borrowings.csv',dtype=str)
    tmp=os.path.dirname(os.path.abspath(_out))+'/lab_tmp/'; os.makedirs(tmp,exist_ok=True)
    def wl(l):
        d=W[(W.Language_ID==l)&W.Segments.notna()].copy(); d['meaning']=d.Parameter_ID.map(P.Concepticon_ID); d=d.dropna(subset=['meaning']); d['form']=[''.join(D.segs(x)) for x in d.Segments]; d=d.drop_duplicates(['form','meaning']); fn=tmp+'w_'+l+'.csv'; d[['form','meaning']].to_csv(fn,index=False); return fn
    fam={'Archi':'Nakh-Daghestanian','Bezhta':'Nakh-Daghestanian','CeqWong':'Austroasiatic','Vietnamese':'Austroasiatic','Gawwada':'Afro-Asiatic','Hausa':'Afro-Asiatic','Iraqw':'Afro-Asiatic','TarifiytBerber':'Afro-Asiatic','Gurindji':'Pama-Nyungan','Hawaiian':'Austronesian','Indonesian':'Austronesian','Malagasy':'Austronesian','Takia':'Austronesian','Hup':'Nadahup','ImbaburaQuechua':'Quechuan','Japanese':'Japonic','Kalina':'Cariban','Kanuri':'Saharan','Ket':'Yeniseian','KildinSaami':'Uralic','LowerSorbian':'Indo-European','Romanian':'Indo-European','SeliceRomani':'Indo-European','OldHighGerman':'Indo-European','Dutch':'Indo-European','English':'Indo-European','Manange':'Sino-Tibetan','MandarinChinese':'Sino-Tibetan','Mapudungun':'Araucanian','Oroqen':'Tungusic','Otomi':'Otomanguean','Qeqchi':'Mayan','ZinacantanTzotzil':'Mayan','Sakha':'Turkic','Saramaccan':'creole (English, Portuguese)','SeychellesCreole':'creole (French)','Swahili':'Atlantic-Congo','Thai':'Tai-Kadai','WhiteHmong':'Hmong-Mien','Wichi':'Matacoan','Yaqui':'Uto-Aztecan'}
    OWN={'Arabic':'Afro-Asiatic','Chinese':'Sino-Tibetan','English':'Indo-European','Russian':'Indo-European'}
    Bi=B[B.Source_relation=='immediate'].merge(W[['ID','Language_ID']],left_on='Target_Form_ID',right_on='ID'); cnt=Bi.groupby(['Source_languoid','Language_ID']).Target_Form_ID.nunique()
    CASES={s:[(l,int(n)) for l,n in cnt[s].sort_values(ascending=False).items() if n>=40 and fam[l]!=OWN[s] and l not in ('English','MandarinChinese')] for s in OWN}
    print({s:CASES[s] for s in CASES},flush=True); EN=[wl('English')]; CTRL=['Yaqui','ImbaburaQuechua','Mapudungun','ZinacantanTzotzil']; res=[]
    def run(a,ws,kind,src,known,n):
        single=0; best=0; per=[]
        for w in ws:
            r=FL.main(wl(a),wl(w),known,tmp+'o',quiet=True); single+=int(r['claimed']); best=max(best,len(r['candidates'])); per.append(f"{w}:{len(r['candidates'])}{'*' if r['claimed'] else ''}")
        row=dict(kind=kind,source=src,ranked=a,labelled=n,witnesses=' '.join(per),single_claims=single,most_candidates=best,said=bool(single>0)); print(row,flush=True); return row
    for s,L in CASES.items():
        for a,n in L:
            ws=[w for w,_ in L if w!=a and fam[w]!=fam[a]][:4]
            res.append(run(a,ws,'case',s,[] if s=='English' else EN,n)); res.append(run(a,CTRL,'control',s,EN,n))
    o=pd.DataFrame(res); o.to_csv(_out+'_labelled_sources.csv',index=False); print(o.to_string(index=False)); c=o[o.kind=='case']; k=o[o.kind=='control']
    q1={s:(len(L),len({fam[l] for l,_ in L})) for s,L in CASES.items()}; ok1=all(n>=3 and f>=3 for n,f in q1.values()); q2=int(c.said.sum()); q3=int(k.said.sum())
    print(c.groupby('source',sort=False).said.agg(['sum','count']).to_string()); print(f"Q1 cases and families per source {q1} (needed 3 and 3) | Q2 cases said {q2} of {len(c)} = {q2/len(c):.2f} (needed .80) | Q3 controls said {q3} of {len(k)} (needed 0) | GOAL {'MET' if ok1 and q2/len(c)>=.8 and q3==0 else 'MISSED'}"); print('DONE')
