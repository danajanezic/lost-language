"""DESCRIPTION, not a test: the words that --more ADDS to the candidate lists of three old Latin layers (section 147), written out for reading.
For Welsh, Breton and Albanian against Latin (known sources English and Spanish): the candidates of the run with --more that the plain run
does not list, each with its counterpart and which of the two scores won.
python describe_more_added.py <ids cldf folder> <out prefix> x x"""
import sys,os; _ids,_out=sys.argv[1:3]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ipar=pd.read_csv(_ids+'/parameters.csv',dtype=str); ip=ipar.set_index('ID').Concepticon_ID; nm=ipar.drop_duplicates('Concepticon_ID').set_index('Concepticon_ID').Concepticon_Gloss
    tmp=os.path.dirname(os.path.abspath(_out))+'/dma_tmp/'; os.makedirs(tmp,exist_ok=True); rows=[]
    def lst(name):
        d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    KN=[lst(x) for x in ('English','Spanish')]
    for a in ('Welsh','Breton','Albanian (Tosk variety)'):
        p=FL.main(lst(a),lst('Latin'),KN,tmp+'o',quiet=True); m=FL.main(lst(a),lst('Latin'),KN,tmp+'o',quiet=True,more=True); pl=set(p['candidates']); D=m['data']
        for n in m['candidates']:
            c=D.iloc[n]; sd=str(c.winning_pass).startswith('seed'); rows.append(dict(ranked=a,form=c.form,meaning=nm.get(str(c.meaning),c.meaning),counterpart=c.counterpart_seeded if sd else c.counterpart,winning_pass=c.winning_pass,also_plain=n in pl))
        x=[r for r in rows if r['ranked']==a]; print(a,'plain',len(pl),'with --more',len(x),'added',sum(not r['also_plain'] for r in x),'dropped',len(pl-set(m['candidates'])),flush=True); print('   ADDED:','; '.join(f"{r['form']}~{r['counterpart']} ({r['meaning']})" for r in x if not r['also_plain']),flush=True)
    pd.DataFrame(rows).to_csv(_out+'_more_added.csv',index=False); print('DONE')
