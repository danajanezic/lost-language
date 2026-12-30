"""Section 174's finding as a prediction: French and Portuguese turned into sounds. FROZEN and committed before running.
Section 174 concluded, after the fact, that a witness list in spelling costs the tool about half its candidates, and that a layer of about
fifty words is claimed when the witness is the source and in sounds. Here that is put forward before the run on the two other witnesses of
section 173 whose lists are in spelling with a pronunciation far from it: French and Portuguese, turned into sounds by the rule-based
converter of the epitran package (fra-Latn, por-Latn; articles and reflexive particles dropped), as section 124 did for French.
PAIRS from section 173's inventory: the positives (Malagasy with French, 67 words naming French; Hup with Portuguese, 83) and the ten negatives
of the two witnesses; pairs with 10 to 29 words naming the witness are run and reported, not counted. English the one known source.
PREDICTION and CHECKS Q1 both positives are claimed against the list in sounds, each with more candidates than against the list in spelling
(spelling gave Malagasy 9 candidates and no claim, Hup 18 and a claim). Q2 no negative is claimed against the list in sounds. GOAL both.
python run_romance_sounds.py <ids cldf folder> <out prefix> x x     (needs: pip install epitran)"""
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
    tmp=os.path.dirname(os.path.abspath(_or))+f'/romsounds_tmp{_mode}/'; os.makedirs(tmp,exist_ok=True); done={}; inv=[]
    for a in sorted(set(Wall.Language_ID)-OUT):
        Wd,_,_=H.words(a,P,Wall,Ball); Wd=Wd[~Wd.con.isin(modern)].reset_index(drop=True); fn=tmp+a+'.csv'; pd.DataFrame(dict(form=Wd.Form,meaning=Wd.con)).to_csv(fn,index=False); B=Ball[Ball.Target_Form_ID.isin(Wd.ID)]; done[a]=(fn,Wd); nm_=B.Source_languoid.fillna('')
        for w in WIT:
            ex=int(B[nm_==w].Target_Form_ID.nunique()); loose=int(B[nm_.str.contains(EX[w])].Target_Form_ID.nunique()); inv.append({'ranked':a,'witness':w,'words':ex,'excluded_kind':loose,'class':'positive' if ex>=30 else ('negative' if loose==0 else 'in between')})
    inv=pd.DataFrame(inv)
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ip=pd.read_csv(_ids+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
    import epitran,re as _re
    def ids(w,code=None):
        d=I[I.Language_ID==il[il.Name==w].ID.iloc[0]]; x=pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna(); x=x[~x.meaning.isin(modern)]
        if code:
            ep=epitran.Epitran(code); x=x.assign(form=[ep.transliterate(_re.sub(r"^(le |la |les |l'|un |une |se |s'|o |a |os |as |um |uma )","",str(f).lower()).replace(' ','')) for f in x.form])
        f=tmp+'W_'+w+('_sounds' if code else '')+'.csv'; x.to_csv(f,index=False); return f
    en=ids('English'); W={'French':(ids('French'),ids('French','fra-Latn')),'Portuguese':(ids('Portuguese'),ids('Portuguese','por-Latn'))}
    for w in W: print(w,'in spelling and in sounds, first rows:',list(pd.read_csv(W[w][0]).form[:6]),list(pd.read_csv(W[w][1]).form[:6]),flush=True)
    todo=inv[inv.witness.isin(W)&((inv.words>=10)|(inv['class']=='negative'))]; out=[]
    for row in todo.itertuples():
        a,w=row.ranked,row.witness; fn,Wd=done[a]; LAB={(str(f),str(m)):x for f,m,x in zip(Wd.Form,Wd.con,Wd.label)}; o_={'ranked':a,'witness':w,'words':row.words,'class':inv[(inv.ranked==a)&(inv.witness==w)]['class'].iloc[0]}
        for name,wfile in (('spelling',W[w][0]),('sounds',W[w][1])):
            r=FL.main(fn,wfile,[en],tmp+'o',quiet=True); C=r['data'].iloc[r['candidates']]; lb=[LAB.get((str(f),str(m)),'') for f,m in zip(C.form,C.meaning)]; o_.update({name+'_z':round(r['z'],1),name+'_candidates':len(C),name+'_from_witness':sum(1 for x in lb if w in x.split('+')),name+'_claimed':bool(r['claimed'])})
        out.append(o_); print(o_,flush=True)
    o=pd.DataFrame(out); o.to_csv(_or+'_romance_sounds.csv',index=False); print(o.to_string(index=False)); p=o[o['class']=='positive']; n=o[o['class']=='negative']; q1=bool(p.sounds_claimed.all() and (p.sounds_candidates>p.spelling_candidates).all())
    print(f"Q1 positives against the list in sounds: claimed {int(p.sounds_claimed.sum())} of {len(p)}, with more candidates than in spelling in {int((p.sounds_candidates>p.spelling_candidates).sum())} of {len(p)} (needed all) | Q2 negatives claimed in sounds {int(n.sounds_claimed.sum())} of {len(n)} (needed 0) |",'GOAL MET' if q1 and n.sounds_claimed.sum()==0 else 'GOAL MISSED'); print('DONE')
