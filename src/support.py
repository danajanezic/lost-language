"""Does every language support the shared source, or does one strong pair carry the rest? (question from issue #2)
For each language: the evidence pooled over the pairs it takes part in, against the same words with meanings shuffled."""
import itertools,numpy as np, run_shared2 as R2
def evidence(tab,pairs,nperm):
    """z for the whole set, for every pair, and for every language"""
    L=[R2.lr(tab,p.x,p.bor) for p in pairs]; N=[[(R2.lr(tab,*p.null[q]),p.null[q][1]) for q in range(nperm)] for p in pairs]; al=np.concatenate
    def z(ix):
        o=R2.stat(al([L[i] for i in ix]),al([pairs[i].bor for i in ix])); n=np.array([R2.stat(al([N[i][q][0] for i in ix]),al([N[i][q][1] for i in ix])) for q in range(nperm)]); return (o-n.mean())/max(n.std(),1.)
    ls=sorted({x for p in pairs for x in (p.a,p.b)}); return z(range(len(pairs))),{f'{p.a}~{p.b}':z([i]) for i,p in enumerate(pairs)},{l:z([i for i,p in enumerate(pairs) if l in (p.a,p.b)]) for l in ls}
