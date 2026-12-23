import json,subprocess
M=[('01-fatoura-sam3i-basari.jpg','تفصيل فاتورة الضو، السطر «مكس إنعاش الفضاء السمعي البصري» مأطر بالأحمر (30,16 درهم)',['bill-line']),
('02-fatoura-kahraba-2012.png','فاتورة الكهرباء غشت 2012 (4114,66 درهم). أرقام الزبون/العقد/الفاتورة ممسوحين حيت الريبو عمومي',['bill-2012']),
('03-logo-2m.jpg','لوغو 2M',['logo-2m']),('04-jarida-rasmiya-1996.jpg','الجريدة الرسمية عدد 4391، فاتح يوليوز 1996، صفحة 1267. انتباه: هاد الصفحة فيها مراسيم أخرى، ماشي المادة 16 ديال قانون المالية',['jarida']),
('05-logo-onee.png','لوغو المكتب الوطني للكهرباء والماء',['logo-onee','logos']),('06-logo-lydec.png','لوغو ليديك',['logos']),('07-logo-redal.png','لوغو ريضال',['logos']),('08-logo-amendis.png','لوغو أمانديس',['logos']),
('09-majlis-hisabat.jpg','بناية المجلس الأعلى للحسابات',['majlis']),('10-logo-snrt.png','لوغو SNRT',['logo-snrt']),('11-snrt-binaya.jpg','بناية SNRT',['snrt-building']),
('12-othmani.jpg','سعد الدين العثماني (حسب ترتيب الصور فالبرومبت)',['othmani']),('13-benkirane.png','عبد الإله بنكيران (حسب ترتيب الصور فالبرومبت)',['benkirane']),('14-khalfi.jpg','مصطفى الخلفي (حسب ترتيب الصور فالبرومبت)',['khalfi']),('15-plf-2026.png','غلاف مشروع قانون المالية 2026',['plf'])]
S=json.load(open('output/shots.json')); W=json.load(open('output/words.json')); used={s['src'] for s in S}|{'meters-white'}
def say(s): return ' '.join(w['w'] for w in W if s['t']-.05<=w['s']<s['end']-.05)[:70]
o=['الصور ديالي وفين كيبانو فالفيديو','='*40]
for f,d,k in M:
    o+=['',f'assets/my_images/{f}',f'  شنو فيها: {d}']+[f"  {int(s['t'])//60}:{s['t']%60:04.1f}  «{say(s)}»" for s in S if s['src'] in k]
open('output/my_images.txt','w').write('\n'.join(o)+'\n')
cr={c['file'].split('/')[-1].rsplit('.',1)[0]:c for c in json.load(open('assets/footage/credits.json'))}
c=['CREDITS: tv_tax.mp4','='*50,'','VOICE','  Google Gemini TTS (gemini-3.8-flash-tts), voice Mako','','MUSIC',
'  "Deliberate Thought" Kevin MacLeod (incompetech.com)','  Licensed under Creative Commons: By Attribution 4.0 http://creativecommons.org/licenses/by/4.0/','  https://incompetech.com/music/royalty-free/mp3-royaltyfree/Deliberate%20Thought.mp3','  >>> خاص هاد السطرين يكونو فالوصف ديال الفيديو فيوتوب','',
'SOUND EFFECTS','  impact: "Deep Cinematic Impact" by MeijstroAudio, CC BY 4.0, https://freesound.org/people/MeijstroAudio/sounds/377303 (خاص الذكر فالوصف)','  whoosh: qubodup, CC0, https://freesound.org/people/qubodup/sounds/60026','  notification + highlight tone: synthesized for the channel (no third-party rights)','','FONTS','  Changa, SIL Open Font License 1.1 (provided by owner)','','FOOTAGE (Pixabay Content License, https://pixabay.com/service/license-summary/)']
for n in sorted(used):
    if n in cr: c.append(f"  {n}: {cr[n]['page']} by {cr[n]['user']}")
c+=['','IMAGES FROM THE OWNER (من عند المالك)']+[f'  assets/my_images/{f}' for f,_,_ in M]+['','LOGO / CHARACTER','  dr3lach-assets (channel own assets)']
open('output/credits.txt','w').write('\n'.join(c)+'\n'); print('missing credit:',[s for s in used if s not in cr and s not in sum((k for *_,k in M),[])])
print('unused footage:',[k for k in cr if k not in used])
