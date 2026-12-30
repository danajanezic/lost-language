"""Naming the source among candidate donor lists. FROZEN, committed and pushed before running.
The tool's header has said since section 69 that it cannot name the source of a layer. A narrower thing may be possible: when a pair
of borrowers is claimed with the source withheld, and a list of the true source stands among several candidate donor lists, including
its close relatives, does the true one come out on top?
PROCEDURE for a claimed pair (ranked, witness): the ranked list is run against each donor list alone (known source English). A donor's
  score is the number of the pair's candidate meanings that are also candidate meanings of the ranked list against that donor.
  NAMED = the donor with the highest score; a tie for first place names nothing.
SPANISH GROUP the pairs of sections 196 and 197 that were claimed with Spanish withheld (25 pairs, lists of the Americas); run again
  here with English as the only known source. Donors: Spanish, Portuguese, Catalan, Italian, French, Latin, Romanian, German, Russian.
RUSSIAN GROUP ranked = Andi, Akhvakh (Northern dialect), Bagvalal, Botlikh, Godoberi, Karata, Tindi, Chamalal, Hunzib, Bezhta
  (the first ten lists of section 194's pool), witness = Komi for the first five and Erzya Mordvin for the last five; known source
  English. Donors: Russian, Polish, Czech, Bulgarian, Serbo-Croatian, Old Church Slavonic, German, Latin, Persian, Azerbaijani.
A pair that is not claimed here is left out and reported.
CHECKS Q1 Spanish is NAMED for at least 80 percent of the claimed Spanish pairs. Q2 Russian is NAMED for at least 80 percent of the
  claimed Russian pairs. GOAL both. (Nine and ten donors: naming at random would be right about one time in ten.)
Declared: this names a source only among lists that are given, and only shows which given list fits the shared words best; if the true
source had no list, the nearest relative given would be named and nothing would show the error. Portuguese and Catalan are close to
Spanish, and the other Slavic lists to Russian, which is the difficulty tested. The Russian pairs may also hold Turkic, Persian and
Arabic words (section 194), which is why Persian and Azerbaijani stand among the donors.
python run_name_source.py <ids cldf folder> <out prefix> <results folder> x"""
import sys,os; _ids,_out,_res=sys.argv[1:4]
import find_layer as FL
import numpy as np,pandas as pd
if __name__=='__main__':
    I=pd.read_csv(_ids+'/forms.csv',dtype=str,usecols=['Language_ID','Parameter_ID','Form']); il=pd.read_csv(_ids+'/languages.csv',dtype=str); ip=pd.read_csv(_ids+'/parameters.csv',dtype=str).set_index('ID').Concepticon_ID
    tmp=os.path.dirname(os.path.abspath(_out))+'/name_tmp/'; os.makedirs(tmp,exist_ok=True)
    def lst(name):
        assert (il.Name==name).sum()==1,name; fn=tmp+name.replace(' ','_').replace('(','').replace(')','')+'.csv'
        if not os.path.exists(fn): d=I[I.Language_ID==il[il.Name==name].ID.iloc[0]]; pd.DataFrame(dict(form=d.Form,meaning=d.Parameter_ID.map(ip))).dropna().to_csv(fn,index=False)
        return fn
    a=pd.read_csv(_res+'/both_visible.csv'); b=pd.read_csv(_res+'/claim_list.csv'); sp=pd.concat([a[(a.kind=='case')&a.claimed],b[(b.kind=='case')&b.claimed]]); SP=list(zip(sp.ranked,sp.witness))
    R=['Andi','Akhvakh (Northern dialect)','Bagvalal','Botlikh','Godoberi','Karata','Tindi','Chamalal','Hunzib','Bezhta']; RU=[(x,'Komi' if i<5 else 'Erzya Mordvin') for i,x in enumerate(R)]
    G={'Spanish':(SP,['Spanish','Portuguese','Catalan','Italian','French','Latin','Romanian','German','Russian']),'Russian':(RU,['Russian','Polish','Czech','Bulgarian','Serbo-Croatian','Old Church Slavonic','German','Latin','Persian','Azerbaijani'])}
    EN=[lst('English')]; cache={}; out=[]
    def dm(x,d):
        if (x,d) not in cache: r=FL.main(lst(x),lst(d),EN,tmp+'o',quiet=True); cache[(x,d)]=set(r['data'].iloc[r['candidates']].meaning.astype(str))
        return cache[(x,d)]
    for truth,(pairs,donors) in G.items():
        for x,y in pairs:
            r=FL.main(lst(x),lst(y),EN,tmp+'o',quiet=True); ms=list(r['data'].iloc[r['candidates']].meaning.astype(str)); row=dict(truth=truth,ranked=x,witness=y,candidates=len(ms),claimed=bool(r['claimed']))
            if r['claimed']:
                sc={d:sum(m in dm(x,d) for m in ms) for d in donors}; top=max(sc.values()); first=[d for d in donors if sc[d]==top]; row['named']=first[0] if len(first)==1 and top>0 else 'none'; row['right']=bool(row['named']==truth); row['scores']=' '.join(f'{d}:{sc[d]}' for d in sorted(sc,key=sc.get,reverse=True)[:4])
            out.append(row); print(row,flush=True)
    o=pd.DataFrame(out); o.to_csv(_out+'_name_source.csv',index=False); pd.set_option('display.width',250); print(o.to_string(index=False)); c=o[o.claimed]; g=c.groupby('truth',sort=False).right.agg(['sum','count']); print(g.to_string()); print(c.groupby(['truth','named']).size().to_string())
    ok=all(g.loc[t,'sum']/g.loc[t,'count']>=.8 for t in g.index) and len(g)==2
    print(f"claimed pairs {len(c)} of {len(o)} | Q1 Spanish named {int(g.loc['Spanish','sum'])} of {int(g.loc['Spanish','count'])} | Q2 Russian named {int(g.loc['Russian','sum'])} of {int(g.loc['Russian','count'])} (needed 80 percent each) | GOAL {'MET' if ok else 'MISSED'}"); print('DONE')
