"""Recurring pieces with the roles swapped: a blind test of the gain. FROZEN and committed before running.
Section 121 could test only safety, because every pair with a Chinese layer and a syllable-marking WITNESS had been used. find_pieces.py also
works the other way round ("swap"): the RANKED language marks its syllables and the witness's words are cut. That opens pairs never run with
the pieces: Vietnamese and White Hmong ranked, Japanese (which marks no syllables) as witness. find_pieces.py reproduces section 121's
figure for Japanese with Mandarin (94 candidates, 75 Chinese-labelled) and has not been run with "swap" on anything.
TEST PAIRS (swap)   Vietnamese with Japanese; White Hmong with Japanese.
CONTROLS (swap)     Mandarin with Hausa; Vietnamese with Swahili; White Hmong with Yaqui; Mandarin with Otomi; Vietnamese with Imbabura Quechua;
                    White Hmong with Kanuri.
CHECKS Q1 Vietnamese with Japanese: both together lists at least 1.3 times as many Chinese-labelled words as sound alone.
       Q2 Vietnamese with Japanese: at least 60 percent of the both-together candidates are Chinese-labelled.
       Q3 over the six controls, both together lists at most 10 words more than sound alone in all, and no control more than 5 more.
GOAL: all three. White Hmong with Japanese is reported without a bar (its Chinese words are mostly single syllables).
Seen before: Vietnamese with Japanese by sound alone (sections 118, 119: about 13 to 36 candidates depending on the set-aside).
python run_pieces_swap.py <ids cldf folder> <out prefix> x x"""
import sys,os,subprocess,re
if __name__=='__main__':
    ids,out=sys.argv[1],sys.argv[2]; here=os.path.dirname(os.path.abspath(__file__)); rows=[]
    for kind,a,b in [('test','Vietnamese','Japanese'),('test','WhiteHmong','Japanese'),('control','MandarinChinese','Hausa'),('control','Vietnamese','Swahili'),('control','WhiteHmong','Yaqui'),('control','MandarinChinese','Otomi'),('control','Vietnamese','ImbaburaQuechua'),('control','WhiteHmong','Kanuri')]:
        t=subprocess.run([sys.executable,here+'/find_pieces.py',ids,out,'x','x',a,b,'swap'],capture_output=True,text=True).stdout
        g=lambda name: [int(x) for x in re.search(name+r" \| candidates (\d+) \| Chinese-labelled (\d+)",t).groups()]
        s,c,bt=g('sound alone'),g('recurring pieces alone'),g('both together'); rows.append((kind,a,b,s[0],s[1],c[0],c[1],bt[0],bt[1])); print(rows[-1],flush=True)
    import pandas as pd
    o=pd.DataFrame(rows,columns=['kind','ranked','witness','sound','sound_chinese','pieces','pieces_chinese','both','both_chinese']); o.to_csv(out+'_pieces_swap.csv',index=False); print(o.to_string(index=False)); v=o.iloc[0]; K=o[o.kind=='control']; d=K.both-K.sound
    q1=v.both_chinese/max(v.sound_chinese,1); q2=v.both_chinese/max(v.both,1)
    print(f"Q1 {v.both_chinese} / {v.sound_chinese} = {q1:.2f} (needed 1.3) | Q2 {v.both_chinese} of {v.both} = {q2:.3f} (needed .60) | Q3 controls difference {int(d.sum())} (at most 10), largest {int(d.max())} (at most 5) |",'GOAL MET' if q1>=1.3 and q2>=.6 and d.sum()<=10 and d.max()<=5 else 'GOAL MISSED'); print('DONE')
