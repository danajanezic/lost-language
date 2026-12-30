
import sys; sys.argv=['x','/root/claude-science-work/claude-042486f3/.cache/span/ids/cldf/','/home/claude/fresh/try/mar/d','x','x']
import find_layer as FL, pandas as pd
t='/home/claude/fresh/try/mar/mar_tmp/'
I=pd.read_csv('/root/claude-science-work/claude-042486f3/.cache/span/ids/cldf/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv('/root/claude-science-work/claude-042486f3/.cache/span/ids/cldf/languages.csv',dtype=str); ip=pd.read_csv('/root/claude-science-work/claude-042486f3/.cache/span/ids/cldf/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
d=I[I.Language_ID==il[il.Name=='Russian'].ID.iloc[0]]; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(t+'i_Russian.csv',index=False)
for x in ('Andi','Botlikh','Bezhta'):
    for tag,f in (('series Russian',t+'i_Russian.csv'),('NorthEuraLex Russian',t+'n_Russian.csv')):
        r=FL.main(t+'i_'+x+'.csv',f,[t+'i_English.csv'],t+'o',quiet=True); C=r['data'].iloc[r['candidates']]
        print(x,'|',tag,'| z',round(r['z'],1),'| candidates',len(C),'|',list(zip(C.iloc[:,0],C.iloc[:,1]))[:5] if len(C) else '',flush=True)
print('DONE')
