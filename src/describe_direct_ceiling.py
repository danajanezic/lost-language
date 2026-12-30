"""Description, no goal: how many of the source's words do the lists hold at all? Sections 188 to 191 blame the misses of the
absent-source case on lists that share few of the source's words. Here each of the 16 ranked lists of sections 190 and 191 is run against
the source itself (Spanish or Russian; known source English), which the absent-source runs were not allowed to see. For each list: the
candidates against the source (the ceiling), and of those how many are ALSO candidates against the source in at least one, and in at
least two, of the four witnesses under the same meaning (the words a witness could show at all).
python describe_direct_ceiling.py <ids cldf folder> <out prefix> x x"""
import sys,os; _ids,_out=sys.argv[1:3]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ip=pd.read_csv(_ids+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
    tmp=os.path.dirname(os.path.abspath(_out))+'/ceil_tmp/'; os.makedirs(tmp,exist_ok=True); out=[]
    def lst(name):
        assert (il.Name==name).sum()==1,name; d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; fn=tmp+name.replace(' ','_')+'.csv'; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False); return fn
    SA=['Mapudungun','Yagua','Toba','Guaraní']; CA=['Chechen','Lak','Avar','Kumyk']; EN=[lst('English')]
    def cand_meanings(a,src):
        r=FL.main(lst(a),lst(src),EN,tmp+'o',quiet=True); D=r['data']; return set(D.iloc[r['candidates']].meaning.astype(str)),r
    WM={}
    for src,ws in (('Spanish',SA),('Russian',CA)):
        for w in ws: WM[w]=cand_meanings(w,src)[0]; print(w,src,len(WM[w]),flush=True)
    G=[(a,'Spanish',SA) for a in ('Tacana','Chipaya','Itonama','Cayuvava','Páez','Ayoreo','Cavineña','Ese Ejja','Catuquina','Ignaciano','Chorote','Araona')]+[(a,'Russian',CA) for a in ('Mansi','Erzya Mordvin','Komi','Nenets')]
    for a,src,ws in G:
        m,r=cand_meanings(a,src); n=np.array([sum(x in WM[w] for w in ws) for x in m]); out.append(dict(ranked=a,source=src,z=round(r['z'],1),candidates_against_source=len(r['candidates']),meanings=len(m),also_in_one_witness=int((n>=1).sum()),also_in_two_witnesses=int((n>=2).sum()))); print(out[-1],flush=True)
    o=pd.DataFrame(out); o.to_csv(_out+'_direct_ceiling.csv',index=False); print(o.to_string(index=False)); print('witness candidates against the source:',{w:len(v) for w,v in WM.items()}); print('DONE')
