"""Was it the spelling? The English positives of section 173 against an English list in SOUNDS. FROZEN and committed before running.
Section 173 missed four English layers of 34 to 68 words, with two causes confounded: the layers are small, and the series' English list is
in ordinary spelling. The loanword database has its own English list in sounds (segments). Same seven positive and eleven negative pairs for
the witness English as in section 173's inventory, same policy (Spanish the one known source), same claim rule; each pair against the list
in spelling (as section 173) and against the list in sounds.
CHECKS Q1 at least 6 of the 7 positives claimed against the list in sounds. Q2 none of the 11 negatives claimed against it. GOAL both.
Declared: the two lists differ in size and in which meanings they fill, not only in notation; the database's English list has been the
KNOWN source in many earlier runs but never the witness.
python run_english_sounds.py <ids cldf folder> <out prefix> x x"""
import sys,os; _ids=sys.argv[1]; _or=sys.argv[2]; _mode='e'; _av=list(sys.argv)
import find_layer as FL
sys.argv=list(_av)
import run_withheld as H
from run_withheld import *
EX={'English':'English|Pisin|Sranan|Dutch|German|Norse|Swed|Fris|Saxon|Kriol|Creole|Pidgin|French|Latin|Norman','French':'French|Portug|Spanish|Latin|Ital|Roman|Catal|Creole|Kriol|English|Pisin|Sranan','Avar':'Avar|Andi|Lak|Dargwa|Daghestan|Arab|Pers|Iran|Turk|Azer|Tatar|Kumyk|Nogai|Georgian|Russian'}
EX['Portuguese']=EX['Latin']=EX['French']; WIT=['English','French','Portuguese','Avar','Latin']
OUT={'Dutch','English','LowerSorbian','OldHighGerman','Romanian','SeliceRomani','Saramaccan','SeychellesCreole'}
if __name__=='__main__':
    P=pd.read_csv(EXT+'wold/parameters.csv',dtype=str); modern=set(P[P.Semantic_field.str.contains('Modern',na=False)].Concepticon_ID.dropna()); P=P.set_index('ID'); Wall=pd.read_csv(EXT+'wold/forms.csv',dtype=str); Ball=pd.read_csv(EXT+'wold/borrowings.csv',dtype=str)
    tmp=os.path.dirname(os.path.abspath(_or))+f'/engsounds_tmp{_mode}/'; os.makedirs(tmp,exist_ok=True); done={}; inv=[]
    for a in sorted(set(Wall.Language_ID)-OUT):
        Wd,_,_=H.words(a,P,Wall,Ball); Wd=Wd[~Wd.con.isin(modern)].reset_index(drop=True); fn=tmp+a+'.csv'; pd.DataFrame(dict(form=Wd.Form,meaning=Wd.con)).to_csv(fn,index=False); B=Ball[Ball.Target_Form_ID.isin(Wd.ID)]; done[a]=(fn,Wd); nm_=B.Source_languoid.fillna('')
        for w in WIT:
            ex=int(B[nm_==w].Target_Form_ID.nunique()); loose=int(B[nm_.str.contains(EX[w])].Target_Form_ID.nunique()); inv.append({'ranked':a,'witness':w,'words':ex,'excluded_kind':loose,'class':'positive' if ex>=30 else ('negative' if loose==0 else 'in between')})
    inv=pd.DataFrame(inv)
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ip=pd.read_csv(_ids+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
    def ids(w):
        d=I[I.Language_ID==il[il.Name==w].ID.iloc[0]]; x=pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna(); x=x[~x.meaning.isin(modern)]; f=tmp+'W_'+w+'.csv'; x.to_csv(f,index=False); return f
    sp=ids('Spanish'); spelled=ids('English'); We,_,_=H.words('English',P,Wall,Ball); We=We[~We.con.isin(modern)]; sounds=tmp+'W_English_sounds.csv'; pd.DataFrame(dict(form=We.Form,meaning=We.con)).to_csv(sounds,index=False)
    print('English list in spelling:',len(pd.read_csv(spelled)),'rows; in sounds:',len(We),'rows',flush=True)
    todo=inv[(inv.witness=='English')&(inv['class']!='in between')]; out=[]
    for row in todo.itertuples():
        a=row.ranked; fn,Wd=done[a]; LAB={(str(f),str(m)):x for f,m,x in zip(Wd.Form,Wd.con,Wd.label)}; o_={'ranked':a,'words':row.words,'class':inv[(inv.ranked==a)&(inv.witness=='English')]['class'].iloc[0]}
        for name,wfile in (('spelling',spelled),('sounds',sounds)):
            r=FL.main(fn,wfile,[sp],tmp+'o',quiet=True); C=r['data'].iloc[r['candidates']]; lb=[LAB.get((str(f),str(m)),'') for f,m in zip(C.form,C.meaning)]; o_.update({name+'_z':round(r['z'],1),name+'_candidates':len(C),name+'_from_english':sum(1 for x in lb if 'English' in x.split('+')),name+'_claimed':bool(r['claimed'])})
        out.append(o_); print(o_,flush=True)
    o=pd.DataFrame(out); o.to_csv(_or+'_english_sounds.csv',index=False); print(o.to_string(index=False)); p=o[o['class']=='positive']; n=o[o['class']=='negative']
    print(f"Q1 positives claimed against English in sounds {int(p.sounds_claimed.sum())} of {len(p)} (needed 6; in spelling {int(p.spelling_claimed.sum())}) | Q2 negatives claimed in sounds {int(n.sounds_claimed.sum())} of {len(n)} (needed 0) | candidates naming English: sounds {int(p.sounds_from_english.sum())} of {int(p.sounds_candidates.sum())}, spelling {int(p.spelling_from_english.sum())} of {int(p.spelling_candidates.sum())} |",'GOAL MET' if p.sounds_claimed.sum()>=6 and n.sounds_claimed.sum()==0 else 'GOAL MISSED'); print('DONE')
