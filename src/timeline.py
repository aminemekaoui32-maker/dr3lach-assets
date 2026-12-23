"""Align the ORIGINAL script to the voice -> output/timeline.json"""
import json,re,difflib
words=json.load(open('output/words.json'))   # from src/align.py (CTC forced alignment)
BAD=set('ف في على من ديال اللي ما كان كانت حتى باش بلي واش شحال هاد غير إلا لا كل حسب يعني كاع هي هو ها و غادي مليون حوالي الشركة رئيس الوزير سعد بقا وبقا كيعفي الشطار وشركات وهادي ليها لقى يديرو يراجعو والناس كيعفيه تقدر تمشي دخل ليهم للوكالة وتقول قانون السمعي برنامج هاديك ديك المكتب عندو داكشي قبل ولكن وفين عبر كل_ حيت لصندوق خاص بريال ماشي علاش أما وإلا ربعة ثلاثة جوج خمستاش عشرين عشرة وعشرين ستين وأربعين ثمانين خمسة خمسين 212 197 فاتح شكون النص والناس'.split())
out=[]; seg=[]
def split(seg):
    N=len(seg); best=[(0,None)]+[(1e9,None)]*N
    for j in range(1,N+1):
        for i in range(max(0,j-6),j):
            t=' '.join(w['w'] for w in seg[i:j]); L=j-i
            c=abs(L-4.3)*1.2+max(0,len(t)-32)*2+(9 if L==1 else 5 if L==2 else 0)+max(0,.9-(seg[j-1]['e']-seg[i]['s']))*8
            if j<N:
                if re.sub(r'[،.:؟!]','',seg[j-1]['w']) in BAD: c+=9
                if seg[j]['w'] in('ف','المية','ريال','درهم','درهم.','ديال'): c+=4
                c+= -3 if seg[j-1]['brk'] else 0
            for k in range(i,j-1):
                if re.search(r'[.؟!:]$',seg[k]['w']): c+=14
                elif seg[k]['brk']: c+=2.5
            if best[i][0]+c<best[j][0]: best[j]=(best[i][0]+c,i)
    j=N; r=[]
    while j: i=best[j][1]; r.append(seg[i:j]); j=i
    return r[::-1]
for w in words:
    seg.append(w)
    if w.get('eol'): out+=split(seg); seg=[]
tl=[dict(i=k,text=' '.join(w['w'] for w in c),start=c[0]['s'],end=c[-1]['e']) for k,c in enumerate(out)]
for a,b in zip(tl,tl[1:]): a['end']=round(min(b['start'],a['end']+.35),3)
json.dump(tl,open('output/timeline.json','w'),ensure_ascii=False,indent=1)
assert ' '.join(x['text'] for x in tl).split()==[w['w'] for w in words]
for x in tl: print(x['i'],x['start'],x['end'],x['text'])
