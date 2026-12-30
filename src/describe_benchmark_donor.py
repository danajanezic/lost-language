"""DESCRIPTION, no goal (review issues #84, #90): do the candidates of the benchmark's positives come from the witness's kind of source?
Section 158 counted candidates with ANY loan label (84 percent). The reviewers noted that this does not show the witness as donor. Here, for
the 29 positive pairs of the benchmark (plain run), each candidate's own label is read: any loan label; a label matching the witness's
keyword list (the witness's kind of source); a label naming the witness itself. Base rates over all ranked words are given beside them.
Immediate source rows only, as the label column of the lists has them.
python describe_benchmark_donor.py <ids cldf folder> <out prefix> <results/benchmark.csv> x"""
import sys,os; _ids=sys.argv[1]; _or=sys.argv[2]; _sh='d'; _av=list(sys.argv)
import find_layer as FL
sys.argv=list(_av)
import run_withheld as H
from run_withheld import *
K={'Spanish':'Spanish|Portuguese|French|Latin|Italian|Romance|Catalan','Russian':'Russian|Slav|Polish|Czech|Bulgarian|Serb|Ukrain','Sanskrit':'Sanskrit|Pali|Prakrit|Hindi|Indo-Aryan|Indic|Urdu|Bengali|Nepali','Persian':'Persian|Iranian|Tajik|Farsi|Arabic'}
OUT={'Dutch','English','LowerSorbian','OldHighGerman','Romanian','SeliceRomani','Saramaccan','SeychellesCreole'}
if __name__=='__main__':
    P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str); modern=set(P[P.Semantic_field.str.contains('Modern',na=False)].Concepticon_ID.dropna()); P=P.set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ip=pd.read_csv(_ids+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
    tmp=os.path.dirname(os.path.abspath(_or))+f'/benchd_tmp{_sh}/'; os.makedirs(tmp,exist_ok=True); out=[]; wf={}
    for w in K:
        d=I[I.Language_ID==il[il.Name==w].ID.iloc[0]]; x=pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna(); x=x[~x.meaning.isin(modern)]; wf[w]=tmp+w+'.csv'; x.to_csv(wf[w],index=False)
    base=pd.read_csv(sys.argv[3]); pos=base[base.labelled>=30]; done={}
    for a,w in zip(pos.ranked,pos.witness):
        if a not in done:
            Wd,_,_=H.words(a,P,Wall,Ball); Wd=Wd[~Wd.con.isin(modern)].reset_index(drop=True); fn=tmp+a+'.csv'; pd.DataFrame(dict(form=Wd.Form,meaning=Wd.con)).to_csv(fn,index=False); done[a]=(fn,Wd)
        fn,Wd=done[a]; LAB={(str(f),str(m)):x for f,m,x in zip(Wd.Form,Wd.con,Wd.label)}; allk=sum(1 for x in Wd.label if re.search(K[w],x)); alll=sum(1 for x in Wd.label if x)
        r=FL.main(fn,wf[w],[],tmp+'o',quiet=True); C=r['data'].iloc[r['candidates']]; lb=[LAB.get((str(f),str(m)),'') for f,m in zip(C.form,C.meaning)]
        out.append(dict(ranked=a,witness=w,words=len(Wd),labelled_any=alll,labelled_witness_kind=allk,candidates=len(C),cand_any=sum(1 for x in lb if x),cand_witness_kind=sum(1 for x in lb if re.search(K[w],x)),cand_exact=sum(1 for x in lb if w in x.split('+')),claimed=bool(r['claimed']))); print(out[-1],flush=True)
    o=pd.DataFrame(out); o.to_csv(_or+'_benchmark_donor.csv',index=False); T=o.sum(numeric_only=True)
    print(o.to_string(index=False)); print(f"candidates {int(T.candidates)} | any loan label {int(T.cand_any)} = {T.cand_any/T.candidates:.3f} | label of the witness's kind {int(T.cand_witness_kind)} = {T.cand_witness_kind/T.candidates:.3f} | label naming the witness itself {int(T.cand_exact)} = {T.cand_exact/T.candidates:.3f} | base rates over all ranked words of these pairs: any label {T.labelled_any/T.words:.3f}, witness's kind {T.labelled_witness_kind/T.words:.3f}"); print('DONE')
