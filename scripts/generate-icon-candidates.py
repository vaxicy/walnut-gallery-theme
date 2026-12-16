# -*- coding: utf-8 -*-
"""Walnut & Gallery Theme - icon candidates. Code-drawn, transparent, flat."""
import io, math, os
from PIL import Image, ImageDraw, ImageFont

S=3; W=1024
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(ROOT,"assets","logo-candidates")

# one identity colour per source palette group
C=[
 (107,31,39,255),   # Wine Burgundy
 (116,86,62,255),   # Clockwork
 (105,33,49,255),   # Wedding Wine
 (61,30,23,255),    # Dark Walnut / Vintage Port
 (160,182,206,255), # Cerulean Blue
 (108,113,64,255),  # Muted Olive / Moss
]
WALNUT=(59,36,25,255)
CREAM=(243,232,218,255)
PAPER=(250,246,239,255)
GOLD=(176,138,77,255)
LIGHT_BG=(211,199,183,255)
DARK_BG=(39,26,22,255)
LIGHT_INK=(59,36,25,255)
DARK_INK=(243,232,218,255)
FONT_DIR=r"C:\Windows\Fonts"

def font(n,s):
    try: return ImageFont.truetype(os.path.join(FONT_DIR,n),s)
    except Exception: return ImageFont.load_default()
def scr(p): return (p[0]*S,p[1]*S)
def wd(v): return max(1,int(round(v*S)))
def canvas(): return Image.new("RGBA",(W*S,W*S),(0,0,0,0))
def finish(i): return i.resize((W,W),Image.LANCZOS)
def poly(d,pts,c): d.polygon([scr(p) for p in pts],fill=c)
def disc(d,ctr,r,c): d.ellipse([ctr[0]*S-r*S,ctr[1]*S-r*S,ctr[0]*S+r*S,ctr[1]*S+r*S],fill=c)
def rrect(d,b,r,c): d.rounded_rectangle([b[0]*S,b[1]*S,b[2]*S,b[3]*S],radius=r*S,fill=c)
def line(d,pts,c,w): d.line([scr(p) for p in pts],fill=c,width=wd(w),joint="curve")
def bez(p0,p1,p2,n=48):
    out=[]
    for i in range(n+1):
        t=i/n;u=1-t
        out.append((u*u*p0[0]+2*u*t*p1[0]+t*t*p2[0],u*u*p0[1]+2*u*t*p1[1]+t*t*p2[1]))
    return out
def petal(d,cx,cy,ang,ln,col,wide=0.55):
    right=bez((0,0),(ln*wide,-ln*0.42),(0,-ln))
    left=bez((0,-ln),(-ln*wide,-ln*0.42),(0,0))
    ca,sa=math.cos(ang),math.sin(ang)
    poly(d,[(cx+x*ca-y*sa,cy+x*sa+y*ca) for x,y in right+left],col)

def frame(d,x,y,w,h,col,mat=CREAM):
    rrect(d,(x,y,x+w,y+h),18,col)
    rrect(d,(x+22,y+22,x+w-22,y+h-22),10,mat)

def cand_gallery_grid():
    img=canvas();d=ImageDraw.Draw(img)
    rrect(d,(210,180,814,844),30,WALNUT)
    for i,col in enumerate(C):
        r,c=divmod(i,3)
        x=250+c*184; y=230+r*270
        frame(d,x,y,144,210,col)
    return finish(img)

def cand_stacked_frames():
    img=canvas();d=ImageDraw.Draw(img)
    for i,col in enumerate(C):
        off=i*18
        x=250+off; y=180+off*0.6
        frame(d,x,y,520,620,col)
    return finish(img)

def cand_arch():
    img=canvas();d=ImageDraw.Draw(img)
    r=(724-300)//2
    d.pieslice([300*S,180*S,724*S,(180+2*r)*S],180,360,fill=WALNUT)
    d.rectangle([300*S,(180+r)*S,724*S,850*S],fill=WALNUT)
    for i,col in enumerate(C):
        x=330+i*62
        h=190+((i%3)*55)
        rrect(d,(x,780-h,x+42,780),12,col)
    return finish(img)

def cand_open_book():
    img=canvas();d=ImageDraw.Draw(img)
    poly(d,[(512,500),(890,410),(890,800),(512,880)],PAPER)
    poly(d,[(512,500),(134,410),(134,800),(512,880)],CREAM)
    line(d,[(512,500),(512,880)],WALNUT,12)
    for i,col in enumerate(C[:3]):
        y=560+i*90
        rrect(d,(190,y,450,y+62),14,col)
    for i,col in enumerate(C[3:]):
        y=560+i*90
        rrect(d,(574,y,834,y+62),14,col)
    return finish(img)

