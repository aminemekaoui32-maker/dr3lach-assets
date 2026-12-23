import json,re,html
W=json.load(open('output/words.json')); TL=json.load(open('output/timeline.json')); VO=241.5; DUR=242.5
norm=lambda s:re.sub(r'[^\w\s]','',re.sub(r'[\u064b-\u0652]','',s))
toks=[norm(w['w']) for w in W]; cur=0
def at(t):
    global cur
    q=norm(t).split()
    for i in range(cur,len(toks)-len(q)+1):
        if toks[i:i+len(q)]==q: cur=i; return W[i]['s']
    raise SystemExit('anchor not found: '+t)
S=[]   # shots
def shot(a,kind,src=None,tr='cut',**k): S.append(dict(t=at(a) if isinstance(a,str) else a,kind=kind,src=src,tr=tr,**k))
V=lambda a,s,tr='cut',**k:shot(a,'vid',s,tr,**k)
I=lambda a,s,tr='cut',**k:shot(a,'img',s,tr,**k)
C=lambda a,s,tr='cut',**k:shot(a,'card',s,tr,**k)
L=lambda a,s,tr='cut',**k:shot(a,'logo',s,tr,**k)
B=lambda a,n,tr='cut',**k:shot(a,'scene',n,tr,**k)
V(0,'tv-retro'); V('فاش كتخلص الضو','bulbs-on','fade'); V('كتخلص معاه','tv-static'); I('واخا ما تكونش','empty-room','fade')
C('وبقا معايا','bill-2012','fade',focus=(.45,.44,1.25)); V('وفين كيمشيو','coins','fade')
B('أنا الدكتور علاش','intro','whip'); I('جميع الأخبار','studio-cam','fade')
V('ف دجنبر 2019','phone-touch','whip',label='دجنبر 2019'); C('كينشرو الفواتير','bill-2012','fade',focus=(.5,.5,1.12)); C('سطر صغير','bill-line','fade',focus=(.66,.535,1.42),hl=True,sfx='line'); V('بخمسة وخمسين','calc-desk',num=('55,50','درهم'))
V('وتقلبات الدنيا','phone-yellow'); L('باش يعتقو','logo-2m')
I('ولكن الحقيقة','folder-calc','fade'); I('هاد الضريبة ماشي','archive-aisle'); V('عمرها اليوم','clock',num=('30','عام'),sfx='boom')
C('بدات ف فاتح','jarida','fade',focus=(.8,.03,1.5),label='فاتح يوليوز 1996'); I('بالمادة 16','archive-paper'); V('سميتها الرسمية','archive-shelf','fade')
I('والسؤال اللي كيطرح','tv-room','whip'); I('ومانخلصوهاش','remote')
I('الجواب بسيط','rabat','fade'); V('شكون عندو تلفازة','tv-man-night'); I('ولكن الضو','meters-wall','fade'); I('داكشي علاش','breaker')
V('وها كيفاش كتحسب','calculator','fade'); B('الميات كيلوواط','table','fade')
V('يعني كل ما زدتي','pylon-red','fade'); I('واخا ما تفرجتي','tv-legs')
V('هاد الفلوس كاملين','calc-desk','whip'); B('المكتب الوطني','logos','fade')
C('والمجلس الأعلى للحسابات','majlis','fade',focus=(.5,.5,1.1),label='المجلس الأعلى للحسابات'); V('لقى بلي هاد الفلوس','files-fingers','fade')
L('حتى المكتب الوطني','logo-onee','fade'); V('حوالي 197','coins',num=('197','مليون درهم'),sfx='boom'); V('ديال المتأخرات','archive-shelf','fade')
V('وزيد على هادشي','typing'); V('وكانت غادي','pylon-low','fade'); I('بحوالي عشرين','meters-white',num=('+20%','')); C('والمجلس لقى','majlis','fade',focus=(.78,.55,1.25))
V('دابا، فين كيمشيو','coins','whip'); L('واش لدوزيم','logo-2m'); C('القانون ديال 1996','jarida','fade',focus=(.5,.05,1.4)); B('ستين ف المية','split','fade')
C('ورئيس الحكومة السابق','othmani','fade',focus=(.5,.3,1.12),label='سعد الدين العثماني - رئيس الحكومة السابق',ld=4.2); L('دوزيم ما كتستافدش','logo-2m','fade')
C('وحسب التقرير','plf','fade',focus=(.55,.55,1.12)); C('الشركة الوطنية دخلات','snrt-building','fade',focus=(.6,.5,1.12)); L('حوالي 212','logo-snrt'); at('غير ف 2024')
V('212 مليون درهم','coins',num=('212','مليون درهم'),sfx='boom'); V('من جيوب المغاربة','jemaa','fade'); C('عبر فاتورة','bill-line',focus=(.55,.5,1.2))
V('ودابا، السؤال','chefchaouen','whip'); C('واش نتا كتخلصها','bill-2012','fade',focus=(.45,.44,1.25))
C('ف 2012، الحكومة','benkirane','fade',focus=(.45,.3,1.1),label='عبد الإله بنكيران - 2012'); C('على لسان','khalfi','fade',focus=(.5,.3,1.1),label='مصطفى الخلفي - وزير الاتصال 2012'); V('علنات بلي','medina','fade')
C('وف 2019','othmani','fade',focus=(.5,.3,1.12),label='سعد الدين العثماني - 2019'); V('ثمانين ف المية','casa-skyline',num=('80%','من الأسر معفيين')); V('وبلي اللي كيخلص','pylon-inside','fade')
V('يعني إلا كانت','bulbs','fade'); C('وإلا كانت كبيرة','bill-2012','fade',focus=(.52,.45,1.7)); C('وقلب على السطر','bill-line','fade',focus=(.66,.535,1.42),hl=True)
V('ودابا وصلنا','pylons-sunset','whip'); V('واش تقدر تمشي','engineers','fade'); I('أنا ما عنديش','empty-room'); V('ومبغيتش نخلص','bills-stress')
I('القانون ما كيسولكش','binders','fade'); I('كيسولك شحال','meter-dark','fade')
I('النص الأصلي','archive-paper','fade'); I('خمسين كيلوواط','meters-wall'); V('والناس اللي دخل','village-ma','fade'); I('برنامج الكهربة','kasbah-night','fade'); V('ومن بعد جات','files-fingers'); I('للأسر اللي','moroccan-salon','fade')
I('أما اللي ما عندوش','salon-dark'); I('ما لقيت حتى','folders-red','fade')
V('يعني نتا كتخلص','control-room','fade'); I('ماشي على الجهاز','tv-red')
V('وانت، واش','phone-hand','fade'); V('وواش متافق','tv-static'); B('كتب لينا','outro','whip')
for a,b in zip(S,S[1:]): a['end']=b['t']
S[-1]['end']=DUR; S[0]['t']=0
HIDE=[(0,3.0)]; H=[];J=[];SFX=[(0.0,'hook')]
f=lambda x:f'{x:.3f}'
def clip(id,cls,t,d,tr,inner,style=''): H.append(f'<div id="{id}" class="clip {cls}" data-start="{f(t)}" data-duration="{f(d)}" data-track-index="{tr}" style="{style}">{inner}</div>')
def tw(sel,a,b,d,t,e='power3.out'): J.append(f'tl.fromTo("{sel}",{json.dumps(a)},{{...{json.dumps(b)},duration:{f(d)},ease:"{e}"}},{f(t)});')
def ftime(t,after,upto=1e9):
    q=norm(t).split()
    for i in range(len(toks)-len(q)+1):
        if W[i]['s']>=after-.05 and toks[i:i+len(q)]==q: return W[i]['s']
    raise SystemExit('sub-anchor '+t)
