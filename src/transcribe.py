import json,subprocess,numpy as np
from faster_whisper import WhisperModel
A=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','output/voice.wav','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
m=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=4)
s,_=m.transcribe(A,language='ar',word_timestamps=True,beam_size=3,vad_filter=False,condition_on_previous_text=False)
o=[]
for x in s:
    for w in x.words: o.append(dict(w=w.word.strip(),s=round(w.start,3),e=round(w.end,3),p=round(w.probability,2)))
    print(round(x.end,1),x.text,flush=True)
json.dump(o,open('output/transcript.json','w'),ensure_ascii=False,indent=0)
