
import sys; sys.argv=['x','/root/claude-science-work/claude-042486f3/.cache/span/ids/cldf/','/home/claude/fresh/try/mar/d','x','x']
import find_layer as FL, pandas as pd
t='/home/claude/fresh/try/mar/mar_tmp/'
N=pd.read_csv(t+'n_Russian.csv',dtype=str); nm=set(N.meaning); R=pd.read_csv(t+'i_Russian.csv',dtype=str)
for x,y in (('Andi','Komi'),('Botlikh','Komi'),('Bezhta','Erzya_Mordvin'),('Chamalal','Erzya_Mordvin')):
    r=FL.main(t+'i_'+x+'.csv',t+'i_'+y+'.csv',[t+'i_English.csv'],t+'o',quiet=True); C=r['data'].iloc[r['candidates']]; ms=list(C.meaning.astype(str))
    inn=[m for m in ms if m in nm]
    print(x,y,'| shared words',len(ms),'| meanings present in the NorthEuraLex Russian list',len(inn))
    for m in inn: print('    ',C[C.meaning.astype(str)==m].form.iloc[0],'| series',R[R.meaning==m].form.tolist()[:2],'| NEL',N[N.meaning==m].form.tolist()[:2])
print('DONE')