def cand_medallion():
    img=canvas();d=ImageDraw.Draw(img)
    disc(d,(512,512),300,WALNUT)
    for i,col in enumerate(C):
        a=-math.pi/2+i*2*math.pi/6
        petal(d,512+220*math.cos(a),512+220*math.sin(a),a+math.pi/2,150,col,0.6)
    disc(d,(512,512),100,CREAM)
    disc(d,(512,512),38,GOLD)
    return finish(img)

def cand_shelf():
    img=canvas();d=ImageDraw.Draw(img)
    for row in range(2):
        y=270+row*320
        rrect(d,(210,y,814,y+56),10,WALNUT)
        for col_i in range(3):
            c=C[row*3+col_i]
            x=260+col_i*186
            rrect(d,(x,y-180,x+140,y),14,c)
            rrect(d,(x+18,y-162,x+122,y-24),8,CREAM)
    return finish(img)

CANDIDATES=[
 ("01","gallery-grid",cand_gallery_grid),("02","stacked-frames",cand_stacked_frames),
 ("03","walnut-arch",cand_arch),("04","open-gallery",cand_open_book),
 ("05","medallion",cand_medallion),("06","shelf",cand_shelf),
]

def centered(d,ctr,text,f,col):
    b=d.textbbox((0,0),text,font=f)
    d.text((ctr[0]-(b[2]-b[0])/2-b[0],ctr[1]-(b[3]-b[1])/2-b[1]),text,font=f,fill=col)

def sheet(icons,bg,ink,path):
    cw,ch=420,540;m,g,h=40,26,118
    sw=m*2+cw*3+g*2;sh=m+h+ch*2+g+m
    im=Image.new("RGBA",(sw,sh),bg);d=ImageDraw.Draw(im)
    ft=font("segoeuib.ttf",40);fn=font("segoeuib.ttf",30)
    fna=font("segoeui.ttf",26);fs=font("segoeui.ttf",20)
    centered(d,(sw/2,m+34),"WALNUT & GALLERY THEME",ft,ink)
    centered(d,(sw/2,m+82),"icon candidates",fs,ink)
    for i,(num,name,icon) in enumerate(icons):
        r,c=divmod(i,3);gx=m+c*(cw+g);gy=m+h+r*(ch+g)
        im.alpha_composite(icon.resize((260,260),Image.LANCZOS),(gx+(cw-260)//2,gy+30))
        centered(d,(gx+cw/2,gy+330),num,fn,ink)
        centered(d,(gx+cw/2,gy+372),name,fna,ink)
        centered(d,(gx+cw/2,gy+404),"1024 x 1024  PNG",fs,ink)
    save(im.convert("RGB"),path)

def strip(icons,path):
    sz,g,m=150,18,30
    sw=m*2+sz*len(icons)+g*(len(icons)-1);sh=m*2+sz+34
    im=Image.new("RGBA",(sw,sh),LIGHT_BG);d=ImageDraw.Draw(im)
    f=font("segoeuib.ttf",20)
    for i,(num,_n,icon) in enumerate(icons):
        x=m+i*(sz+g)
        im.alpha_composite(icon.resize((sz,sz),Image.LANCZOS),(x,m))
        centered(d,(x+sz/2,m+sz+16),num,f,LIGHT_INK)
    save(im.convert("RGB"),path)

def save(img,path):
    buf=io.BytesIO();img.save(buf,format="PNG")
    os.makedirs(os.path.dirname(path),exist_ok=True)
    with open(path,"wb") as fh: fh.write(buf.getvalue())

def main():
    os.makedirs(OUT,exist_ok=True)
    icons=[]
    for num,name,fn in CANDIDATES:
        icon=fn();box=icon.getbbox()
        if box is None: raise AssertionError(name+" empty")
        if box[0]<70 or box[1]<70 or box[2]>954 or box[3]>954:
            raise AssertionError(name+" out of safe area: "+str(box))
        save(icon,os.path.join(OUT,"%s-%s.png"%(num,name)))
        print("wrote",num,name,box)
        icons.append((num,name,icon))
    sheet(icons,LIGHT_BG,LIGHT_INK,os.path.join(OUT,"contact-light.png"))
    sheet(icons,DARK_BG,DARK_INK,os.path.join(OUT,"contact-dark.png"))
    strip(icons,os.path.join(OUT,"inline-strip.png"))
    print("wrote contact sheets")

if __name__=="__main__": main()
