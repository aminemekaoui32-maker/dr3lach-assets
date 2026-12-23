"""Clean the bill photo: flatten lighting, upscale x6, turn soft low-res ink into crisp edges. No text is redrawn."""
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, zoom, grey_closing, grey_dilation
K=6
a=np.asarray(Image.open('assets/my_images/01-fatoura-sam3i-basari.jpg').convert('RGB')).astype(float)
L=a.min(2)*.5+a.mean(2)*.5
bg=gaussian_filter(grey_closing(a.max(2),size=(25,25)),12)
f=a/bg[...,None]
r=(a[...,0]>150)&(a[...,1]<90)&(a[...,2]<90)                      # the red frame
y=(a[...,0]-a[...,2]>70)&(a[...,1]-a[...,2]>50)                  # the yellow marker
ink=np.clip(1-f.max(2),0,1); ink[grey_dilation(r,size=(3,3))]=0
up=lambda m:np.clip(zoom(m.astype(float),K,order=3),0,1)
I=gaussian_filter(up(ink),1.6); s=np.clip((I-.27)/(.45-.27),0,1); s=s*s*(3-2*s)
R=np.clip((gaussian_filter(up(r),3)-.4)/.2,0,1); Y=np.clip((gaussian_filter(up(y),5)-.35)/.3,0,1)
o=np.ones(I.shape+(3,))*[252,251,247]
for m,c in((Y,[255,232,60]),(s,[16,18,26]),(R,[228,0,15])): o=o*(1-m[...,None])+np.array(c)*m[...,None]
Image.fromarray(o.clip(0,255).astype('uint8')).save('assets/prep/bill-enhanced.png'); print(o.shape)
# same ink without frame/marker, finer, for the zoomed callouts
K=14; I=gaussian_filter(up(ink),3.6); s=np.clip((I-.30)/.09,0,1)[...,None]
o=np.array([255,225,0])*(1-s)+np.array([14,14,18])*s
Image.fromarray(o.clip(0,255).astype('uint8')).crop([v*K for v in(150,290,527,335)]).save('assets/prep/bill-zoom.png')
