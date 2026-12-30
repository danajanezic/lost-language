"""Recurring pieces as a second kind of evidence, tested on pairs it was not developed on. FROZEN and committed before running.
Sound-for-sound comparison lists about an eighth of the Chinese layer (section 117), and correspondences learned even from the true pairs do not
help (dev_chinese_oracle.py). dev_chunks2.py adds evidence that uses no sound similarity: a word of the ranked language fits a witness word of the
same meaning if it can be cut into one stretch of sounds per witness syllable such that each stretch-syllable pair recurs in OTHER word pairs
more than chance (weakest piece counts; witness words of two syllables or more). The two evidences are added as logs and the list cut as in the tool.
Developed on Japanese with Mandarin and Vietnamese with Mandarin (true pairs listed 41 to 78 of 222 and 19 to 36 of 134): not test figures.
TEST PAIRS (the witness must mark its syllables): Japanese with Vietnamese; White Hmong with Mandarin; White Hmong with Vietnamese; Thai with Vietnamese.
CONTROLS (no Chinese layer on the ranked side): Swahili with Mandarin; Hausa with Vietnamese; Imbabura Quechua with Mandarin.
dev_chunks2.py is run unchanged with the options "min 2" and its three lists read (sound alone, recurring pieces alone, both together).
CHECKS Q1 pooled over the test pairs, both together lists at least 1.5 times as many Chinese-labelled words as sound alone.
       Q2 pooled, at least 60 percent of the both-together candidates are Chinese-labelled.
       Q3 the three controls give at most 10 both-together candidates in all.
GOAL: all three.
python run_chunks.py <ids cldf folder> <out prefix> x x"""
import sys,os,subprocess,re
if __name__=='__main__':
    ids,out=sys.argv[1],sys.argv[2]; here=os.path.dirname(os.path.abspath(__file__)); rows=[]
    for kind,a,b in [('test','Japanese','Vietnamese'),('test','WhiteHmong','MandarinChinese'),('test','WhiteHmong','Vietnamese'),('test','Thai','Vietnamese'),('control','Swahili','MandarinChinese'),('control','Hausa','Vietnamese'),('control','ImbaburaQuechua','MandarinChinese')]:
        r=subprocess.run([sys.executable,here+'/dev_chunks2.py',ids,out,'x','x',a,b,'min','2'],capture_output=True,text=True); t=r.stdout; print(t[-900:],flush=True)
        g=lambda name: [int(x) for x in re.search(name+r" \| candidates (\d+) \| Chinese-labelled (\d+)",t).groups()]
        s,c,bt=g('sound alone'),g('recurring pieces alone'),g('both together'); rows.append((kind,a,b,s[0],s[1],c[0],c[1],bt[0],bt[1]))
    import pandas as pd
    o=pd.DataFrame(rows,columns=['kind','ranked','witness','sound','sound_chinese','pieces','pieces_chinese','both','both_chinese']); o.to_csv(out+'_chunks.csv',index=False); print(o.to_string(index=False)); T=o[o.kind=='test']; K=o[o.kind=='control']
    q1=T.both_chinese.sum()/max(T.sound_chinese.sum(),1); q2=T.both_chinese.sum()/max(T.both.sum(),1); q3=int(K.both.sum())
    print(f"Q1 Chinese-labelled listed, both over sound {T.both_chinese.sum()} / {T.sound_chinese.sum()} = {q1:.2f} (needed 1.5) | Q2 Chinese-labelled share of both-together candidates {T.both_chinese.sum()} of {T.both.sum()} = {q2:.3f} (needed .60) | Q3 control candidates {q3} (at most 10) |",'GOAL MET' if q1>=1.5 and q2>=.6 and q3<=10 else 'GOAL MISSED'); print('DONE')
