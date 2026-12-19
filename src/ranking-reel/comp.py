import cv2,numpy as np,subprocess as sp,sys
W,H,FPS=1080,1920,30; B=60/129.2; NB=75
DUR=NB*B; NF=int(round(DUR*FPS))
RK='/home/claude/tomarpadel-media/2026-12/app-video/ranking/'
def rgba(p):
    a=cv2.imread(p,cv2.IMREAD_UNCHANGED); return a
A={n:rgba(f'a/{n}.png') for n in ['t_ranking','t_comeca','t_conta','t_divisao','t_final','t_naapp','c_tabela','c_div','c_reg','c_conta','c_foto','c_sobe','c_foto2','c_final','end','phone']}
MASK=cv2.imread('a/screenmask.png',0).astype(np.float32)/255
SW,SH=MASK.shape[1],MASK.shape[0]; PW,PH=A['phone'].shape[1],A['phone'].shape[0]
FOTO={n:cv2.imread(f'a/foto{n}.jpg') for n in ['5ea939b7','8744c24f','320fb921','bd8f39e2','0692da41','1468f2ad']}
def grade(img,dark=.62):
    navy=np.full_like(img,(110,64,21)); out=cv2.addWeighted(img,dark,navy,.25,0)
    return out
# fundo do telemóvel: foto03 desfocada e escura
BG=cv2.GaussianBlur(cv2.resize(FOTO['1468f2ad'],(W,H)),(0,0),18); BG=grade(BG,.38)
# end bg: gradiente navy
yy,xx=np.mgrid[0:H,0:W]; d=np.sqrt(((xx-0.7*W)/W)**2+((yy)/H*0.9)**2)
c0=np.array([150,90,29.]); c1=np.array([110,64,21.]); c2=np.array([79,44,13.])
t=np.clip(d/1.0,0,1)[...,None]; ENDBG=np.where(t<.45, c0+(c1-c0)*(t/.45), c1+(c2-c1)*((t-.45)/.55)).astype(np.uint8)
def over(fr,img,x,y,alpha=1.0,scale=1.0):
    if scale!=1.0: img=cv2.resize(img,None,fx=scale,fy=scale,interpolation=cv2.INTER_LINEAR)
    h,w=img.shape[:2]; x=int(round(x)); y=int(round(y))
    x0,y0=max(x,0),max(y,0); x1,y1=min(x+w,W),min(y+h,H)
    if x1<=x0 or y1<=y0: return
    sub=img[y0-y:y1-y,x0-x:x1-x]
    if sub.shape[2]==4:
        a=sub[...,3:4].astype(np.float32)/255*alpha; c=sub[...,:3]
    else: a=np.full(sub.shape[:2]+(1,),alpha,np.float32); c=sub
    roi=fr[y0:y1,x0:x1].astype(np.float32); fr[y0:y1,x0:x1]=(roi*(1-a)+c*a).astype(np.uint8)
def ease(t): t=min(max(t,0),1); return 1-(1-t)**3
def kb(foto,u,z0=1.0,z1=1.08,dx=0):  # ken burns u in [0,1]
    img=FOTO[foto]; h,w=img.shape[:2]; z=z0+(z1-z0)*u
    cw,ch=int(W/z*1.0),int(H/z*1.0); 
    sx=W/1188; # image is 1188x2112 -> base scale fits 1080 at z=1.1
    cw=int(1188/(1.1*z)*1.1*W/1188/ (W/1080)) if False else int(1188/ (z*1.1) )
    ch=int(cw*16/9); x0=int((w-cw)/2+dx*u*40); y0=int((h-ch)/2)
    x0=min(max(x0,0),w-cw); y0=min(max(y0,0),h-ch)
    return grade(cv2.resize(img[y0:y0+ch,x0:x0+cw],(W,H),interpolation=cv2.INTER_LINEAR))
