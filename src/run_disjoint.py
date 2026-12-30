"""The claim rule on pairs that share no language with each other (review issue #77). FROZEN and committed before running.
The reviewer asked for a test on donor- and recipient-disjoint data with matched related-language controls, and for a minimum effect relative
to the eligible vocabulary. Here 19 pairs from the series' lists in which no language occurs twice, as ranked language or as witness, and no
ranked language has been ranked before in this project's old-layer tests. No known source is given.
CASES (ranked, witness; the layer by the handbooks)
  Middle English, French (Norman French). Yiddish, Ancient Aramaic (the Hebrew-Aramaic component; the witness is a relative of the source).
  Rutul, Kumyk (Turkic words; the source is Azerbaijani, Kumyk a relative). Nahuatl, Catalan (Spanish words; Catalan a relative).
  Irish, Old English (English words; an older stage). Western Armenian, Nogai (Turkish words; Nogai a relative).
  Polish, Middle High German. Serbo-Croatian, Italian (Venetian and Italian words).
UNRELATED Paez, Tai Lue; Cayapa, Khinalug; Waorani, Marquesan; Aguaruna, Shan; Yagua, Ingush; Kaingang, Rotuman; Ayoreo, Uncunwee; Pilaga, Sui.
RELATED, no notable layer (distant Indo-European): Czech, Portuguese; Bulgarian, Old Irish; Danish, Judeo-Tat.
Claim = detected and ten candidates or more (the standing rule, section 136).
CHECKS Q1 at least 6 of the 8 cases claimed. Q2 no unrelated control claimed. Q3 at most 1 related control claimed. GOAL all three.
Also reported, not counted: the candidates as a share of the eligible ranked words, and the verdicts under a relative rule (detected and
candidates at least the larger of ten and one percent of the eligible words).
Declared: five of the eight witnesses are relatives or other stages of the source, not the source; four cases pair two Indo-European
languages, which Q3 is there to weigh; modern lists of European languages share international words.
python run_disjoint.py <ids cldf folder> <out prefix> x x"""
import sys,os; _ids,_out,_wd=sys.argv[1:4]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/disj_tmp/'; os.makedirs(tmp,exist_ok=True); out=[]; rows=[]
    def lst(name):
        if name=='Proto-Germanic': return _wd+'/pgmc_tmp/pgmc.csv'
        d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    CASES=[('Middle English','French'),('Yiddish','Ancient Aramaic'),('Rutul','Kumyk'),('Nahuatl (Sierra de Zacapoaxtla variety)','Catalan'),('Irish','Old English'),('Armenian (Western variety)','Nogai'),('Polish','Middle High German'),('Serbo-Croatian','Italian')]
    UNREL=[('Páez','Tai Lü'),('Cayapa','Khinalug'),('Waorani','Marquesan'),('Aguaruna','Shan'),('Yagua','Ingush'),('Kaingáng','Rotuman'),('Ayoreo','Uncunwee'),('Pilagá','Sui')]
    REL=[('Czech','Portuguese'),('Bulgarian','Old Irish'),('Danish','Judeo-Tat')]
    RUNS=[('case',a,b) for a,b in CASES]+[('unrelated',a,b) for a,b in UNREL]+[('related',a,b) for a,b in REL]
    KN=[]
    for kind,a,b in RUNS:
        r=FL.main(lst(a),lst(b),KN,tmp+'o',quiet=True); D=r['data']; C=D.iloc[r['candidates']]; out.append(dict(kind=kind,ranked=a,witness=b,with_counterpart=int(D.chance_value.notna().sum()),detected=bool(r['detected']),z=round(r['z'],1),strict_list=len(r['borrowed']),candidates=len(C))); print(out[-1],flush=True)
        for _,c in C.iterrows(): rows.append(dict(ranked=a,witness=b,form=c.form,meaning=nm.get(str(c.meaning),c.meaning),counterpart=c.counterpart,chance_value=c.chance_value))
    o=pd.DataFrame(out); o['claimed']=o.detected&(o.candidates>=10); o['share_of_eligible']=(o.candidates/o.with_counterpart).round(4); o['claimed_relative']=o.detected&(o.candidates>=np.maximum(10,.01*o.with_counterpart)); o.to_csv(_out+'_disjoint.csv',index=False); pd.DataFrame(rows).to_csv(_out+'_disjoint_candidates.csv',index=False)
    print(o[['kind','ranked','witness','with_counterpart','z','detected','candidates','share_of_eligible','claimed','claimed_relative']].to_string(index=False)); q=lambda k,c: (int(o[o.kind==k][c].sum()),int((o.kind==k).sum())); q1,q2,q3=q('case','claimed'),q('unrelated','claimed'),q('related','claimed')
    print(f"Q1 cases claimed {q1[0]} of {q1[1]} (needed 6) | Q2 unrelated controls claimed {q2[0]} of {q2[1]} (needed 0) | Q3 related controls claimed {q3[0]} of {q3[1]} (at most 1) | by the relative rule: cases {q('case','claimed_relative')[0]}, unrelated {q('unrelated','claimed_relative')[0]}, related {q('related','claimed_relative')[0]} |",'GOAL MET' if q1[0]>=6 and q2[0]==0 and q3[0]<=1 else 'GOAL MISSED'); print('DONE')
