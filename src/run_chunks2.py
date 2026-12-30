"""Recurring pieces, repaired, tested again. FROZEN and committed before running.
Section 119: the evidence reached the Chinese layer but also listed words for pairs that share nothing, because words built on one stem
(son-in-law, daughter-in-law; evening meal, midday meal) support each other. Two repairs, developed on Japanese, Vietnamese and Thai with
Mandarin or Vietnamese and on Hausa with Vietnamese (all seen; not test figures): option "stem", a recurrence counts only if it comes from a
different word of the ranked language, sharing with the word in hand no longer run of sounds than the stretch itself; option "excl", a
stretch that is a whole word translated by that one witness syllable counts for nothing. dev_chunks2.py is run with "min 2 stem excl".
TEST PAIRS  fresh: Vietnamese with White Hmong; Japanese with White Hmong.
            seen with the unrepaired version in section 119: Japanese with Vietnamese; White Hmong with Mandarin; White Hmong with Vietnamese; Thai with Vietnamese.
CONTROLS    fresh: Swahili with Vietnamese; Kanuri with Mandarin; Yaqui with Vietnamese; Otomi with Mandarin; Hawaiian with Vietnamese; Sakha with Mandarin.
            seen in section 119: Swahili with Mandarin; Hausa with Vietnamese; Imbabura Quechua with Mandarin.
CHECKS Q1 pooled over the six test pairs, both together lists at least 1.5 times as many Chinese-labelled words as sound alone.
       Q2 pooled over the six, at least 60 percent of the both-together candidates are Chinese-labelled.
       Q3 over the nine controls, both together lists at most 10 words more than sound alone, in all.
GOAL: all three.
python run_chunks2.py <ids cldf folder> <out prefix> x x"""
import sys,os,subprocess,re
if __name__=='__main__':
    ids,out=sys.argv[1],sys.argv[2]; here=os.path.dirname(os.path.abspath(__file__)); rows=[]
    T=[('Vietnamese','WhiteHmong'),('Japanese','WhiteHmong'),('Japanese','Vietnamese'),('WhiteHmong','MandarinChinese'),('WhiteHmong','Vietnamese'),('Thai','Vietnamese')]
    K=[('Swahili','Vietnamese'),('Kanuri','MandarinChinese'),('Yaqui','Vietnamese'),('Otomi','MandarinChinese'),('Hawaiian','Vietnamese'),('Sakha','MandarinChinese'),('Swahili','MandarinChinese'),('Hausa','Vietnamese'),('ImbaburaQuechua','MandarinChinese')]
    for kind,a,b in [('test',)+x for x in T]+[('control',)+x for x in K]:
        r=subprocess.run([sys.executable,here+'/dev_chunks2.py',ids,out,'x','x',a,b,'min','2','stem','excl'],capture_output=True,text=True); t=r.stdout
        g=lambda name: [int(x) for x in re.search(name+r" \| candidates (\d+) \| Chinese-labelled (\d+)",t).groups()]
        s,c,bt=g('sound alone'),g('recurring pieces alone'),g('both together'); rows.append((kind,a,b,s[0],s[1],c[0],c[1],bt[0],bt[1])); print(rows[-1],flush=True)
    import pandas as pd
    o=pd.DataFrame(rows,columns=['kind','ranked','witness','sound','sound_chinese','pieces','pieces_chinese','both','both_chinese']); o.to_csv(out+'_chunks2.csv',index=False); print(o.to_string(index=False)); Tt=o[o.kind=='test']; Kk=o[o.kind=='control']
    q1=Tt.both_chinese.sum()/max(Tt.sound_chinese.sum(),1); q2=Tt.both_chinese.sum()/max(Tt.both.sum(),1); q3=int((Kk.both-Kk.sound).sum())
    print(f"Q1 Chinese-labelled listed, both over sound {Tt.both_chinese.sum()} / {Tt.sound_chinese.sum()} = {q1:.2f} (needed 1.5) | Q2 Chinese-labelled share {Tt.both_chinese.sum()} of {Tt.both.sum()} = {q2:.3f} (needed .60) | Q3 controls, both minus sound {q3} (at most 10; both {int(Kk.both.sum())}, sound {int(Kk.sound.sum())}) |",'GOAL MET' if q1>=1.5 and q2>=.6 and q3<=10 else 'GOAL MISSED'); print('DONE')