used=set()
from PIL import Image
for i,s in enumerate(S):
    t=s['t']; nxt=S[i+1] if i+1<len(S) else None; tail=.4 if nxt and nxt['tr']!='cut' else 0
    d=s['end']-t+tail; id=f's{i:02d}'; tr=1+i%2; z=f'z-index:{i+1}'
    k=s['kind']; src=s['src']; zoom=(1.0,1.07) if i%2 else (1.08,1.0); used.add(src)
    if k=='vid':
        import subprocess
        L_=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'assets/footage/{src}.mp4'],capture_output=True,text=True).stdout or 0)
        if L_<d: print('SHORT CLIP',src,L_,d)
        H.append(f'<video id="{id}" class="clip media" src="assets/footage/{src}.mp4" data-start="{f(t)}" data-duration="{f(d)}" data-media-start="0" data-track-index="{tr}" style="{z}" muted playsinline></video>')
        if s['tr']!='whip': tw('#'+id,{'scale':1.0},{'scale':1.045},d,t,'none')
    elif k=='img':
        p=s.get('abs') or f'assets/footage/{src}.jpg'
        clip(id,'shot',t,d,tr,f'<img id="{id}i" class="media" src="{p}" alt="">',z); x=(-14,14) if i%4<2 else (14,-14)
        tw(f'#{id}i',{'scale':zoom[0]+.03,'x':x[0]},{'scale':zoom[1]+.03,'x':x[1]},d,t,'none')
    elif k=='card':
        w,h=Image.open(f'assets/prep/{src}.jpg').size; doc=src in('bill-line','bill-2012','jarida'); cw,ch=(1240,830) if doc else (1290,726 if h/w>.55 else 640)
        top=(1080-ch)//2-(50 if ch<800 else 65)
        if s.get('label'): ch=700; top=158
        fx,fy,fz=s['focus']; r=cw/w; ih=h*r        # image fills card width; pan/zoom to focus point
        def pos(zm,ux,uy):
            X=min(0,max(cw-cw*zm,cw/2-ux*cw*zm)); Y=min(0,max(ch-ih*zm,ch/2-uy*ih*zm)); return {'x':round(X,1),'y':round(Y,1),'scale':zm}
        z0=max(1.0,ch/ih); a=pos(z0,.5,fy if not doc else max(.0,fy*.8)); b=pos(max(z0*1.04,fz),fx,fy)
        hl=f'<div id="{id}h" class="hl" style="left:{.312*cw:.0f}px;top:{.503*ih:.0f}px;width:{.688*cw:.0f}px;height:{.068*ih:.0f}px"></div>' if s.get('hl') else ''
        clip(id,'shot',t,d,tr,f'<img id="{id}b" class="media" src="assets/prep/{src}-bg.jpg" alt=""><div id="{id}c" class="card" style="width:{cw}px;height:{ch}px;left:{(1920-cw)//2}px;top:{top}px"><div id="{id}i" class="pan" style="width:{cw}px;height:{ih:.0f}px"><img src="assets/prep/{src}.jpg" alt="" style="width:100%;height:100%;display:block">{hl}</div></div>',z)
        tw(f'#{id}b',{'scale':1.05},{'scale':1.12},d,t,'none'); tw(f'#{id}c',{'y':26,'scale':.97},{'y':0,'scale':1},.55,t)
        if doc and fz>1.3: tw(f'#{id}i',a,b,1.3,t+.25,'power2.inOut')
        else: tw(f'#{id}i',a,b,d,t,'none')
        if hl: tw(f'#{id}h',{'scaleX':0,'opacity':1},{'scaleX':1,'opacity':1},.6,t+1.2,'power2.out')
    elif k=='logo':
        w,h=Image.open(f'assets/prep/{src}.png').size; r=min(760/w,430/h); 
        clip(id,'shot brand',t,d,tr,f'<div class="grid"></div><div id="{id}c" class="tile" style="left:480px;top:210px;width:960px;height:560px"><img src="assets/prep/{src}.png" alt="" style="width:{w*r:.0f}px;height:{h*r:.0f}px"></div>',z)
        tw(f'#{id}c',{'scale':.9,'opacity':0},{'scale':1,'opacity':1},.4,t,'back.out(1.5)'); J.append(f'tl.to("#{id}c",{{scale:1.035,duration:{f(max(.1,d-.4))},ease:"none"}},{f(t+.4)});')
    else:
        e=s['end']
        if src=='intro':
            clip(id,'shot brandy',t,d,tr,f'<div class="rays" id="{id}r"></div><img id="{id}p" src="dr3lach-character.png" alt="" class="char"><div id="{id}n" class="iname">الدكتور علاش</div><div id="{id}u" class="ibar"></div><div id="{id}q" class="itag">طبيب الفضول بالدارجة</div>',z)
            tw(f'#{id}r',{'rotation':0},{'rotation':14},d,t,'none'); tw(f'#{id}p',{'y':420,'rotation':-4},{'y':0,'rotation':0},.6,t+.1,'back.out(1.4)'); tw(f'#{id}n',{'x':160,'opacity':0},{'x':0,'opacity':1},.5,t+.25); tw(f'#{id}u',{'scaleX':0},{'scaleX':1},.45,t+.5); tw(f'#{id}q',{'y':40,'opacity':0},{'y':0,'opacity':1},.45,t+.65); HIDE.append((t,e))
        if src=='table':
            rows=[('الميات','0 - 100','10','جوج ريال'),('من مية وحدة','101 - 200','15','ثلاثة ريال'),('وفوق ميتين','فوق 200','20','ربعة ريال')]
            R=''.join(f'<div id="{id}r{j}" class="row"><div class="rk"><b>{a}</b> كيلوواط</div><svg class="arr" viewBox="0 0 60 30"><path d="M56 15H8M20 4L6 15l14 11" fill="none" stroke="#F5B700" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg><div class="rv"><b>{c}</b> سنتيم</div><div class="rr">{rr}</div></div>' for j,(_,a,c,rr) in enumerate(rows))
            clip(id,'shot brand',t,d,tr,f'<img id="{id}i" class="media dimmed" src="assets/footage/meters-white.jpg" alt=""><div class="shade"></div><div id="{id}h" class="tt">شحال على كل كيلوواط؟</div><div class="rows">{R}<div id="{id}c" class="cap">السقف: <b>100 درهم</b> ف الشهر</div></div>',z)
            tw(f'#{id}i',{'scale':1.04,'x':-20},{'scale':1.16,'x':20},d,t,'none'); tw(f'#{id}h',{'y':-30,'opacity':0},{'y':0,'opacity':1},.45,t+.05)
            for j,(a,*_) in enumerate(rows): tw(f'#{id}r{j}',{'x':120,'opacity':0},{'x':0,'opacity':1},.5,max(t+.15,ftime(a,t)))
            tw(f'#{id}c',{'scale':.85,'opacity':0},{'scale':1,'opacity':1},.5,ftime('والقانون دار',t),'back.out(1.6)'); HIDE.append((t,e))
        if src=='logos':
            it=[('onee','المكتب الوطني'),('lydec','ليديك'),('redal','ريضال'),('amendis','وأمانديس')]; g=''
            for j,(n,a) in enumerate(it):
                w,h=Image.open(f'assets/prep/logo-{n}.png').size; r=min(430/w,190/h); g+=f'<div id="{id}l{j}" class="tile lt" style="left:{[960,460,960,460][j]}px;top:{[235,235,525,525][j]}px"><img src="assets/prep/logo-{n}.png" alt="" style="width:{w*r:.0f}px;height:{h*r:.0f}px"></div>'
            clip(id,'shot brand',t,d,tr,f'<div class="grid"></div><div id="{id}g" class="lgroup">{g}</div><div id="{id}p" class="pct"><div class="pn" id="{id}n">5%</div><div class="pl">مقابل الخدمة</div></div>',z)
            for j,(n,a) in enumerate(it):
                if j: tw(f'#{id}l{j}',{'scale':.8,'opacity':0},{'scale':1,'opacity':1},.4,ftime(a,t),'back.out(1.6)')
            m=ftime('ليديك',t)-.55   # ONEE opens large and centred, then settles into the grid
            tw(f'#{id}l0',{'x':-235,'y':85,'scale':1.45,'opacity':0},{'x':-235,'y':85,'scale':1.55,'opacity':1},.45,t,'power2.out'); J.append(f'tl.to("#{id}l0",{{scale:1.66,duration:{f(m-t-.45)},ease:"none"}},{f(t+.45)});tl.to("#{id}l0",{{x:0,y:0,scale:1,duration:.5,ease:"power3.inOut"}},{f(m)});')
            J.append(f'tl.fromTo("#{id} .grid",{{x:0}},{{x:-46,duration:{f(d)},ease:"none"}},{f(t)});')
            q=ftime('خمسة ف المية',t); tw(f'#{id}g',{'x':0},{'x':250},.55,q-.45,'power3.inOut'); tw(f'#{id}p',{'scale':.7,'opacity':0},{'scale':1,'opacity':1},.45,q-.05,'back.out(1.7)')
            J.append(f'cnt("#{id}n",5,"","%",0.6,{f(q)});'); HIDE.append((q-.7,e))
        if src=='split':
            c=2*3.14159265*200; q=ftime('وأربعين',t)
            J.append(f'tl.fromTo("#{id} .grid",{{x:0}},{{x:-46,duration:{f(d)},ease:"none"}},{f(t)});tl.fromTo("#{id} .donut",{{scale:.97}},{{scale:1.04,duration:{f(d)},ease:"none"}},{f(t)});')
            clip(id,'shot brand',t,d,tr,f'<div class="grid"></div><svg class="donut" viewBox="0 0 520 520"><circle cx="260" cy="260" r="200" fill="none" stroke="rgba(255,255,255,.09)" stroke-width="84"/><circle id="{id}a" cx="260" cy="260" r="200" fill="none" stroke="#F5B700" stroke-width="84" stroke-dasharray="{.6*c-5:.1f} {c:.1f}" stroke-dashoffset="{.6*c-5:.1f}" transform="rotate(-90 260 260)"/><circle id="{id}b" cx="260" cy="260" r="200" fill="none" stroke="#D8343B" stroke-width="84" stroke-dasharray="{.4*c-5:.1f} {c:.1f}" stroke-dashoffset="{.4*c-5:.1f}" transform="rotate(126 260 260)"/></svg><div id="{id}y" class="dl" style="top:200px"><span class="dn y" id="{id}n1">60%</span><span class="dt">الإذاعة والتلفزة<br>SNRT</span></div><div id="{id}z" class="dl" style="top:520px"><span class="dn r" id="{id}n2">40%</span><span class="dt">صندوق النهوض بالمشهد<br>السمعي البصري</span></div>',z)
            tw(f'#{id}a',{'strokeDashoffset':.6*c-5},{'strokeDashoffset':0},1.1,t+.15,'power2.inOut'); tw(f'#{id}b',{'strokeDashoffset':.4*c-5},{'strokeDashoffset':0},1.0,q,'power2.inOut')
            tw(f'#{id}y',{'x':80,'opacity':0},{'x':0,'opacity':1},.5,t+.2); tw(f'#{id}z',{'x':80,'opacity':0},{'x':0,'opacity':1},.5,q); J.append(f'cnt("#{id}n1",60,"","%",1,{f(t+.2)});cnt("#{id}n2",40,"","%",.9,{f(q)});'); HIDE.append((t,e))
        if src=='outro':
            msg='أنا كنخلصها كل شهر!'; clip(id,'shot brandy',t,d,tr,f'<div class="rays" id="{id}r"></div><img id="{id}p" src="dr3lach-character-talking.png" alt="" class="char"><div id="{id}n" class="oname">كتب لينا ف الكومنتير</div><div id="{id}k" class="cbox"><span class="av"></span><span class="ct" id="{id}t">{msg}</span><span class="cur" id="{id}x"></span></div><div id="{id}s" class="subb"><svg viewBox="0 0 24 24" width="62" height="62"><path fill="#fff" d="M12 22a2.5 2.5 0 0 0 2.4-2H9.6A2.5 2.5 0 0 0 12 22zm7-6V11a7 7 0 0 0-5.5-6.8V3.5a1.5 1.5 0 0 0-3 0v.7A7 7 0 0 0 5 11v5l-2 2v1h18v-1z"/></svg>أبوني</div>',z)
            tw(f'#{id}r',{'rotation':0},{'rotation':16},d,t,'none'); tw(f'#{id}p',{'y':420},{'y':0},.6,t+.05,'back.out(1.4)'); tw(f'#{id}n',{'y':-50,'opacity':0},{'y':0,'opacity':1},.45,t+.1); tw(f'#{id}k',{'scale':.85,'opacity':0},{'scale':1,'opacity':1},.45,t+.35,'back.out(1.5)')
            J.append(f'typ("#{id}t",{json.dumps(msg,ensure_ascii=False)},1.3,{f(t+.75)});'); tw(f'#{id}s',{'scale':.6,'opacity':0},{'scale':1,'opacity':1},.5,t+1.7,'back.out(2)'); J.append(f'tl.to("#{id}s",{{scale:1.07,duration:.35,ease:"sine.inOut",yoyo:true,repeat:5}},{f(t+2.4)});')
            HIDE.append((t,DUR)); SFX.append((t+.3,'notif'))
    if s['tr']=='fade' and i: tw('#'+id,{'opacity':0},{'opacity':1},.32,t,'sine.inOut')
    if s['tr']=='whip':
        J.append(f'tl.fromTo("#{id}",{{xPercent:-100}},{{xPercent:0,duration:.34,ease:"power3.out"}},{f(t)});tl.to("#s{i-1:02d}",{{xPercent:30,duration:.34,ease:"power3.out"}},{f(t)});'); SFX.append((t-.12,'whoosh'))
    if s.get('num'):
        n,u=s['num']; m=re.match(r'(\+?)([\d,]+)(%?)$',n); D=d-tail
        clip(f'n{i:02d}','ovl numw',t,D,5,f'<div class="shade2"></div><div id="n{i:02d}b" class="nbox"><div class="num" id="n{i:02d}n">{n}</div>'+(f'<div class="unit">{u}</div>' if u else '')+'</div>')
        tw(f'#n{i:02d}b',{'scale':.75,'opacity':0},{'scale':1,'opacity':1},.4,t+.02,'back.out(1.6)'); J.append(f'cnt("#n{i:02d}n",{m[2].replace(",",".")},"{m[1]}","{m[3]}",{min(1.0,D*.55):.2f},{f(t+.02)},{2 if "," in n else 0});'); HIDE.append((t,s['end']))
    if s.get('label'):
        D=min(s.get('ld',2.9),s['end']-t); clip(f'l{i:02d}','ovl',t+.15,D-.15,6,f'<div class="lab" id="l{i:02d}b"><i></i>{s["label"]}</div>')
        tw(f'#l{i:02d}b',{'x':90,'opacity':0},{'x':0,'opacity':1},.4,t+.2); J.append(f'tl.to("#l{i:02d}b",{{opacity:0,duration:.25}},{f(t+D-.27)});')
    if s.get('sfx'): SFX.append((t+(1.2 if s['sfx']=='line' else 0.02),s['sfx']))
