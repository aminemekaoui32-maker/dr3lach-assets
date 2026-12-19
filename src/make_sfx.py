import numpy as np, wave, os
SR=48000; OUT="/home/user/dr3lach-assets/assets/sfx"
rng=np.random.default_rng(3)
def save(n,x,peak=0.89):
    x=x/(np.abs(x).max()+1e-9)*peak; s=(np.column_stack([x,x])*32767).astype(np.int16)
    w=wave.open(f"{OUT}/syn-{n}.wav","wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(s.tobytes()); w.close()
t=lambda d: np.arange(int(SR*d))/SR
def fade(x,a=0.002,r=0.01):
    n=len(x); e=np.ones(n); A=int(SR*a); R=int(SR*r); e[:A]=np.linspace(0,1,A); e[-R:]*=np.linspace(1,0,R); return x*e
def onepole(x,k):
    y=np.empty_like(x); a=0.0
    for i,v in enumerate(x): a+=k*(v-a); y[i]=a
    return y
# impact: 55Hz sine w/ pitch drop + short filtered noise burst + decay
T=t(1.3); f=95*np.exp(-T*5)+52; ph=2*np.pi*np.cumsum(f)/SR
body=np.sin(ph)*np.exp(-T*3.2); sub=np.sin(2*np.pi*55*T)*np.exp(-T*2.2)*0.6
nb=onepole(rng.standard_normal(len(T)),0.25)*np.exp(-T*38)*0.9
save("impact",fade(body+sub+nb,0.001,0.05))
# swoosh: noise through moving bandpass (two one-poles), 0.35s, smooth bell env
def swoosh(d,lo,hi):
    T=t(d); n=rng.standard_normal(len(T)); k=np.linspace(lo,hi,len(T))
    y=np.empty_like(n); a=b=0.0
    for i,v in enumerate(n): a+=k[i]*(v-a); b+=k[i]*0.5*(a-b); y[i]=a-b
    return fade(y*np.sin(np.pi*T/d)**2,0.003,0.02)
save("swoosh",swoosh(0.35,0.03,0.4)); save("swoosh-soft",swoosh(0.3,0.04,0.25))
# pop: 0.06s sine pitch down
T=t(0.07); f=1100*np.exp(-T*40)+300; save("pop",fade(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-T*45),0.0005,0.01))
# shutter: two short clicks
def click(d=0.025,fc=0.5):
    T=t(d); return onepole(rng.standard_normal(len(T)),fc)*np.exp(-T*260)+0.4*np.sin(2*np.pi*3200*T)*np.exp(-T*400)
sh=np.zeros(int(SR*0.22)); c1=click(); c2=click(0.03,0.35); sh[:len(c1)]+=c1; o=int(SR*0.11); sh[o:o+len(c2)]+=c2*0.8
save("shutter",fade(sh,0.0005,0.01))
# gavel: two wood-like knocks (resonant decaying partials)
def knock(d=0.28):
    T=t(d); y=sum(a*np.sin(2*np.pi*f*T)*np.exp(-T*dk) for f,a,dk in [(420,1,28),(780,.6,40),(1210,.35,55),(2100,.15,80)])
    return y+onepole(rng.standard_normal(len(T)),0.6)*np.exp(-T*300)*0.8
g=np.zeros(int(SR*0.7)); k1=knock(); k2=knock(); g[:len(k1)]+=k1; o=int(SR*0.3); g[o:o+len(k2)]+=k2*0.85
save("gavel",fade(g,0.0005,0.02))
# notification: two clean sine tones
def tone(f,d=0.16): T=t(d); return (np.sin(2*np.pi*f*T)+0.25*np.sin(4*np.pi*f*T))*np.exp(-T*14)
nt=np.zeros(int(SR*0.5)); a=tone(988); b=tone(1319,0.3); nt[:len(a)]+=a; o=int(SR*0.13); nt[o:o+len(b)]+=b
save("notification",fade(nt,0.002,0.03))
print("ok")
