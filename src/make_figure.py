"""Draw small_share_test.png from step2_minority.csv and step3_known_answers.csv (run inside results/)."""
import pandas as pd,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
a=pd.read_csv('step2_minority.csv',usecols=['test','share','top20']); b=pd.read_csv('step3_known_answers.csv',usecols=['language','share','top20']); b['test']=b.language.map({'Akkadian':'Akkadian: Sumerian loans','Sumerian':'Sumerian: Akkadian loans'})
A=pd.concat([a,b]); A=A[(A.share>0)&(A.share<.5)]; A['right']=A.top20*20; g=A.groupby(['test','share']).right.agg(['mean','min','max'])
names={'invented':'Invented languages','Russian: Turkic':'Russian: Turkic loans','Russian: German':'Russian: German loans','Estonian: Middle Low German':'Estonian: Low German loans','Hungarian: Slavic':'Hungarian: Slavic loans','Hungarian: Latin':'Hungarian: Latin loans','Akkadian: Sumerian loans':'Akkadian: Sumerian loans','Sumerian: Akkadian loans':'Sumerian: Akkadian loans'}
fig,ax=plt.subplots(2,4,figsize=(9,5),sharex=True,sharey=True,layout='constrained'); X=[5,10,20,40]
for x,(k,t) in zip(ax.flat,names.items()):
    q=g.loc[k]; old=k.startswith(('Akk','Sum')); x.plot(X,[v/5 for v in X],ls='--',lw=1,color='#6B6B6B'); x.errorbar([round(v*100) for v in q.index],q['mean'],yerr=[q['mean']-q['min'],q['max']-q['mean']],color='#B5431F' if old else '#2F5D8A',marker='s' if old else 'o',ms=5,capsize=2.5)
    x.set_title(t.replace(': ',':\n'),loc='left',fontsize=11); x.set_xticks(X); x.set_ylim(-1,21); x.set_yticks([0,5,10,15,20]); x.spines[['top','right']].set_visible(False)
ax[0,0].text(22,1.2,'random picks',fontsize=10,color='#555555'); fig.supxlabel('Loans as a share of the list (%)',fontsize=11); fig.supylabel('Real loans among the top 20 picks',fontsize=11); fig.savefig('small_share_test.png',dpi=200)