runs=[]
for s in S:
    if s['kind'] in('logo','scene'): continue
    if runs and abs(runs[-1][1]-s['t'])<.01: runs[-1][1]=s['end']
    else: runs.append([s['t'],s['end']])
for j,(p,q) in enumerate(runs): clip(f'g{j:02d}','ovl grade',p,q-p,3,'')
clip('title','ovl',0,3.0,4,'<div class="shade3" id="tsh"></div><div class="title" id="ttl"><span id="tt1">علاش كتخلص</span><span id="tt2"><em>التلفازة</em> مع <em>الضو</em>؟</span></div>')
tw('#tt1',{'y':60,'opacity':0},{'y':0,'opacity':1},.4,.05); tw('#tt2',{'y':60,'opacity':0},{'y':0,'opacity':1},.45,.25); J.append('tl.to("#title",{opacity:0,duration:.3},2.7);')
KEY='الضو التلفازة تلفازة تتعفى الفلوس الفيسبوك الفواتير السمعي ضريبة الإفلاس الحقيقة جديدة 1996 الرسم الضريبة كونتور بالكيلوواط الدولة الكهربا للخزينة معطل 2014 دراسة دوزيم صريح العبارة 2026 2024 الشركة جيوب فاتورة نتا بنكيران الخلفي تعفي العثماني معفيين كيستهلك صغيرة كبيرة السطر القانون شحال خمسين القروية 2012 الإعلام الجهاز المتأخرات طبقاتش الوقت الأسر الفاتورة ليديك الجواب 2019 قانون الأشطر النهوض كيجمعهم؟ المستقلة قناتي نص'.split()
nsub=0
for x in TL:
    a,b=x['start'],x['end']; ov=sum(max(0,min(b,q)-max(a,p)) for p,q in HIDE)
    if ov>.3*(b-a): 
        continue
    for p,q in HIDE:
        if a<q<b: a=q
        if a<p<b: b=p
    ws=x['text'].split(); ks=[(KEY.index(norm(w)),j) for j,w in enumerate(ws) if norm(w) in KEY]; kj=min(ks)[1] if ks else -1
    t=' '.join(f'<em>{w}</em>' if j==kj else w for j,w in enumerate(ws)); q=f'u{x["i"]:03d}'
    clip(q,'ovl sub',a,b-a,7,f'<div class="st" id="{q}t">{t}</div>'); tw(f'#{q}t',{'y':12,'opacity':0},{'y':0,'opacity':1},.14,a,'power2.out'); nsub+=1
