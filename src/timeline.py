#!/usr/bin/env python3
"""Forced alignment of the exact script onto output/voice_clean.wav.
Whisper words (output/transcript.json, from `hyperframes transcribe`) are matched to
the script words with difflib on normalised forms; unmatched script words are
interpolated by letter count between matched neighbours. Output: output/timeline.json
with 3-5 word subtitle chunks (exact script text), each with start/end."""
import json, re, difflib, subprocess

VOICE = "output/voice_clean.wav"
DUR = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", VOICE],
                           capture_output=True, text=True).stdout)
TAIL = 0.5

CHUNKS = [  # (text, highlighted word or None); concatenated = the script, verbatim
 ("سكان المحمدية فاقو", None),
 ("لقاو الطريق مقطعة بالحفاري.", "بالحفاري."),
 ("والسبب؟ المونديال.", "المونديال."),
 ("هسبريس نشرات بلي", None),
 ("الكاميوات التقال ديال", "الكاميوات"),
 ("أوراش كاس العالم،", None),
 ("حدا ملعب المنصورية،", None),
 ("خلاو الحفر ف طرقان", "الحفر"),
 ("المحمدية وبني يخلف.", None),
 ("والسؤال: إلا خسرات ليك", None),
 ("الطوموبيل ف حفرة،", None),
 ("شكون اللي غادي يخلص الإصلاح؟", "يخلص"),
 ("كل طريق عندها مولاها.", "مولاها."),
 ("ف وسط المدينة، الجماعة.", "الجماعة."),
 ("الطريق الوطنية، وزارة التجهيز.", "التجهيز."),
 ("والأوطوروت، شركة الطرق السيارة.", "السيارة."),
 ("شنو دير؟ صور الحفرة", "صور"),
 ("والطوموبيل، وعيط للبوليس", None),
 ("ولا الجدارمية يديرو محضر.", "محضر."),
 ("خلي الشهود والدوفي،", "الشهود"),
 ("وما تصلحش حتى تجمع الدليل.", "الدليل."),
 ("ومن بعد، محامي", "محامي"),
 ("يدخل ليك دعوى", None),
 ("ف المحكمة الإدارية.", "الإدارية."),
 ("وكاينين أحكام: ف الناظور،", "أحكام:"),
 ("طاحت طوموبيل ف حفرة", None),
 ("ف الطريق الوطنية،", None),
 ("والمحكمة الإدارية حكمات", "حكمات"),
 ("على وزارة التجهيز تخلص مولاها", None),
 ("80 ألف درهم.", "80"),
 ("وانتا، واش عمرك خسرات", None),
 ("ليك الطوموبيل ف حفرة؟", None),
 ("كتب لينا ف الكومنتير", "الكومنتير"),
 ("سمية المدينة، ونشوفو", None),
 ("فين كاينين أكثر الحفاري.", "الحفاري."),
]
script = " ".join(open("output/script.txt").read().split())
assert " ".join(c for c, _ in CHUNKS) == script, "chunks differ from the script"
for c, h in CHUNKS:
    assert 2 <= len(c.split()) <= 5, c
    assert h is None or h in c.split(), (c, h)

def norm(w):
    w = re.sub(r"[^\w]", "", w)
    w = re.sub("[أإآ]", "ا", w).replace("ة", "ه").replace("ى", "ي")
    for p in ("وال", "فال", "بال", "ال", "و", "ف"):
        if w.startswith(p) and len(w) > len(p) + 2:
            w = w[len(p):]; break
    return w[:4]

tw = [w for w in json.load(open("output/transcript.json")) if w.get("text", "").strip()]
sw = script.split()
sm = difflib.SequenceMatcher(a=[norm(w) for w in sw], b=[norm(w["text"]) for w in tw], autojunk=False)
t0 = [None] * len(sw); t1 = [None] * len(sw)
for a, b, n in sm.get_matching_blocks():
    for k in range(n):
        t0[a + k] = tw[b + k]["start"]; t1[a + k] = tw[b + k]["end"]
matched = sum(x is not None for x in t0)
# interpolate the gaps by letter count
anchors = [(-1, 0.0)] + [(i, t0[i]) for i in range(len(sw)) if t0[i] is not None] + [(len(sw), tw[-1]["end"])]
for (ia, ta), (ib, tb) in zip(anchors, anchors[1:]):
    gap = list(range(ia + 1, ib))
    if not gap: continue
    left = t1[ia] if ia >= 0 and t1[ia] is not None else ta
    L = [len(sw[i]) for i in gap]; tot = sum(L); acc = 0
    for i, l in zip(gap, L):
        t0[i] = left + (tb - left) * acc / tot; acc += l; t1[i] = left + (tb - left) * acc / tot
out, wi = [], 0
for ci, (c, h) in enumerate(CHUNKS):
    n = len(c.split())
    s, e = t0[wi], t1[wi + n - 1]
    out.append({"i": ci, "text": c, "hl": h, "start": round(max(0, s - 0.05), 3), "end": round(e + 0.05, 3),
                "words": [{"w": sw[wi + k], "start": round(t0[wi + k], 3)} for k in range(n)]})
    wi += n
for a, b in zip(out, out[1:]):          # no overlaps between consecutive groups
    if a["end"] > b["start"]: a["end"] = b["start"]
json.dump({"duration": round(DUR + TAIL, 3), "voice": VOICE, "voice_duration": DUR, "matched_words": f"{matched}/{len(sw)}",
           "chunks": out}, open("output/timeline.json", "w"), ensure_ascii=False, indent=1)
print("matched", matched, "/", len(sw), "duration", DUR)
for o in out: print(f'{o["i"]:2d} {o["start"]:6.2f}-{o["end"]:6.2f}  {o["text"]}')