# ecrãs: ler clips
def clipframes(name,t0,dur):
    f=RK+name; n=int(round(dur*FPS))+2
    p=sp.run(['ffmpeg','-v','error','-ss',str(t0),'-i',f,'-t',str(dur+0.2),'-vf',f'fps={FPS},scale={SW}:{SH}:flags=lanczos','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True)
    a=np.frombuffer(p.stdout,np.uint8).reshape(-1,SH,SW,3); return a
SEG=[ # (b0,b1,clip,t0,caption)
 (28,36,'tomarpadel-app-ranking-clip2-tabela.mp4',3.0,'c_tabela'),
 (36,40,'tomarpadel-app-ranking-clip5-filtros.mp4',7.0,'c_div'),
 (40,44,'tomarpadel-app-ranking-clip6-resultado.mp4',3.6,'c_reg'),
 (44,48,'tomarpadel-app-ranking-clip6-resultado.mp4',5.4,'c_conta'),
 (48,52,'tomarpadel-app-ranking-clip8-foto-ranking.mp4',6.3,'c_foto'),
 (56,60,'tomarpadel-app-ranking-clip6-resultado.mp4',12.6,'c_sobe'),
 (60,66,'tomarpadel-app-ranking-clip7-final-four.mp4',2.4,'c_final')]
PHOTOS=[(52,54,RK+'tomarpadel-app-ranking-16-foto-final.png'),(54,56,RK+'tomarpadel-app-ranking-17-foto-final-2.png')]
PIMG={p:cv2.imread(p) for _,_,p in PHOTOS}
CL=[clipframes(c,t0,(b1-b0)*B) for b0,b1,c,t0,_ in SEG]
INTRO=[(0,8,'5ea939b7','t_ranking',0),(8,12,'8744c24f','t_comeca',0),(12,16,'320fb921','t_conta',-1),(16,20,'bd8f39e2','t_divisao',1),(20,24,'0692da41','t_final',0)]
PX=(W-PW)//2; PY=455
def frame(i):
    t=i/FPS; b=t/B
    for b0,b1,foto,txt,dx in INTRO:
        if b0<=b<b1:
            u=(b-b0)/(b1-b0); fr=kb(foto,u,1.0,1.07,dx)
            tt=b-b0; e=ease(tt*B*FPS/7)  # 7 frames entrada
            img=A[txt]; h,w=img.shape[:2]
            over(fr,img,(W-w)/2,(H-h)/2-60+60*(1-e),alpha=e)
            if b0==0 and b>=4:  # ranking: pulse no beat 4
                pass
            return fr
    if 24<=b<28:
        fr=ENDBG.copy(); e=ease((b-24)*B*FPS/5); img=A['t_naapp']; h,w=img.shape[:2]
        over(fr,img,(W-w)/2,(H-h)/2,alpha=1,scale=1.15-0.15*e); return fr
    for b0,b1,p in PHOTOS:
        if b0<=b<b1:
            img=PIMG[p]; u=(b-52)/4; z=1.0+0.06*u
            h,w=img.shape[:2]; cw,ch=int(w/z),int(h/z); x0=(w-cw)//2; y0=(h-ch)//2
            fr=cv2.resize(img[y0:y0+ch,x0:x0+cw],(W,H),interpolation=cv2.INTER_CUBIC)
            if b<53: # flash de entrada
                e=ease((b-52)*B*FPS/4); fr=cv2.addWeighted(fr,e,np.full_like(fr,255),1-e,0)
            cimg=A['c_foto2']; hh,ww=cimg.shape[:2]; ec=ease((b-52)*B*FPS/6)
            over(fr,cimg,(W-ww)/2,1585,alpha=ec)
            return fr
    for k_,(b0,b1,c,t0,cap) in enumerate(SEG):
        if b0<=b<b1:
            fr=BG.copy(); fi=min(int((t-b0*B)*FPS),len(CL[k_])-1); scr=CL[k_][fi]
            ph=np.zeros((PH,PW,4),np.uint8); ph[12:12+SH,12:12+SW,:3]=scr; ph[12:12+SH,12:12+SW,3]=(MASK*255).astype(np.uint8)
            fr_a=A['phone']; a=fr_a[...,3:4].astype(np.float32)/255; ph[...,:3]=(ph[...,:3]*(1-a)+fr_a[...,:3]*a).astype(np.uint8); ph[...,3]=np.maximum(ph[...,3],fr_a[...,3])
            if k_==0:
                e=ease((b-b0)*B*FPS/9); y=PY+700*(1-e); sc=1.0
            else:
                e=ease((b-b0)*B*FPS/5); y=PY; sc=1.03-0.03*e
            # sombra
            over(fr,ph,PX-(sc-1)*PW/2,y-(sc-1)*PH/2,scale=sc)
            if cap=='c_final':
                z=1+0.3*ease(((b-b0)-0.3)*B*FPS/8); cx,cy=540,820
                cw,ch=W/z,H/z; x0=min(max(cx-cw/2,0),W-cw); y0=min(max(cy-ch/2,0),H-ch)
                fr=cv2.resize(fr[int(y0):int(y0+ch),int(x0):int(x0+cw)],(W,H),interpolation=cv2.INTER_CUBIC)
            if cap=='c_conta':
                z=1+0.45*ease(((b-b0)-0.5)*B*FPS/8); cx,cy=540,1380
                cw,ch=W/z,H/z; x0=min(max(cx-cw/2,0),W-cw); y0=min(max(cy-ch/2,0),H-ch)
                fr=cv2.resize(fr[int(y0):int(y0+ch),int(x0):int(x0+cw)],(W,H),interpolation=cv2.INTER_CUBIC)
            cimg=A[cap]; h,w=cimg.shape[:2]; ec=ease((b-b0)*B*FPS/6)
            over(fr,cimg,(W-w)/2,320-h/2+30*(1-ec),alpha=ec)
            return fr
    # end
    fr=ENDBG.copy(); e=ease((b-66)*B*FPS/8); img=A['end']; h,w=img.shape[:2]
    over(fr,img,(W-w)/2,(H-h)/2-40+50*(1-e),alpha=e); return fr
if __name__=='__main__':
    mode=sys.argv[1] if len(sys.argv)>1 else 'video'
    if mode=='stills':
        for bt in [49,51.5,52.5,55,58,61,63,65,70]:
            cv2.imwrite(f'st_{bt}.jpg',frame(int(bt*B*FPS)))
    else:
        enc=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','video_tmp.mp4'],stdin=sp.PIPE)
        for i in range(NF): enc.stdin.write(frame(i).tobytes())
        enc.stdin.close(); enc.wait(); print('frames',NF,enc.returncode)
