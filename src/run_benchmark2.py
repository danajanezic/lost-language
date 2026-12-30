"""The benchmark of section 158 with the colonial languages given as known sources. FROZEN and committed before running.
Section 158: 3 of 72 pairs without labelled words of the witness's kind were claimed, each on real loans that had come through a third
language, mostly Europe's learned and trade words, which Russian, Spanish and Persian carry too. The tool has a provision for exactly that:
known sources, whose words are set aside. A user anywhere in the world knows the colonial languages. So the same 132 pairs are run again with
the series' lists of English, Spanish and Russian given as known sources (the witness itself left out when it is one of the three).
Everything else as run_benchmark.py: the same pairs, labels, bands, claim rule.
CHECKS Q1 at least 80 percent of the positives claimed. Q2 at most 3 percent of the negatives claimed.
       Q3 of the candidates in the positives, pooled, at least 80 percent carry a loan label of any source.
GOAL all three. Not blind: section 158's results are known, and this rule was made after seeing them. Expected costs, declared: with English
known, part of a Spanish layer is set aside (English carries French and Latin words), and with Spanish and English known, the learned words
among a Russian layer are set aside. Arabic words that came through Swahili (Iraqw with Persian) are not covered by any of the three.
python run_benchmark2.py <ids cldf folder> <out prefix> <shard 0 or 1, or 'sum'> x"""
import sys,os; _ids=sys.argv[1]; _or=sys.argv[2]; _sh=sys.argv[3]; _av=list(sys.argv)
import find_layer as FL
sys.argv=list(_av)
import run_withheld as H
from run_withheld import *
K={'Spanish':'Spanish|Portuguese|French|Latin|Italian|Romance|Catalan','Russian':'Russian|Slav|Polish|Czech|Bulgarian|Serb|Ukrain','Sanskrit':'Sanskrit|Pali|Prakrit|Hindi|Indo-Aryan|Indic|Urdu|Bengali|Nepali','Persian':'Persian|Iranian|Tajik|Farsi|Arabic'}
OUT={'Dutch','English','LowerSorbian','OldHighGerman','Romanian','SeliceRomani','Saramaccan','SeychellesCreole'}
if __name__=='__main__':
    if _sh=='sum':
        o=pd.concat([pd.read_csv(f'{_or}_benchmark2_{k}.csv') for k in (0,1)]); o.to_csv(_or+'_benchmark2.csv',index=False); pos=o[o.labelled>=30]; neg=o[o.labelled==0]; mid=o[(o.labelled>0)&(o.labelled<30)]; q1=pos.claimed.mean(); q2=neg.claimed.mean(); q3=pos.cand_labelled.sum()/max(pos.candidates.sum(),1)
        print(pos.sort_values('labelled').to_string(index=False)); print(neg[neg.claimed|neg.detected|(neg.candidates>=5)].to_string(index=False)); print(mid.sort_values('labelled').to_string(index=False))
        print(f"Q1 positives claimed {int(pos.claimed.sum())} of {len(pos)} = {q1:.3f} (at least .80) | Q2 negatives claimed {int(neg.claimed.sum())} of {len(neg)} = {q2:.3f} (at most .03; detector alone {int(neg.detected.sum())}) | Q3 candidates in positives with a loan label {int(pos.cand_labelled.sum())} of {int(pos.candidates.sum())} = {q3:.3f} (at least .80) | in between: {int(mid.claimed.sum())} of {len(mid)} claimed |",'GOAL MET' if q1>=.8 and q2<=.03 and q3>=.8 else 'GOAL MISSED'); print('DONE'); sys.exit()
    P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str); modern=set(P[P.Semantic_field.str.contains('Modern',na=False)].Concepticon_ID.dropna()); P=P.set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ip=pd.read_csv(_ids+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
    tmp=os.path.dirname(os.path.abspath(_or))+f'/bench2_tmp{_sh}/'; os.makedirs(tmp,exist_ok=True); out=[]; wf={}
    for w in K:
        d=I[I.Language_ID==il[il.Name==w].ID.iloc[0]]; x=pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna(); x=x[~x.meaning.isin(modern)]; wf[w]=tmp+w+'.csv'; x.to_csv(wf[w],index=False)
    kf={}
    for w in ('English','Spanish','Russian'):
        d=I[I.Language_ID==il[il.Name==w].ID.iloc[0]]; x=pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna(); x=x[~x.meaning.isin(modern)]; kf[w]=tmp+'K_'+w+'.csv'; x.to_csv(kf[w],index=False)
    langs=sorted(set(Wall.Language_ID)-OUT); pairs=[(a,w) for a in langs for w in K][int(_sh)::2]; done={}
    for a,w in pairs:
        if a not in done:
            Wd,_,_=H.words(a,P,Wall,Ball); Wd=Wd[~Wd.con.isin(modern)].reset_index(drop=True); fn=tmp+a+'.csv'; pd.DataFrame(dict(form=Wd.Form,meaning=Wd.con)).to_csv(fn,index=False); B=Ball[Ball.Target_Form_ID.isin(Wd.ID)]; done[a]=(fn,Wd,B)
        fn,Wd,B=done[a]; lab=int(B[B.Source_languoid.fillna('').str.contains(K[w])].Target_Form_ID.nunique()); LAB={(str(f),str(m)):x for f,m,x in zip(Wd.Form,Wd.con,Wd.label)}
        r=FL.main(fn,wf[w],[kf[k] for k in kf if k!=w],tmp+'o',quiet=True); C=r['data'].iloc[r['candidates']]; cl=sum(1 for f,m in zip(C.form,C.meaning) if LAB.get((str(f),str(m)),'')); out.append(dict(ranked=a,witness=w,labelled=lab,z=round(r['z'],1),detected=bool(r['detected']),candidates=len(C),cand_labelled=cl,claimed=bool(r['claimed']))); print(out[-1],flush=True); pd.DataFrame(out).to_csv(f'{_or}_benchmark2_{_sh}.csv',index=False)
    print('DONE')
