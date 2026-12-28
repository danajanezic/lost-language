"""Top-k score that treats ties fairly: words with equal scores share the remaining places at random (expected value).
Before 28 December 2026 the scripts used a plain sort. Test lists put loans first, so when the model gave every word the same score
the loans filled the top places by position alone. Found in review: https://github.com/danajanezic/lost-language/issues/1"""
import numpy as np
def top_share(y,score,k=20):
    y=np.asarray(y)>0; s=np.asarray(score,float); k=min(k,len(s)); cut=np.sort(s)[::-1][k-1]; above=s>cut; tie=s==cut
    return (y[above].sum()+(k-above.sum())*y[tie].mean())/k
