import sys
from PIL import Image, ImageOps, ImageFilter
import numpy as np
src,dst=sys.argv[1],sys.argv[2]
im=Image.open(src); a=im.split()[3]
g=np.array(ImageOps.autocontrast(im.convert('L'),cutoff=1)).astype(np.float32)/255
g=np.clip((g-0.5)*1.6+0.52,0,1)
stops=[(0,(6,22,44)),(0.4,(21,64,110)),(0.72,(95,208,245)),(1,(245,252,255))]
out=np.zeros(g.shape+(3,),np.float32)
for (p0,c0),(p1,c1) in zip(stops,stops[1:]):
    m=(g>=p0)&(g<=p1); t=((g-p0)/(p1-p0))[m][:,None]; out[m]=np.array(c0)*(1-t)+np.array(c1)*t
out+=np.random.default_rng(3).normal(0,12,g.shape)[...,None]
fig=Image.fromarray(np.clip(out,0,255).astype(np.uint8)); fig.putalpha(a)
W,H=im.size; pad=300
canvas=Image.new('RGBA',(W+pad*2,H+pad),(0,0,0,0))
yy,xx=np.mgrid[0:H,0:W]; step=14; r=np.sqrt((xx%step-step/2)**2+(yy%step-step/2)**2)
for off,alpha,rad in [(260,0.35,3.2),(140,0.6,4.6)]:
    dots=(r<rad).astype(np.float32)*np.array(a)/255*alpha
    d=Image.new('RGBA',im.size,(95,208,245)); d.putalpha(Image.fromarray((dots*255).astype(np.uint8)))
    canvas.alpha_composite(d,(pad-off,pad//2))
s=Image.new('RGBA',im.size,(95,208,245)); s.putalpha(a.point(lambda v:int(v*.9)))
glow=s.filter(ImageFilter.GaussianBlur(28))
canvas.alpha_composite(glow,(pad,pad//2)); canvas.alpha_composite(glow,(pad,pad//2)); canvas.alpha_composite(fig,(pad,pad//2))
canvas.crop(canvas.getbbox()).save(dst)
