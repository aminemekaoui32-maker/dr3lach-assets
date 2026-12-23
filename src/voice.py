"""Join TTS parts (level-matched, natural 0.45s gaps) -> voice_raw.wav, then enhance -> voice.wav"""
import subprocess,re,json,numpy as np,wave
def sh(*a): return subprocess.run(a,capture_output=True,text=True)
def lufs(f):
    e=sh('ffmpeg','-hide_banner','-nostats','-i',f,'-af','ebur128=peak=true','-f','null','-').stderr[-900:]
    return float(re.findall(r'I:\s+(-?[\d.]+)',e)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+)',e)[-1]),float(re.findall(r'LRA:\s+(-?[\d.]+)',e)[-1])
SR=24000; out=[]; off=0; info=[]
for i in range(7):
    w=wave.open(f'output/tts/part{i}.wav'); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float64)/32768
    n=240; r=np.sqrt(np.convolve(x**2,np.ones(n)/n,'same')); on=np.where(r>10**(-42/20))[0]
    a=max(0,on[0]-int(.04*SR)); b=min(len(x),on[-1]+int(.12*SR)); x=x[a:b].copy()
    x*=10**((-20.5-lufs(f'output/tts/part{i}.wav')[0])/20)
    # shorten any pause above .75s to .6s
    r=np.sqrt(np.convolve(x**2,np.ones(n)/n,'same')); q=r<10**(-42/20); keep=np.ones(len(x),bool); s=None
    for k in range(len(q)+1):
        if k<len(q) and q[k]: s=k if s is None else s
        elif s is not None:
            if k-s>.75*SR: c=(k-s)-int(.6*SR); m=(s+k)//2; keep[m-c//2:m-c//2+c]=False
            s=None
    x=x[keep]; f=int(.008*SR); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f)
    info.append(dict(part=i,start=round(off/SR,3),end=round((off+len(x))/SR,3))); out.append(x); off+=len(x)
    if i<6: g=int(.45*SR); out.append(np.zeros(g)); off+=g
x=np.concatenate(out); print('max',abs(x).max()); x=np.clip(x,-.999,.999)
w=wave.open('output/voice_raw.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype(np.int16).tobytes()); w.close()
json.dump(info,open('output/parts.json','w'))
C=("aresample=48000:resampler=soxr,afftdn=nr=6:nf=-50,highpass=f=75,equalizer=f=300:t=q:w=1.2:g=-2,equalizer=f=130:t=q:w=1:g=1.5,"
   "equalizer=f=4000:t=q:w=1.5:g=2,highshelf=f=10000:g=1.5,deesser=i=0.4,acompressor=threshold=-20dB:ratio=3:attack=10:release=120:makeup=1.41,alimiter=limit=0.95:level=false")
e=sh('ffmpeg','-hide_banner','-nostats','-i','output/voice_raw.wav','-af',C+',loudnorm=I=-16:TP=-1.5:LRA=9:print_format=json','-f','null','-').stderr
j=json.loads(e[e.rindex('{'):e.rindex('}')+1]); print(j)
L=f"loudnorm=I=-16:TP=-1.5:LRA=9:linear=true:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}"
sh('ffmpeg','-y','-i','output/voice_raw.wav','-af',C+','+L+',aresample=48000','-c:a','pcm_s24le','output/voice.wav')
open('output/voice_chain.txt','w').write(C+','+L+'\n')
for f in('output/voice_raw.wav','output/voice.wav'):
    print(f,lufs(f),sh('ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f).stdout.strip())
    for b in('lowpass=f=200','highpass=f=250,lowpass=f=500','highpass=f=3000,lowpass=f=5000','highpass=f=6000,lowpass=f=9000','highpass=f=9000'):
        print('  ',b,re.findall(r'mean_volume: (.*)',sh('ffmpeg','-hide_banner','-i',f,'-af',b+',volumedetect','-f','null','-').stderr)[0])
