"""Prepare the owner's images: privacy masks on bill numbers, clean upscales."""
from PIL import Image,ImageDraw,ImageFilter
M='assets/my_images/'; P='assets/prep/'
def up(f,o,w,box=None):
    im=Image.open(M+f).convert('RGB')
    if box: im=im.crop(box)
    k=w/im.width; im=im.resize((w,round(im.height*k)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6,70,2)); im.save(P+o,quality=93); print(o,im.size); return im
up('01-fatoura-sam3i-basari.jpg','bill-line.jpg',1581)
im=Image.open(M+"02-fatoura-kahraba-2012.png").convert("RGB")
for b in [(255,60,345,102),(70,0,130,22)]:   # client / contract / invoice numbers
    im.paste(im.crop(b).filter(ImageFilter.GaussianBlur(7)),b)
im.save(P+'bill-2012-masked.png'); k=3; im=im.resize((im.width*k,im.height*k),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,70,2)); im.save(P+'bill-2012.jpg',quality=93)
up('04-jarida-rasmiya-1996.jpg','jarida.jpg',1440); up('15-plf-2026.png','plf.jpg',2304)
up('09-majlis-hisabat.jpg','majlis.jpg',1700); up('11-snrt-binaya.jpg','snrt-building.jpg',1700)
up('12-othmani.jpg','othmani.jpg',1500); up('13-benkirane.png','benkirane.jpg',1400); up('14-khalfi.jpg','khalfi.jpg',1400)
a=Image.open(M+'03-logo-2m.jpg').convert('RGB'); a=a.resize((900,900),Image.LANCZOS); a.save(P+'logo-2m.png')
for f,o in(('05-logo-onee.png','onee'),('06-logo-lydec.png','lydec'),('07-logo-redal.png','redal'),('08-logo-amendis.png','amendis'),('10-logo-snrt.png','snrt')):
    im=Image.open(M+f).convert('RGBA'); w=Image.new('RGBA',im.size,'white'); w.alpha_composite(im)
    from PIL import ImageChops
    bb=ImageChops.difference(w.convert('RGB'),Image.new('RGB',im.size,'white')).getbbox(); w.convert('RGB').crop(bb).save(P+f'logo-{o}.png'); print(o,bb)
# blurred, darkened full-frame backgrounds for card shots
from PIL import ImageEnhance
for n in ('bill-line','bill-2012','jarida','majlis','snrt-building','othmani','benkirane','khalfi','plf'):
    im=Image.open(P+n+'.jpg').convert('RGB'); k=max(1920/im.width,1080/im.height); im=im.resize((round(im.width*k)+1,round(im.height*k)+1)); 
    x=(im.width-1920)//2; y=(im.height-1080)//2; im=im.crop((x,y,x+1920,y+1080)).resize((480,270)).filter(ImageFilter.GaussianBlur(9)).resize((1920,1080),Image.BICUBIC)
    im=ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(.42)).enhance(.8); im.save(P+n+'-bg.jpg',quality=90)
import shutil; shutil.copy(P+'bill-2012-masked.png',M+'02-fatoura-kahraba-2012.png')   # keep only the masked copy
