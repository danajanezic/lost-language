"""The known-source policy frozen and tested on fresh witnesses (review issues #90, #96). FROZEN and committed before running.
Sections 158 to 164 arrived, after the fact, at a policy: give ONE widely borrowed language as known source. The reviewers asked for it to
be frozen and tested on fresh material. All labelled recipients were used in the benchmark, so the fresh part is the WITNESSES: the series'
lists of English, French, Portuguese, Avar and Latin, none of which has been a witness against the loanword database's recipients.
POLICY, fixed: known source = English; when the witness is English, known source = Spanish. Plain tool. Claim = detected and ten candidates.
RANKED the 33 recipients of the benchmark (not Indo-European, not creoles).
POSITIVE a pair in which 30 words or more of the ranked language have a source row (immediate or earlier) whose source language name EQUALS
  the witness's name (English, French, Portuguese, Avar, Latin). No aliases.
NEGATIVE a pair in which no source row of the ranked language has a name containing any word of the witness's exclusion list (kin and
  carriers of its vocabulary, loose on purpose so that doubtful pairs are NOT counted as negatives):
  English: English, Pisin, Sranan, Dutch, German, Norse, Swed, Fris, Saxon, Kriol, Creole, Pidgin, French, Latin, Norman
  French, Portuguese, Latin: French, Portug, Spanish, Latin, Ital, Roman, Catal, Creole, Kriol, English, Pisin, Sranan
  Avar: Avar, Andi, Lak, Dargwa, Daghestan, Arab, Pers, Iran, Turk, Azer, Tatar, Kumyk, Nogai, Georgian, Russian
Everything else is "in between": listed, not scored.
STEP 1 (mode 'list') writes the inventory of all 165 pairs with counts and class, scores nothing, and is committed before STEP 2.
CHECKS Q1 at least 85 percent of the positives claimed. Q2 at most 3 percent of the negatives claimed. GOAL both.
python run_policy_fresh.py <ids cldf folder> <out prefix> <list|0|1|sum> x"""
import sys,os; _ids=sys.argv[1]; _or=sys.argv[2]; _mode=sys.argv[3]; _av=list(sys.argv)
import find_layer as FL
sys.argv=list(_av)
import run_withheld as H
from run_withheld import *
EX={'English':'English|Pisin|Sranan|Dutch|German|Norse|Swed|Fris|Saxon|Kriol|Creole|Pidgin|French|Latin|Norman','French':'French|Portug|Spanish|Latin|Ital|Roman|Catal|Creole|Kriol|English|Pisin|Sranan','Avar':'Avar|Andi|Lak|Dargwa|Daghestan|Arab|Pers|Iran|Turk|Azer|Tatar|Kumyk|Nogai|Georgian|Russian'}
EX['Portuguese']=EX['Latin']=EX['French']; WIT=['English','French','Portuguese','Avar','Latin']
OUT={'Dutch','English','LowerSorbian','OldHighGerman','Romanian','SeliceRomani','Saramaccan','SeychellesCreole'}
if __name__=='__main__':
    if _mode=='sum':
        o=pd.concat([pd.read_csv(f'{_or}_policy_fresh_{k}.csv') for k in (0,1)]); o.to_csv(_or+'_policy_fresh.csv',index=False); p=o[o['class']=='positive']; n=o[o['class']=='negative']; q1=p.claimed.mean(); q2=n.claimed.mean()
        print(p.sort_values(['witness','words']).to_string(index=False)); print(n[n.claimed|n.detected|(n.candidates>=5)].to_string(index=False)); print(n.groupby('witness').agg(pairs=('claimed','size'),claimed=('claimed','sum'),detected=('detected','sum')).to_string())
        print(f"Q1 positives claimed {int(p.claimed.sum())} of {len(p)} = {q1:.3f} (at least .85) | Q2 negatives claimed {int(n.claimed.sum())} of {len(n)} = {q2:.3f} (at most .03; detector alone {int(n.detected.sum())}) | positives' candidates with a loan label {int(p.cand_labelled.sum())} of {int(p.candidates.sum())}, naming the witness {int(p.cand_witness.sum())} |",'GOAL MET' if q1>=.85 and q2<=.03 else 'GOAL MISSED'); print('DONE'); sys.exit()
    P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str); modern=set(P[P.Semantic_field.str.contains('Modern',na=False)].Concepticon_ID.dropna()); P=P.set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    tmp=os.path.dirname(os.path.abspath(_or))+f'/policy_tmp{_mode}/'; os.makedirs(tmp,exist_ok=True); done={}; inv=[]
    for a in sorted(set(Wall.Language_ID)-OUT):
        Wd,_,_=H.words(a,P,Wall,Ball); Wd=Wd[~Wd.con.isin(modern)].reset_index(drop=True); fn=tmp+a+'.csv'; pd.DataFrame(dict(form=Wd.Form,meaning=Wd.con)).to_csv(fn,index=False); B=Ball[Ball.Target_Form_ID.isin(Wd.ID)]; done[a]=(fn,Wd); nm_=B.Source_languoid.fillna('')
        for w in WIT:
            ex=int(B[nm_==w].Target_Form_ID.nunique()); loose=int(B[nm_.str.contains(EX[w])].Target_Form_ID.nunique()); inv.append({'ranked':a,'witness':w,'words':ex,'excluded_kind':loose,'class':'positive' if ex>=30 else ('negative' if loose==0 else 'in between')})
    inv=pd.DataFrame(inv)
    if _mode=='list':
        inv.to_csv(_or+'_policy_fresh_inventory.csv',index=False); print(inv[inv['class']!='in between'].sort_values(['class','witness','words']).to_string(index=False)); print(inv['class'].value_counts().to_dict()); print('DONE'); sys.exit()
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ip=pd.read_csv(_ids+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID; wf={}
    for w in WIT+['Spanish']:
        d=I[I.Language_ID==il[il.Name==w].ID.iloc[0]]; x=pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna(); x=x[~x.meaning.isin(modern)]; wf[w]=tmp+'W_'+w+'.csv'; x.to_csv(wf[w],index=False)
    todo=inv[inv['class']!='in between'].reset_index(drop=True).iloc[int(_mode)::2]; out=[]
    for row in todo.itertuples():
        a,w=row.ranked,row.witness; fn,Wd=done[a]; LAB={(str(f),str(m)):x for f,m,x in zip(Wd.Form,Wd.con,Wd.label)}; kn=wf['Spanish'] if w=='English' else wf['English']
        r=FL.main(fn,wf[w],[kn],tmp+'o',quiet=True); C=r['data'].iloc[r['candidates']]; lb=[LAB.get((str(f),str(m)),'') for f,m in zip(C.form,C.meaning)]
        out.append({'ranked':a,'witness':w,'words':row.words,'class':row._5 if hasattr(row,'_5') else inv[(inv.ranked==a)&(inv.witness==w)]['class'].iloc[0],'z':round(r['z'],1),'detected':bool(r['detected']),'candidates':len(C),'cand_labelled':sum(1 for x in lb if x),'cand_witness':sum(1 for x in lb if w in x.split('+')),'claimed':bool(r['claimed'])}); print(out[-1],flush=True); pd.DataFrame(out).to_csv(f'{_or}_policy_fresh_{_mode}.csv',index=False)
    print('DONE')
