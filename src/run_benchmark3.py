"""DESCRIPTION, no goal (review issue #90): each known source of section 159 taken alone, and the positives split by what the witness is.
Section 159 gave English, Spanish and Russian together as known sources and lost 6 of 26 claimed layers. The reviewer asked which known
source removes what, and showed that the losses follow the kind of positive. Here the 29 positives and 72 negatives of the benchmark are run
with ONE known source at a time (the witness itself never), and the positives are split by rule: "the witness is the recorded source" when 30
words or more have a source name equal to the witness's name; otherwise "a relative or carrier" (30 or more by the broad list only).
python run_benchmark3.py <ids cldf folder> <out prefix> <shard 0 or 1> x      then   ... <out prefix> sum <results/benchmark.csv>"""
import sys,os; _ids=sys.argv[1]; _or=sys.argv[2]; _sh=sys.argv[3]; _av=list(sys.argv)
import find_layer as FL
sys.argv=list(_av)
import run_withheld as H
from run_withheld import *
K={'Spanish':'Spanish|Portuguese|French|Latin|Italian|Romance|Catalan','Russian':'Russian|Slav|Polish|Czech|Bulgarian|Serb|Ukrain','Sanskrit':'Sanskrit|Pali|Prakrit|Hindi|Indo-Aryan|Indic|Urdu|Bengali|Nepali','Persian':'Persian|Iranian|Tajik|Farsi|Arabic'}
OUT={'Dutch','English','LowerSorbian','OldHighGerman','Romanian','SeliceRomani','Saramaccan','SeychellesCreole'}
if __name__=='__main__':
    if _sh=='sum':
        o=pd.concat([pd.read_csv(f'{_or}_benchmark3_{k}.csv') for k in (0,1)]); o.to_csv(_or+'_benchmark3.csv',index=False); base=pd.read_csv(sys.argv[4]).set_index(['ranked','witness']).claimed; o['plain_claimed']=[bool(base.get((a,w),False)) for a,w in zip(o.ranked,o.witness)]
        o['kind']=np.where(o.labelled==0,'negative',np.where(o.exact>=30,'positive, witness is the recorded source','positive, witness a relative or carrier'))
        print(o.groupby(['kind','known']).agg(pairs=('claimed','size'),plain=('plain_claimed','sum'),claimed=('claimed','sum')).to_string()); l=o[o.plain_claimed&~o.claimed]; print(l[['ranked','witness','known','labelled','exact','z','candidates']].to_string(index=False)); print('DONE'); sys.exit()
    P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str); modern=set(P[P.Semantic_field.str.contains('Modern',na=False)].Concepticon_ID.dropna()); P=P.set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ip=pd.read_csv(_ids+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
    tmp=os.path.dirname(os.path.abspath(_or))+f'/bench3_tmp{_sh}/'; os.makedirs(tmp,exist_ok=True); out=[]; wf={}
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
        if 0<lab<30: continue
        for kn in ('English','Spanish','Russian'):
            if kn==w: continue
            r=FL.main(fn,wf[w],[kf[kn]],tmp+'o',quiet=True); C=r['data'].iloc[r['candidates']]; cl=sum(1 for f,m in zip(C.form,C.meaning) if LAB.get((str(f),str(m)),'')); ex=int(B[B.Source_languoid.fillna('')==w].Target_Form_ID.nunique())
            out.append(dict(ranked=a,witness=w,known=kn,labelled=lab,exact=ex,z=round(r['z'],1),detected=bool(r['detected']),candidates=len(C),cand_labelled=cl,claimed=bool(r['claimed']))); print(out[-1],flush=True); pd.DataFrame(out).to_csv(f'{_or}_benchmark3_{_sh}.csv',index=False)
    print('DONE')
