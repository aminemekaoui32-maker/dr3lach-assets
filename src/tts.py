"""Gemini TTS (voice Mako) through the Interactions API.
Style travels as speech_metadata, so it is never read aloud."""
import base64,json,os,sys,time,random,urllib.request,urllib.error
from concurrent.futures import ThreadPoolExecutor
STYLE=("Natural Moroccan Darija, Casablanca accent. A confident, clear explainer telling a friend about a surprising "
 "money story: warm and conversational, never a formal news bulletin. Curiosity on questions, genuine surprise on "
 "reveals and big numbers, steady engaging pace, consistent volume and microphone distance.")
URL="https://generativelanguage.googleapis.com/v1beta/interactions"
# paragraph groups (blank-line separated blocks of the script)
GROUPS=[[0,1,2],[3,4,5],[6,7],[8,9,10],[11,12,13],[14],[15,16]]
def blocks():
    return [b.strip() for b in open('output/script.txt',encoding='utf8').read().split('\n\n') if b.strip()]
def tts(i,text,out):
    body={"model":"gemini-3.8-flash-tts","input":[{"type":"user_input","content":[{"type":"text","text":text,
      "annotations":[{"type":"speech_metadata","style":STYLE}]}]}],"response_format":{"type":"audio"},
      "generation_config":{"speech_config":[{"voice":"Mako"}]}}
    for a in range(7):
        try:
            r=urllib.request.Request(URL,json.dumps(body).encode(),{'x-goog-api-key':os.environ['GOOGLE_API_KEY'],'Content-Type':'application/json'})
            d=json.load(urllib.request.urlopen(r,timeout=240))
            def find(o):
                if isinstance(o,dict):
                    if isinstance(o.get('data'),str) and len(o['data'])>5000: return o
                    o=list(o.values())
                if isinstance(o,list):
                    for x in o:
                        f=find(x)
                        if f: return f
            f=find(d)
            if not f: raise ValueError('no audio: '+json.dumps(d)[:300])
            open(out,'wb').write(base64.b64decode(f['data'])); return f"{i} ok {f.get('mime_type')} {os.path.getsize(out)}"
        except urllib.error.HTTPError as e: err=f"{e.code} {e.read().decode()[:400]}"
        except Exception as e: err=repr(e)[:300]
        print(i,'retry',a,err,flush=True); time.sleep(min(60,5*2**a)+random.random()*3)
    return f"{i} FAILED {err}"
if __name__=='__main__':
    b=blocks(); assert len(b)==len(sum(GROUPS,[])),len(b)
    want=[int(x) for x in sys.argv[1:]] or range(len(GROUPS))
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(lambda i:tts(i,'\n\n'.join(b[j] for j in GROUPS[i]),f'output/tts/part{i}.wav'),want): print(r,flush=True)
