"""voice over only (no music, no effects), mastered to -14 LUFS / TP <= -1.5 dB: voice_only.py in.wav out.wav duration"""
import subprocess,re,sys
i,o,d=sys.argv[1:4]
def m(f):
    e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr[-900:]
    return [float(re.findall(k+r':\s+(-?[\d.]+)',e)[-1]) for k in('I','LRA','Peak')]
G=-14-m(i)[0]
for _ in range(4):
    subprocess.run(['ffmpeg','-v','error','-y','-i',i,'-af',f'volume={G:.2f}dB,aresample=192000,alimiter=limit={10**(-1.9/20):.4f}:attack=4:release=80:level=false,aresample=48000,apad','-t',d,'-ac','2','-c:a','pcm_s24le',o],check=True)
    r=m(o); G+=-14-r[0]
    if abs(r[0]+14)<.1: break
print(o,'I/LRA/TP',r)
