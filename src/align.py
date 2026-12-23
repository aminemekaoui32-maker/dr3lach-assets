"""CTC forced alignment (torchaudio MMS_FA) of the original script, part by part -> output/words.json"""
import json,re,subprocess,sys,numpy as np,torch,torchaudio
sys.path.insert(0,'src'); from tts import GROUPS
raw=open('output/script.txt',encoding='utf8').read()
blk=[b.strip() for b in raw.split('\n\n') if b.strip()]; parts=json.load(open('output/parts.json'))
SPOKEN={'2019':'alfayn w tsaatash','1996':'alf w tsaamya w stta w tsain','16':'sttash','197':'mya w sbaa w tsain','2014':'alfayn w rbaatash','2026':'alfayn w stta w achrin','212':'mitayn w tnash','2024':'alfayn w rbaa w achrin','2012':'alfayn w tnash','snrt':'es en er te'}
M=dict(zip('ابتثجحخدذرزسشصضطظعغفقكلمنهويىةءأإآؤئ',['a','b','t','t','j','h','kh','d','d','r','z','s','sh','s','d','t','d',"a",'gh','f','q','k','l','m','n','h','w','y','a','a','','a','i','a','o','i']))
def rom(w):
    w=re.sub(r'[^\w]','',re.sub(r'[\u064b-\u0652\u0640]','',w)).lower()
    if w in SPOKEN: return SPOKEN[w].replace(' ','')
    if w and w[0] in 'وفبل' and w[1:] in SPOKEN: return M[w[0]]+SPOKEN[w[1:]].replace(' ','')
    return re.sub('[^a-z]','',''.join(M.get(c,c) for c in w))
torch.set_num_threads(4)
B=torchaudio.pipelines.MMS_FA; model=B.get_model(with_star=False); D=B.get_dict(star=None)
pcm=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','output/voice.wav','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
words=[]
for p,g in zip(parts,GROUPS):
    W=[]
    for bi in g:
        for line in blk[bi].split('\n'):
            for w in re.sub(r'،(?=\S)','، ',line).split():
                if not re.sub(r'[^\w]','',w): W[-1]['w']+=w; W[-1]['brk']=True; continue
                W.append(dict(w=w,brk=bool(re.search(r'[.،؟!:]$',w))))
            W[-1]['brk']=W[-1]['eol']=True
    off=max(0,p['start']-.1); x=torch.from_numpy(pcm[int(off*16000):int((p['end']+.1)*16000)].copy())[None]
    with torch.inference_mode(): em,_=model(x)
    r=[rom(w['w']) for w in W]; assert all(r),[w['w'] for w,q in zip(W,r) if not q]
    tok=[D[c] for q in r for c in q]; al,sc=torchaudio.functional.forced_align(em,torch.tensor([tok]),blank=0)
    sp=torchaudio.functional.merge_tokens(al[0],sc[0].exp()); k=x.shape[1]/em.shape[1]/16000; i=0
    for w,q in zip(W,r):
        s=sp[i:i+len(q)]; i+=len(q); w['s']=round(off+s[0].start*k,3); w['e']=round(off+s[-1].end*k,3); w['p']=round(float(np.mean([z.score for z in s])),2)
    print(p['part'],'mean score',round(float(np.mean([w['p'] for w in W])),2),'low:',[(w['w'],w['p'],w['s']) for w in W if w['p']<.12],flush=True); words+=W
json.dump(words,open('output/words.json','w'),ensure_ascii=False,indent=0)
