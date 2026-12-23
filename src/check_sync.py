"""Cut the FINAL video audio at 8 subtitle windows and transcribe each: must match the subtitle on screen."""
import json,base64,os,subprocess,urllib.request,sys
from concurrent.futures import ThreadPoolExecutor
T=json.load(open('output/timeline.json'))
def go(i):
    x=T[i]; f=f'/tmp/c{i}.mp3'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(max(0,x['start']-.03)),'-t',str(x['end']-x['start']+.03),'-i',sys.argv[1],'-vn','-b:a','96k',f])
    b={"contents":[{"parts":[{"text":"Transcribe this short Moroccan Darija clip verbatim in Arabic script. Output only the words."},{"inlineData":{"mimeType":"audio/mp3","data":base64.b64encode(open(f,'rb').read()).decode()}}]}]}
    for m in('gemini-3.5-flash','gemini-3.6-flash','gemini-3.8-flash','gemini-3.5-flash-lite'):
        try: return i,x['start'],x['text'],json.load(urllib.request.urlopen(urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent',json.dumps(b).encode(),{'x-goog-api-key':os.environ['GOOGLE_API_KEY'],'Content-Type':'application/json'}),timeout=25))['candidates'][0]['content']['parts'][-1]['text'].strip()
        except Exception as e: r=str(e)
    return i,x['start'],x['text'],'FAIL '+r
with ThreadPoolExecutor(4) as ex:
    for r in ex.map(go,[4,24,58,74,90,103,120,136]): print(*r,sep=' | ')
