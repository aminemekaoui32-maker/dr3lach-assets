#!/usr/bin/env python3
"""Generates index.html (HyperFrames root composition) for the "hofar" short.
Inputs: output/timeline.json (subtitle chunks), assets/prep/* (9:16 graded shots),
assets/sfx/* (sound effects). No voiceover: ArabyVoice answered 402 (balance)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
TL = json.load(open("output/timeline.json"))
C = TL["chunks"]
TOTAL = TL["duration"]
st = lambda i: C[i]["start"]
en = lambda i: C[i]["end"]

# ---------------- shots: (asset, first chunk index) ----------------
SHOTS = [
    ("v-pothole-a", 0), ("17-hole1", 1), ("v-stade-a", 2), ("v-stade-b", 3),
    ("v-trucks", 4), ("v-stade-c", 6), ("18-hole2", 7), ("16-commune", 8),
    ("01-driver", 9), ("20-wheel", 10), ("07-garage1", 11), ("v-pothole-b", 12),
    ("16-commune", 13), ("10-radar", 14), ("15-peage", 15), ("12-phone", 16),
    ("11-constat", 17), ("09-devis", 19), ("08-garage2", 20), ("05-lawyer", 21),
    ("06-court", 23), ("03-nador", 24), ("17-hole1", 25), ("v-pothole-c", 26),
    ("04-gavel", 27), ("06-court", 29), ("20-wheel", 30), ("px-flat", 31),
    ("02-comments", 32), ("18-hole2", 34),
]
WHIP_AT = {2, 9, 12, 24}          # chunk indices where a whip transition is used
starts = [0.0 if i == 0 else round(st(ci) - 0.04, 3) for i, (_, ci) in enumerate(SHOTS)]
ends = starts[1:] + [TOTAL]

shot_html, js = [], []
for n, ((asset, ci), s, e) in enumerate(zip(SHOTS, starts, ends)):
    d = round(e - s, 3)
    sid = f"shot{n:02d}"
    if asset.startswith("v-"):
        shot_html.append(f'<video id="{sid}" class="clip media vshot" src="assets/prep/{asset}.mp4" data-start="{s}" data-duration="{d}" data-media-start="0" data-track-index="1" muted playsinline></video>')
        js.append(f'tl.fromTo("#{sid}",{{scale:1.0}},{{scale:1.05,duration:{d},ease:"none"}},{s});')
    else:
        shot_html.append(f'<div id="{sid}" class="clip shot" data-start="{s}" data-duration="{d}" data-track-index="1">'
                         f'<img id="{sid}i" class="media" src="assets/prep/{asset}.jpg" alt=""></div>')
        a, b = (1.0, 1.09) if n % 2 == 0 else (1.09, 1.0)
        js.append(f'tl.fromTo("#{sid}i",{{scale:{a}}},{{scale:{b},duration:{d},ease:"none"}},{s});')
    if asset == "02-comments":
        shot_html.append(f'<div id="{sid}dim" class="clip" data-start="{s}" data-duration="{d}" data-track-index="2" style="background:rgba(0,0,0,.55);z-index:5"></div>')
    if ci in WHIP_AT and n > 0:
        js.append(f'tl.fromTo("#{sid}",{{xPercent:100}},{{xPercent:0,duration:0.22,ease:"power3.out"}},{s});')
        js.append(f'tl.to("#shot{n-1:02d}",{{xPercent:-35,duration:0.22,ease:"power3.out"}},{s});')

# ---------------- overlays ----------------
HIDE_SUBS = {13, 14, 15, 29}       # cards / counter own the screen there
ov, ojs = [], []
# title 0.15 -> 2.5
ov.append('<div id="title" class="clip ovl" data-start="0" data-duration="2.5" data-track-index="3">'
          '<div class="title-in" id="titleIn">المونديال خلا <span class="y">الحفاري</span>!</div></div>')
ojs.append('tl.fromTo("#titleIn",{scale:1.12},{scale:1,duration:0.45,ease:"back.out(1.8)"},0);')
ojs.append('tl.to("#titleIn",{opacity:0,y:-30,duration:0.25,ease:"power2.in"},2.22);')
# lower third: "حسب هسبريس" with chunk 3, 2.5 s
lt0 = st(3)
ov.append(f'<div id="lt" class="clip ovl" data-start="{lt0}" data-duration="2.5" data-track-index="4">'
          '<div class="lt-box" id="ltBox"><span class="lt-bar"></span>حسب هسبريس</div></div>')
ojs.append(f'tl.fromTo("#ltBox",{{xPercent:110}},{{xPercent:0,duration:0.35,ease:"power3.out"}},{lt0});')
ojs.append(f'tl.to("#ltBox",{{xPercent:110,duration:0.3,ease:"power3.in"}},{lt0+2.15});')
# place labels
def label(lid, text, t0, dur):
    ov.append(f'<div id="{lid}" class="clip ovl" data-start="{t0}" data-duration="{dur}" data-track-index="4">'
              f'<div class="place" id="{lid}In"><span class="pin"></span>{text}</div></div>')
    ojs.append(f'tl.fromTo("#{lid}In",{{y:-40,opacity:0}},{{y:0,opacity:1,duration:0.3,ease:"back.out(2)"}},{t0});')
    ojs.append(f'tl.to("#{lid}In",{{opacity:0,duration:0.2}},{round(t0+dur-0.22,3)});')
label("lbl1", "المحمدية · بني يخلف", st(8), round(en(8) - st(8) + 0.3, 3))
label("lbl2", "الناظور", C[24]["words"][3]["start"], round(en(25) - C[24]["words"][3]["start"], 3))
# three cards (chunks 15,16,17)
c0, c1 = st(13) - 0.05, en(15) + 0.15
cards = [("وسط المدينة", "الجماعة", "#1F5FA8"), ("الطريق الوطنية", "وزارة التجهيز", "#1E6B45"), ("الأوطوروت", "شركة الطرق السيارة", "#C1272D")]
cards_html = "".join(f'<div class="card" id="card{i}"><span class="k" style="background:{col}">{a}</span><span class="arr">←</span><span class="v">{b}</span></div>'
                     for i, (a, b, col) in enumerate(cards))
ov.append(f'<div id="cards" class="clip ovl" data-start="{round(c0,3)}" data-duration="{round(c1-c0,3)}" data-track-index="5"><div class="cards">{cards_html}</div></div>')
for i in range(3):
    t = st(13 + i)
    ojs.append(f'tl.fromTo("#card{i}",{{x:-80,opacity:0}},{{x:0,opacity:1,duration:0.32,ease:"back.out(1.6)"}},{t});')
ojs.append(f'tl.to(".card",{{opacity:0,duration:0.2}},{round(c1-0.22,3)});')
# counter 0 -> 80.000 درهم (chunk 33 -> just before chunk 34)
k0, k1 = st(29) - 0.05, st(30) - 0.06
ov.append(f'<div id="counter" class="clip ovl" data-start="{round(k0,3)}" data-duration="{round(k1-k0,3)}" data-track-index="5">'
          '<div class="cnt-wrap" id="cntWrap"><div class="cnt" id="cntNum">0</div><div class="cnt-u">درهم</div></div></div>')
ojs.append(f'''(function(){{ const o={{v:0}}; const el=document.getElementById("cntNum");
  tl.fromTo("#cntWrap",{{scale:0.6,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2)"}},{k0});
  tl.to(o,{{v:80000,duration:1.2,ease:"power2.out",onUpdate:()=>{{el.textContent=String(Math.round(o.v)).replace(/\\B(?=(\\d{{3}})+(?!\\d))/g,".");}}}},{k0+0.1});
  tl.fromTo("#cntWrap",{{scale:1}},{{scale:1.08,duration:0.12,yoyo:true,repeat:1,immediateRender:false}},{k0+1.32});
  tl.to("#cntWrap",{{opacity:0,duration:0.18}},{round(k1-0.2,3)}); }})();''')

# ---------------- subtitles ----------------
subs = []
for c in C:
    if c["i"] in HIDE_SUBS:
        continue
    words = []
    for w in c["text"].split():
        cls = ' class="y"' if c["hl"] and w == c["hl"] else ""
        words.append(f"<span{cls}>{w}</span>")
    s0, s1 = c["start"], c["end"]
    sid = f"sub{c['i']:02d}"
    subs.append(f'<div id="{sid}" class="clip sub" data-start="{s0}" data-duration="{round(s1-s0+0.06,3)}" data-track-index="6"><div class="sub-in" id="{sid}t"><span class="b">{" ".join(words)}</span></div></div>')
    ojs.append(f'tl.fromTo("#{sid}t",{{y:14,opacity:0}},{{y:0,opacity:1,duration:0.12,ease:"power2.out"}},{s0});')

# ---------------- sound effects (no music) ----------------
SFX = [("syn-impact", 0.02, 1.3, 0.45), ("syn-swoosh", st(2) - 0.12, 0.35, 0.22),
       ("syn-swoosh-soft", st(9) - 0.12, 0.3, 0.15), ("syn-swoosh-soft", st(12) - 0.12, 0.3, 0.15),
       ("syn-swoosh-soft", st(24) - 0.12, 0.3, 0.15), ("syn-shutter", C[16]["words"][2]["start"], 0.22, 0.3),
       ("syn-gavel", C[27]["words"][2]["start"], 0.7, 0.3), ("syn-pop", st(29) + 0.08, 0.07, 0.3),
       ("syn-notification", st(32), 0.5, 0.2)]
SFXMAP = json.load(open("assets/sfx/chosen.json")) if os.path.exists("assets/sfx/chosen.json") else {}
aud = [f'<audio id="voice" src="output/voice_clean.wav" data-start="0" data-duration="{TL["voice_duration"]}" data-track-index="7" data-volume="1"></audio>']
for n, (f, t, d, v) in enumerate(SFX):
    f = SFXMAP.get(f, f + ".wav")
    aud.append(f'<audio id="sfx{n}" src="assets/sfx/{f}" data-start="{round(max(0,t),3)}" data-duration="{d}" data-track-index="{8 + n % 2}" data-volume="{v}"></audio>')

css = r'''
@font-face{font-family:"Lalezar";src:url(assets/fonts/lalezar-arabic-400-normal.woff2) format("woff2");unicode-range:U+0600-06FF,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F;}
@font-face{font-family:"Lalezar";src:url(assets/fonts/lalezar-latin-400-normal.woff2) format("woff2");unicode-range:U+0000-00FF,U+2000-206F;}
@font-face{font-family:"Tajawal";font-weight:800;src:url(assets/fonts/tajawal-arabic-800-normal.woff2) format("woff2");unicode-range:U+0600-06FF,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F;}
@font-face{font-family:"Tajawal";font-weight:800;src:url(assets/fonts/tajawal-latin-800-normal.woff2) format("woff2");unicode-range:U+0000-00FF,U+2000-206F,U+2190-21FF;}
@font-face{font-family:"Tajawal";font-weight:900;src:url(assets/fonts/tajawal-arabic-900-normal.woff2) format("woff2");unicode-range:U+0600-06FF,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F;}
@font-face{font-family:"Tajawal";font-weight:900;src:url(assets/fonts/tajawal-latin-900-normal.woff2) format("woff2");unicode-range:U+0000-00FF,U+2000-206F,U+2190-21FF;}
@font-face{font-family:"Alexandria";font-weight:900;src:url(assets/fonts/alexandria-arabic-900-normal.woff2) format("woff2");unicode-range:U+0600-06FF,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F;}
@font-face{font-family:"Alexandria";font-weight:900;src:url(assets/fonts/alexandria-latin-900-normal.woff2) format("woff2");unicode-range:U+0000-00FF,U+2000-206F;}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#000}
body{font-family:"Tajawal",sans-serif}
.clip{position:absolute;inset:0;width:1080px;height:1920px}
.shot{overflow:hidden;background:#000}
.vshot{z-index:1}
.media{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;transform-origin:50% 50%;display:block}
.ovl{pointer-events:none;z-index:20}
.y{color:#F5B700}
.title-in{position:absolute;left:0;right:0;top:560px;padding:0 90px;text-align:center;direction:rtl;font-family:"Lalezar";font-size:132px;line-height:1.15;color:#FFFFFF;text-shadow:0 10px 0 rgba(0,0,0,.55),0 0 40px rgba(0,0,0,.6);-webkit-text-stroke:10px #111;paint-order:stroke fill}
.lt-box{position:absolute;right:0;top:300px;direction:rtl;display:flex;align-items:center;gap:22px;background:#C1272D;color:#fff;font-family:"Alexandria";font-weight:900;font-size:54px;padding:22px 60px 26px 44px;border-radius:0 0 0 0;box-shadow:0 12px 30px rgba(0,0,0,.45)}
.lt-bar{display:inline-block;width:12px;height:56px;background:#F5B700}
.place{position:absolute;right:130px;top:300px;direction:rtl;display:flex;align-items:center;gap:16px;background:rgba(17,17,17,.82);color:#fff;font-family:"Alexandria";font-weight:900;font-size:50px;padding:16px 34px 20px;border-radius:16px;border-right:10px solid #F5B700}
.pin{width:22px;height:22px;border-radius:50%;background:#F5B700;box-shadow:0 0 0 6px rgba(245,183,0,.3)}
.cards{position:absolute;left:90px;right:90px;top:640px;display:flex;flex-direction:column;gap:30px;direction:rtl}
.card{display:flex;align-items:center;gap:22px;background:rgba(255,255,255,.96);border-radius:24px;padding:22px 26px;box-shadow:0 16px 40px rgba(0,0,0,.45);font-family:"Tajawal";font-weight:900;font-size:44px;color:#111}
.card .k{color:#fff;border-radius:16px;padding:8px 20px 12px;font-size:40px;white-space:nowrap}
.card .arr{color:#F5B700;font-size:56px;-webkit-text-stroke:2px #111}
.card .v{white-space:nowrap}
.cnt-wrap{position:absolute;left:0;right:0;top:760px;text-align:center;direction:rtl}
.cnt{font-family:"Alexandria";font-weight:900;font-size:190px;line-height:1;color:#F5B700;direction:ltr;-webkit-text-stroke:12px #111;paint-order:stroke fill;text-shadow:0 14px 0 rgba(0,0,0,.5)}
.cnt-u{font-family:"Alexandria";font-weight:900;font-size:96px;color:#fff;-webkit-text-stroke:9px #111;paint-order:stroke fill;margin-top:6px}
.sub{z-index:30;pointer-events:none}
.sub-in{position:absolute;left:130px;right:130px;bottom:690px;text-align:center;direction:rtl;font-family:"Tajawal";font-weight:800;font-size:80px;line-height:1.22;color:#FFFFFF;-webkit-text-stroke:13px #000;paint-order:stroke fill;text-shadow:0 6px 14px rgba(0,0,0,.6)}
.sub-in .b{background:rgba(0,0,0,.62);padding:2px 22px 10px;border-radius:20px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
#logo{z-index:40;pointer-events:none}
.logo-in{position:absolute;right:44px;top:44px;width:150px;height:150px;filter:drop-shadow(0 6px 10px rgba(0,0,0,.5))}
.logo-in svg{width:100%;height:100%;display:block}
#grad{position:absolute;inset:0;z-index:10;pointer-events:none;background:linear-gradient(to bottom,rgba(0,0,0,.35) 0,rgba(0,0,0,0) 18%,rgba(0,0,0,0) 52%,rgba(0,0,0,.45) 72%,rgba(0,0,0,.2) 100%)}
'''

LOGO = open('assets/logo/dr3lach-badge.svg').read().replace('<svg ', '<svg style="width:100%;height:100%" ', 1)
html = f'''<!doctype html>
<html lang="ar" data-resolution="portrait">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<title>شكون كيخلص الحفاري؟</title>
<script src="assets/gsap.min.js"></script>
<style>{css}</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
{chr(10).join(shot_html)}
<div id="grad" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="3"></div>
{chr(10).join(ov)}
{chr(10).join(subs)}
<div id="logo" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="10"><div class="logo-in">{LOGO}</div></div>
{chr(10).join(aud)}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
{chr(10).join(ojs)}
window.__timelines = window.__timelines || {{}};
window.__timelines["main"] = tl;
</script>
</body>
</html>'''
open("index.html", "w").write(html)
print("shots", len(SHOTS), "subs", len(subs), "sfx", len(aud))