svg=re.sub(r'font-family="[^"]*"','font-family="Changa"',open('dr3lach-watermark.svg').read()); svg=svg[svg.index('<svg'):]
clip('logo','ovl',0,DUR,8,f'<div class="wm">{svg}</div>','z-index:300')
H.append(f'<audio id="mix" src="output/mix.wav" data-start="0" data-duration="{DUR}" data-track-index="9" data-volume="1"></audio>')
CSS=open('src/style.css').read()
open('index.html','w').write(f'''<!doctype html>
<html lang="ar" data-resolution="landscape"><head><meta charset="UTF-8"><meta name="viewport" content="width=1920, height=1080"><title>علاش كتخلص التلفازة مع الضو؟</title>
<script src="assets/gsap.min.js"></script><style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1920" data-height="1080">
{chr(10).join(H)}
</div><script>
window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}});
function cnt(s,v,p,x,d,t,dec){{const e=document.querySelector(s),o={{v:0}};const r=()=>{{e.textContent=p+(dec?o.v.toFixed(dec).replace(".",","):Math.round(o.v))+x}};tl.fromTo(o,{{v:0}},{{v:v,duration:d,ease:"power2.out",onUpdate:r}},t)}}
function typ(s,m,d,t){{const e=document.querySelector(s),o={{n:0}};tl.fromTo(o,{{n:0}},{{n:m.length,duration:d,ease:"none",onUpdate:()=>{{e.textContent=m.slice(0,Math.round(o.n))}}}},t)}}
{chr(10).join(J)}
window.__timelines["main"]=tl;</script></body></html>''')
json.dump(SFX,open('output/sfx_cues.json','w')); json.dump([dict(i=i,t=s['t'],end=s['end'],kind=s['kind'],src=s['src']) for i,s in enumerate(S)],open('output/shots.json','w'),indent=0)
print(len(S),'shots',nsub,'subs; durations min/max',min(s['end']-s['t'] for s in S),max(s['end']-s['t'] for s in S))
print('short:',[(i,s['src'],round(s['end']-s['t'],2)) for i,s in enumerate(S) if s['end']-s['t']<1.0]); print('long:',[(i,s['src'],round(s['end']-s['t'],2)) for i,s in enumerate(S) if s['end']-s['t']>5.2]); print('sfx',SFX)
