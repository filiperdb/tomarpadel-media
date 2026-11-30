A='file:///home/claude/bk/'
RED='radial-gradient(circle at 50% 45%,#e0213f 0%,#c8102e 55%,#9e0b23 100%)'
hat='''<svg viewBox="0 0 300 260" width="230" style="position:absolute;left:LEFTpx;top:TOPpx;transform:rotate(ROTdeg);transform-origin:50% 85%">
<path d="M44 196 C 72 120, 120 44, 205 32 C 250 26, 284 60, 266 98 C 244 90, 214 98, 206 128 C 198 156, 214 182, 238 196 Z" fill="#ffffff"/>
<rect x="24" y="198" width="240" height="46" rx="23" fill="#ffffff" stroke="#c8102e" stroke-width="7"/>
<circle cx="268" cy="98" r="30" fill="#c8102e"/><circle cx="268" cy="98" r="26" fill="#ffffff"/></svg>'''
def page(left,top,rot,w=780):
    return f'<!doctype html><meta charset=utf-8><body style="margin:0;width:1080px;height:1080px;background:{RED};position:relative;overflow:hidden"><img src="{A}logos/branco_simbolo20.png" style="position:absolute;width:{w}px;left:{(1080-w)//2-10}px;top:{(1080-664*w/1400)/2:.0f}px">'+hat.replace('LEFT',str(left)).replace('TOP',str(top)).replace('ROT',str(rot))+'</body>'
from playwright.sync_api import sync_playwright
import sys
L,T,R=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1080,'height':1080})
    open('h.html','w').write(page(L,T,R));pg.goto('file:///home/claude/dest/h.html');pg.wait_for_timeout(400);pg.screenshot(path='perfil-natal.png')
    open('h2.html','w').write(page(L,T,R).replace('<svg viewBox','<svg style="display:none" viewBox'));pg.goto('file:///home/claude/dest/h2.html');pg.wait_for_timeout(300);pg.screenshot(path='perfil-natal-sem-gorro.png');b.close()
from PIL import Image,ImageDraw
S=Image.new('RGB',(760,330),'white')
for i,f in enumerate(['perfil-natal.png','perfil-natal-sem-gorro.png']):
    for s,y in ((220,10),(64,250)):
        im=Image.open(f).convert('RGB').resize((s,s),Image.LANCZOS);m=Image.new('L',(s,s),0);ImageDraw.Draw(m).ellipse((0,0,s,s),fill=255);S.paste(im,(30+i*380,y),m)
S.save('natal-compara.png')
