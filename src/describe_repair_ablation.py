"""Description, no goal (review #103): which reading repair moved Armenian with Azerbaijani (section 178)? The pair is run with the
Cyrillic repair (CYR_FIX) and the symbol repair (SYM_FIX) each off and on, known sources English and Spanish as in section 140. Also
counted: capital Cyrillic I (U+0406) and Latin capital I inside Cyrillic-written forms of the series, by list, and how often it follows
a consonant letter (the palochka position) or not.
python describe_repair_ablation.py <ids cldf folder> <out prefix> x x"""
import sys,os,re; _ids,_out=sys.argv[1:3]
import find_layer as FL
import pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ip=pd.read_csv(_ids+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
    tmp=os.path.dirname(os.path.abspath(_out))+'/abl_tmp/'; os.makedirs(tmp,exist_ok=True); out=[]
    def lst(name):
        d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    KN=[lst('English'),lst('Spanish')]
    for cyr in (False,True):
        for sym in (False,True):
            FL.CYR_FIX=cyr; FL.SYM_FIX=sym; r=FL.main(lst('Armenian (Eastern variety)'),lst('Azerbaijani'),KN,tmp+'o',quiet=True); out.append(dict(cyr_fix=cyr,sym_fix=sym,z=round(r['z'],1),detected=bool(r['detected']),candidates=len(r['candidates']))); print(out[-1],flush=True)
    pd.DataFrame(out).to_csv(_out+'_repair_ablation.csv',index=False); print(pd.DataFrame(out).to_string(index=False))
    nm=il.set_index('ID').Name; fam=il.set_index('ID').Family; rows=[]
    for lid,g in I.dropna(subset=['Form']).groupby('Language_ID'):
        after=0; other=0
        for f in g.Form:
            if not re.search('[\u0400-\u04ff]',f): continue
            for m in re.finditer('[\u0406I]',f):
                p=f[m.start()-1] if m.start()>0 else ''
                if p and p.lower() in 'бвгджзйклмнпрстфхцчшщъьґқғҳ': after+=1
                else: other+=1
        if after+other: rows.append(dict(list=nm[lid],family=fam[lid],after_consonant=after,elsewhere=other))
    c=pd.DataFrame(rows); c.to_csv(_out+'_capital_i.csv',index=False); print('lists with the letter',len(c),'| by family',c.groupby('family')[['after_consonant','elsewhere']].sum().to_dict('index')); print(c.sort_values('elsewhere',ascending=False).head(8).to_string(index=False)); print('DONE')
