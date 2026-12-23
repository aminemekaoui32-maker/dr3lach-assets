"""Transcribe every TTS part with Gemini and diff it against the script."""
import base64,json,os,re,subprocess,sys,time,difflib,urllib.request,urllib.error
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,'src'); from tts import blocks,GROUPS
def norm(s):
    s=re.sub(r'[\u064b-\u0652\u0640]','',s); s=re.sub('[أإآ]','ا',s).replace('ى','ي').replace('ة','ه')
    return re.sub(r'[^\w\s]',' ',s).split()
def tr(i):
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'output/tts/part{i}.wav','-b:a','96k',f'/tmp/p{i}.mp3'],check=True)
    a=base64.b64encode(open(f'/tmp/p{i}.mp3','rb').read()).decode()
    b={"contents":[{"parts":[{"text":"Transcribe this Moroccan Darija audio verbatim in Arabic script, every word exactly as spoken from the very first sound, including any repeated, extra or English words. Write numbers as digits when it is a year or a count. Output only the transcript."},{"inlineData":{"mimeType":"audio/mp3","data":a}}]}]}
    for m in ['gemini-3.5-flash','gemini-3.8-flash','gemini-3.6-flash','gemini-3.5-flash-lite']:
        try:
            r=urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent',json.dumps(b).encode(),{'x-goog-api-key':os.environ['GOOGLE_API_KEY'],'Content-Type':'application/json'})
            return m,json.load(urllib.request.urlopen(r,timeout=45))['candidates'][0]['content']['parts'][-1]['text']
        except Exception as e: err=repr(e)[:80]
    return 'FAIL',err
b=blocks()
with ThreadPoolExecutor(7) as ex:
    for i,(m,t) in enumerate(ex.map(tr,range(len(GROUPS)))):
        s=norm('\n'.join(b[j] for j in GROUPS[i])); h=norm(t); sm=difflib.SequenceMatcher(None,s,h,autojunk=False)
        print(f'== {i} {m} script={len(s)} heard={len(h)} ratio={sm.ratio():.2f}')
        for op,a1,a2,b1,b2 in sm.get_opcodes():
            if op!='equal': print('  ',op,' '.join(s[a1:a2]),'=>',' '.join(h[b1:b2]))
