"""9:16 teaser: selected parts of the same voice over + end card -> reel.html, output/reel_voice.wav"""
import json,re,subprocess,numpy as np
SEG=[(0,7.90),(21.42,31.30),(32.97,44.08),(55.00,68.50),(156.36,174.28)]; CARD=5.6   # parts of voice.wav, then the end card
OFF=[];p=0
for a,b in SEG: OFF.append(p); p+=b-a
VO=p; DUR=round(VO+CARD,2)
def m(t,end=False):
    for (a,b),o in zip(SEG,OFF):
        if (a<t<=b+.01) if end else (a-.01<=t<b): return o+t-a
    raise SystemExit(f'time {t} not in reel')
SR=48000; r=subprocess.run(['ffmpeg','-v','error','-i','output/voice.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
x=np.frombuffer(r,np.float32); F=int(.012*SR); out=[]
for a,b in SEG:
    y=x[int(a*SR):int(b*SR)].copy(); y[:F]*=np.linspace(0,1,F); y[-F:]*=np.linspace(1,0,F); out.append(y)
q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','pcm_s24le','output/reel_cut.wav'],stdin=subprocess.PIPE); q.communicate(np.concatenate(out).tobytes())
subprocess.run(['python3','src/voice_only.py','output/reel_cut.wav','output/reel_voice.wav',str(DUR)],check=True)
# (source time, kind, file, options)
Q=[(0,'v','tv-retro'),(1.7,'v','bulbs-on'),(3.04,'v','tv-static'),(5.26,'i','empty-room'),
(21.42,'v','phone-touch',dict(label='دجنبر 2019')),(24.39,'c','bill-2012'),(26.65,'c','bill-name',dict(hl=1)),(29.47,'v','calc-desk',dict(num=('55,50','درهم'))),
(32.97,'v','phone-yellow'),(35.39,'l','logo-2m'),(37.55,'i','folder-calc'),(40.5,'i','archive-aisle'),(42.06,'v','clock',dict(num=('30','عام'))),
(55.0,'i','tv-room'),(58.53,'i','remote'),(59.86,'i','rabat'),(62.4,'v','tv-man-night'),(64.14,'i','meters-wall'),(66.52,'i','breaker'),
(156.36,'c','plf'),(159.61,'c','snrt-building',dict(label='الإذاعة والتلفزة SNRT')),(161.79,'l','logo-snrt'),(165.81,'v','coins',dict(num=('212','مليون درهم'))),(167.88,'v','jemaa'),(169.2,'c','bill-2012'),(170.6,'v','chefchaouen'),(172.5,'i','meter-dark',dict(ask=1))]
S=[dict(t=m(z[0]),k=z[1],src=z[2],**(z[3] if len(z)>3 else {})) for z in Q]
for a,b in zip(S,S[1:]+[dict(t=VO)]): a['end']=b['t']
H=[];J=[];HIDE=[(0,3.04)]; f=lambda v:f'{v:.3f}'
def clip(id,cls,t,d,tr,inner,style=''): H.append(f'<div id="{id}" class="clip {cls}" data-start="{f(t)}" data-duration="{f(d)}" data-track-index="{tr}" style="{style}">{inner}</div>')
def tw(sel,a,b,d,t,e='power3.out'): J.append(f'tl.fromTo("{sel}",{json.dumps(a)},{{...{json.dumps(b)},duration:{f(d)},ease:"{e}"}},{f(t)});')
from PIL import Image
FOC={'bill-2012':(.45,.44,1.5),'plf':(.55,.55,1.0),'snrt-building':(.6,.5,1.0),'bill-name':(.5,.5,1.0)}
for i,s in enumerate(S):
    t=s['t']; d=s['end']-t; id=f's{i:02d}'; tr=1+i%2; z=f'z-index:{i+1}'; src=s['src'];
    if s['k']=='v':
        H.append(f'<video id="{id}" class="clip media" src="assets/reel/{src}.mp4" data-start="{f(t)}" data-duration="{f(d)}" data-media-start="0" data-track-index="{tr}" style="{z}" muted playsinline></video>'); tw('#'+id,{'scale':1.0},{'scale':1.06},d,t,'none')
    elif s['k']=='i':
        clip(id,'shot',t,d,tr,f'<img id="{id}i" class="media" src="assets/reel/{src}.jpg" alt="">',z); a,b=((1.0,1.09),(1.1,1.0))[i%2]; tw(f'#{id}i',{'scale':a},{'scale':b},d,t,'none')
    elif s['k']=='c':
        p='assets/reel/bill-name.jpg' if src=='bill-name' else f'assets/prep/{src}.jpg'; bg='bill-line' if src=='bill-name' else src
        w,h=Image.open(p).size; cw=984; ch=min(900,max(620,int(cw*h/w))); fx,fy,fz=FOC[src]; z0=max(ch/(cw*h/w),fz); iw=cw*z0; ih=iw*h/w
        X=min(0,max(cw-iw,cw/2-fx*iw)); Y=min(0,max(ch-ih,ch/2-fy*ih)); top=780-ch//2
        hl='<div id="%sh" class="hl"></div>'%id if s.get('hl') else ''
        clip(id,'shot',t,d,tr,f'<img id="{id}b" class="media" src="assets/prep/{bg}-bg.jpg" alt=""><div class="dark"></div><div id="{id}c" class="card" style="left:48px;top:{top}px;width:{cw}px;height:{ch}px"><div id="{id}i" style="position:absolute;left:{X:.0f}px;top:{Y:.0f}px;width:{iw:.0f}px;height:{ih:.0f}px"><img src="{p}" alt="" style="width:100%;height:100%;display:block">{hl}</div></div>',z)
        tw(f'#{id}c',{'y':50,'scale':.94},{'y':0,'scale':1},.4,t); tw(f'#{id}i',{'scale':1},{'scale':1.05},d,t,'none')
        if hl: tw(f'#{id}h',{'scaleX':0},{'scaleX':1},.6,t+.7,'power2.out')
    else:
        w,h=Image.open(f'assets/prep/{src}.png').size; r=min(760/w,430/h)
        clip(id,'shot brand',t,d,tr,f'<div id="{id}c" class="tile"><img src="assets/prep/{src}.png" alt="" style="width:{w*r:.0f}px;height:{h*r:.0f}px"></div>',z); tw(f'#{id}c',{'scale':.88},{'scale':1},.4,t,'back.out(1.5)'); J.append(f'tl.to("#{id}c",{{scale:1.05,duration:{f(d-.4)},ease:"none"}},{f(t+.4)});')
    if s.get('num'):
        n,u=s['num']; clip(f'n{i}','ovl',t,d,5,f'<div class="dim"></div><div class="nbox" id="n{i}b"><div class="num" id="n{i}n">{n}</div><div class="unit">{u}</div></div>'); tw(f'#n{i}b',{'scale':.7},{'scale':1},.4,t,'back.out(1.6)')
        J.append(f'cnt("#n{i}n",{n.replace(",",".")},{min(.9,d*.5):.2f},{f(t)},{2 if "," in n else 0});'); HIDE.append((t,s['end']))
    if s.get('ask'):
        clip('ask','ovl',t,d,5,'<div class="dim"></div><div class="ask"><span id="k1">واش نتا</span><span id="k2">كتخلصها</span><span id="k3"><b>ولا لا؟</b></span></div>'); HIDE.append((t,VO))
        for j,o in enumerate((0,.35,.85)): tw(f'#k{j+1}',{'scale':.7,'opacity':0},{'scale':1,'opacity':1},.3,t+.06+o,'back.out(1.6)')
    if s.get('label'): clip(f'l{i}','ovl',t+.1,d-.1,6,f'<div class="lab" id="l{i}b"><i></i>{s["label"]}</div>'); tw(f'#l{i}b',{'x':90,'opacity':0},{'x':0,'opacity':1},.35,t+.1)
clip('grade','ovl grade',0,VO,3,'')
clip('title','ovl',0,3.04,4,'<div class="dim"></div><div class="hook"><span id="t1">كتخلص</span><span id="t2">واخا ما عندكش</span><span id="t3"><b>تلفازة</b></span></div>')
J.append('tl.fromTo("#t1,#t2,#t3",{scale:.92},{scale:1,duration:.35,stagger:.08,ease:"back.out(1.6)"},0);')
# end card: fully on screen for 5 s
e=VO; svg=re.sub(r'font-family="[^"]*"','font-family="Changa"',open('dr3lach-watermark.svg').read()); svg=svg[svg.index('<svg'):]
svg2=re.sub(r'id="([^"]+)"',r'id="end-\1"',svg); svg2=re.sub(r'url\(#',r'url(#end-',svg2); svg2=svg2.replace('href="#','href="#end-')   # unique ids: a hidden copy must not own the visible logo's clip paths
clip('end','shot endc',e,DUR-e,1,f'<div class="elogo" id="e0">{svg2}</div><div class="e1" id="e1">تكملة الفيديو</div><div class="e2" id="e2">على قناتي في اليوتيوب</div><div class="e3" id="e3"><svg viewBox="0 0 100 100"><path d="M22 12L88 50L22 88Z" fill="#fff" stroke="#fff" stroke-width="10" stroke-linejoin="round"/></svg>الدكتور علاش</div>','z-index:250')
for j in range(4): tw(f'#e{j}',{'y':70,'opacity':0},{'y':0,'opacity':1},.34,e+.05*j,'back.out(1.4)')
J.append(f'tl.fromTo("#e3",{{scale:1}},{{scale:1.05,duration:.55,ease:"sine.inOut",yoyo:true,repeat:7}},{f(e+.6)});')
norm=lambda s:re.sub(r'[^\w\s]','',re.sub(r'[\u064b-\u0652]','',s))
KEY='التلفازة تلفازة الفلوس الفيسبوك الفواتير السمعي ضريبة الإفلاس الحقيقة جديدة كونتور بالكيلوواط الدولة 2026 2024 الشركة جيوب فاتورة السؤال الجواب 2019 212 الضو علاش الوطنية قانون'.split(); n=0
for y in json.load(open('output/timeline.json')):
    try: a,b=m(y['start']),m(min(y['end'],[q for q in SEG if q[0]<=y['start']<q[1]][0][1]),True)
    except (SystemExit,IndexError): continue
    if sum(max(0,min(b,q)-max(a,p)) for p,q in HIDE)>.3*(b-a): continue
    for p,q in HIDE:
        if a<q<b: a=q
        if a<p<b: b=p
    ws=y['text'].split(); ks=[(KEY.index(norm(w)),j) for j,w in enumerate(ws) if norm(w) in KEY]; kj=min(ks)[1] if ks else -1
    clip(f'u{n}','ovl',a,b-a,7,f'<div class="st" id="u{n}t">'+' '.join(f'<em>{w}</em>' if j==kj else w for j,w in enumerate(ws))+'</div>'); tw(f'#u{n}t',{'y':14,'scale':.96},{'y':0,'scale':1},.14,a); n+=1
clip('logo','ovl',0,VO,8,f'<div class="wm">{svg}</div>','z-index:240')
H.append(f'<audio id="vo" src="output/reel_voice.wav" data-start="0" data-duration="{DUR}" data-track-index="9" data-volume="1"></audio>')
FF=''.join(f'@font-face{{font-family:"Changa";font-weight:{w};src:url(assets/fonts/Changa_{n_}.ttf)}}' for w,n_ in((700,'Bold'),(800,'ExtraBold'),(900,'Black')))
CSS=FF+'''*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:#0a0a0a}body{font-family:"Changa";font-weight:800}em{font-style:normal;color:#FFE100}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#0a0a0a}.clip{position:absolute;left:0;top:0;width:1080px;height:1920px}.shot{overflow:hidden;background:#0a0a0a}
.media{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover;display:block;filter:contrast(1.06) saturate(.95) brightness(.92)}
.ovl{z-index:200;pointer-events:none}.grade{z-index:150;background:linear-gradient(rgba(8,8,12,.45) 0,rgba(8,8,12,0) 20%,rgba(8,8,12,0) 52%,rgba(8,8,12,.72) 78%,rgba(8,8,12,.6) 100%)}
.dark{position:absolute;inset:0;background:rgba(8,8,12,.55)}.dim{position:absolute;inset:0;background:rgba(8,8,12,.66)}
.card{position:absolute;overflow:hidden;border-radius:28px;box-shadow:0 30px 80px rgba(0,0,0,.6);background:#fbfaf6}.hl{position:absolute;left:0;top:46.5%;width:100%;height:17%;background:rgba(255,225,0,.6);mix-blend-mode:multiply;transform-origin:100% 50%}
.brand{background:radial-gradient(circle at 50% 40%,#2a2a30 0,#0a0a0a 75%)}.tile{position:absolute;left:90px;top:500px;width:900px;height:560px;background:#fff;border-radius:34px;display:flex;align-items:center;justify-content:center}
.nbox{position:absolute;left:0;top:560px;width:1080px;text-align:center;direction:rtl}.num{font-weight:900;font-size:360px;line-height:1.12;color:#FFE100;direction:ltr}.unit{font-weight:900;font-size:132px;line-height:1.3;color:#fff}
.lab{position:absolute;right:56px;top:236px;direction:rtl;display:flex;align-items:center;gap:18px;background:rgba(10,10,10,.9);color:#fff;font-weight:700;font-size:50px;line-height:1.4;padding:12px 32px;border-radius:16px;white-space:nowrap}.lab i{width:10px;height:52px;border-radius:5px;background:#e3000f}
.hook,.ask{position:absolute;left:0;top:470px;width:1080px;direction:rtl;text-align:center;font-weight:900;color:#fff;white-space:nowrap}.hook span,.ask span{display:block}
.hook b,.ask b,.e3{display:inline-block;background:#e3000f;border-radius:20px;transform:rotate(-3deg)}
#t1{font-size:264px;line-height:320px}#t2{font-size:134px;line-height:210px}.hook b{font-size:230px;line-height:290px;padding:0 90px 30px}
.ask{top:440px}#k1{font-size:190px;line-height:250px}#k2{font-size:240px;line-height:300px;color:#FFE100}.ask b{font-size:200px;line-height:260px;padding:0 70px 24px;margin-top:24px}
.st{position:absolute;left:70px;top:1270px;width:940px;height:230px;display:block;text-align:center;direction:rtl;font-size:84px;line-height:1.32;color:#fff;-webkit-text-stroke:14px rgba(8,8,12,.95);paint-order:stroke fill;text-wrap:balance}
.wm{position:absolute;left:48px;top:200px;width:140px;height:140px}.wm>svg,.elogo>svg{width:100%;height:100%;display:block}
.endc{background:radial-gradient(circle at 50% 36%,#2a2a30 0,#0a0a0a 70%);direction:rtl;text-align:center;color:#fff;font-weight:900;white-space:nowrap}.elogo{position:absolute;left:360px;top:300px;width:360px;height:360px}
.e1{position:absolute;left:0;width:100%;top:690px;font-size:150px;line-height:230px}.e2{position:absolute;left:0;width:100%;top:915px;font-size:88px;line-height:150px;color:#FFE100}
.e3{position:absolute;left:90px;width:900px;top:1120px;height:240px;font-size:118px;line-height:215px;display:flex;align-items:center;justify-content:center;gap:34px}.e3 svg{width:88px;height:88px}'''
open('reel.html','w').write(f'''<!doctype html>
<html lang="ar" data-resolution="portrait"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>كتخلص واخا ما عندكش تلفازة</title>
<script src="assets/gsap.min.js"></script><style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
{chr(10).join(H)}
</div><script>
window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}});
function cnt(s,v,d,t,dec){{const e=document.querySelector(s),o={{v:0}};tl.fromTo(o,{{v:0}},{{v:v,duration:d,ease:"power2.out",onUpdate:()=>{{e.textContent=dec?o.v.toFixed(dec).replace(".",","):Math.round(o.v)}}}},t)}}
{chr(10).join(J)}
window.__timelines["main"]=tl;</script></body></html>''')
json.dump([dict(t=s['t'],end=s['end'],src=s['src']) for s in S],open('output/reel_shots.json','w'))
print('voice',round(VO,2),'total',DUR,'shots',len(S),'subs',n)
