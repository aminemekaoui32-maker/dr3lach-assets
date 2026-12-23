"""voice + looped music (sidechain ducked) + sparse SFX -> output/mix.wav (-14 LUFS, TP -1.5)"""
import json,subprocess,re,numpy as np
SR=48000; DUR=242.5; N=int(SR*DUR)
def load(f,af=None): 
    r=subprocess.run(['ffmpeg','-v','error','-i',f]+(['-af',af] if af else [])+['-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(r,np.float32).reshape(-1,2).astype(np.float64)
def rms(x): return 20*np.log10(np.sqrt(np.mean(x**2))+1e-9)
def lufs(f):
    e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr[-900:]
    return [float(re.findall(k+r':\s+(-?[\d.]+)',e)[-1]) for k in('I','LRA','Peak')]
v=np.zeros((N,2)); x=load('output/voice.wav'); v[:len(x)]=x[:N]; VL=-16.0
# music: equal-power crossfaded loop
m=load('assets/music/Deliberate_Thought.mp3','highpass=f=60,equalizer=f=2500:t=q:w=1:g=-3'); on=np.where(abs(m).max(1)>.01)[0]; m=m[on[0]:on[-1]]; F=3*SR; body=m[:len(m)-4*SR]
o=np.zeros((N+len(body),2)); p=0; r=np.sin(np.linspace(0,np.pi/2,F))[:,None]
while p<N:
    b=body.copy()
    if p: b[:F]*=r
    b[-F:]*=r[::-1]; o[p:p+len(b)]+=b; p+=len(b)-F
m=o[:N]; m*=10**((VL-22-(-17.7))/20)          # -22 dB under the voice in gaps
env=np.abs(v).max(1); h=480; e=env[:N//h*h].reshape(-1,h).max(1); g=np.ones(len(e)); s=0.
for i,q in enumerate(e):                          # ducking: 40 ms attack, 450 ms release, -4 dB
    t=1. if q>.03 else 0.; s+= (t-s)*(.22 if t>s else .022); g[i]=10**(-4*s/20)
m*=np.interp(np.arange(N),np.arange(len(g))*h,g)[:,None]
m[:SR]*=np.linspace(0,1,SR)[:,None]; m[-2*SR:]*=np.linspace(1,0,2*SR)[:,None]
fx=np.zeros((N,2)); T=lambda d:np.arange(int(SR*d))/SR
def st(y): return np.column_stack([y,y])
imp=load('assets/sfx/impact_meijstro.mp3'); wh=load('assets/sfx/whoosh_qubodup.mp3','highpass=f=150,lowpass=f=9000'); nt=load('assets/sfx/syn-notification.wav')
t=T(.5); line=st(sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*d) for f,a,d in((1175,1,11),(1760,.55,13),(2350,.2,18)))*np.minimum(1,t/.004))
t=T(.55); q=np.random.default_rng(4).standard_normal(len(t)); q=np.convolve(q,np.ones(9)/9,'same')*(t/.55)**2.2; hook=np.vstack([st(q)*.0,imp]); 
def put(y,at,db):                                 # db = level relative to voice loudness, by short-term peak RMS
    w=2400; pk=max(rms(y[i:i+w]) for i in range(0,max(1,len(y)-w),w)); y=y*10**((VL+db-pk)/20); i=max(0,int(at*SR)); k=min(len(y),N-i); fx[i:i+k]+=y[:k]; print(f'{at:7.2f}s {db} dB')
for at,k in json.load(open('output/sfx_cues.json')):
    y,db={'hook':(imp,-8),'boom':(imp,-9),'line':(line,-13),'whoosh':(wh,-13),'notif':(nt,-11)}[k]; print(k,end=' '); put(y,at,db)
def save(f,x): 
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_s24le',f],stdin=subprocess.PIPE); p.communicate(x.astype(np.float32).tobytes())
save('/tmp/pre.wav',v+m+fx); I=lufs('/tmp/pre.wav')[0]; G=-14-I
for _ in range(3):
    subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/pre.wav','-af',f'volume={G:.2f}dB,aresample=192000,alimiter=limit={10**(-1.8/20):.4f}:attack=4:release=80:level=false,aresample={SR}','-t',str(DUR),'-c:a','pcm_s24le','output/mix.wav'])
    r=lufs('output/mix.wav'); print('gain',round(G,2),'I/LRA/TP',r); G+=-14-r[0]
    if abs(r[0]+14)<.1: break
sp=e>.03; idx=np.repeat(sp,h); k=len(idx); print('music vs voice while speaking: %.1f dB'%(rms(m[:k][idx])-rms(v[:k][idx])), '| in pauses music rms %.1f'%rms(m[:k][~idx]))
