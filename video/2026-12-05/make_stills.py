import math, random, sys, pathlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = pathlib.Path('/home/claude/rafena-email-assets')
F = R/'video-studio/fonts'
W,H = 1080,1920
C = dict(lav=(205,191,234), lime=(221,242,154), coral=(255,104,79), ink=(36,34,60), ivory=(255,248,240))
def shade(c,k): return tuple(max(0,min(255,int(v*k))) for v in c)
def bg(color, rays=True, cx=540, cy=1500, n=28, k=1.07):
    im = Image.new('RGB',(W,H),C[color])
    if rays:
        d = ImageDraw.Draw(im); col = shade(C[color], k if color!='ink' else 1.35)
        for i in range(n):
            if i%2: continue
            a0 = 2*math.pi*i/n; a1 = 2*math.pi*(i+1)/n; Rr=3000
            d.polygon([(cx,cy),(cx+Rr*math.cos(a0),cy+Rr*math.sin(a0)),(cx+Rr*math.cos(a1),cy+Rr*math.sin(a1))], fill=col)
    return im
def dots(im, color, seed=1, n=14):
    random.seed(seed); d=ImageDraw.Draw(im)
    for _ in range(n):
        x=random.randint(60,1020); y=random.randint(560,1500); r=random.randint(8,26)
        if 380<x<700 and 700<y<1200: continue
        d.ellipse([x-r,y-r,x+r,y+r], fill=C[color])
def loading(path, color, pct, fg, bar_bg, sparkle=None):
    im = bg(color)
    if sparkle: dots(im, sparkle, seed=pct, n=22)
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(str(F/'fredoka-700.ttf'), 300)
    t = f"{pct}%"; w = d.textlength(t, font=f)
    d.text(((W-w)/2, 700), t, font=f, fill=C[fg])
    x0,x1,y0,y1 = 160, 920, 1100, 1170
    d.rounded_rectangle([x0,y0,x1,y1], radius=35, fill=bar_bg)
    if pct>0:
        d.rounded_rectangle([x0,y0,x0+max(70,(x1-x0)*pct/100),y1], radius=35, fill=C[fg])
    im.save(path, quality=93)
def product(path, color, items, rays=True, k=1.07):
    im = bg(color, rays, k=k)
    for pid, part, cx, h in items:
        p = Image.open(R/f'social-studio/products/{pid}-{part}.png').convert('RGBA')
        bb = p.getbbox(); p = p.crop(bb)
        s = h/p.height; p = p.resize((round(p.width*s), h), Image.LANCZOS)
        x = int(cx - p.width/2); y = 1440 - h
        sh = Image.new('L',(W,H),0); ImageDraw.Draw(sh).ellipse([x-20, 1440-28, x+p.width+20, 1440+30], fill=120)
        sh = sh.filter(ImageFilter.GaussianBlur(22)); im.paste(Image.new('RGB',(W,H),shade(C[color],0.55)),(0,0),sh)
        im.paste(p,(x,y),p)
    im.save(path, quality=93)
def plain(path, color, sparkle=None, seed=3):
    im = bg(color)
    if sparkle: dots(im, sparkle, seed=seed, n=18)
    im.save(path, quality=93)
A = R/'video/2026-12-05/loading-answer'
loading(A/'s1.jpg','coral',0,'ivory',(255,160,140))
loading(A/'s2.jpg','lav',25,'ink',(235,228,248))
loading(A/'s3.jpg','lime',55,'ink',(240,250,205))
loading(A/'s4.jpg','lav',85,'ink',(235,228,248))
loading(A/'s5.jpg','lime',100,'ink',(240,250,205),sparkle='coral')
plain(A/'s6.jpg','coral',sparkle='lime')
B = R/'video/2026-12-05/universe-sign'
plain(B/'s1.jpg','lav',sparkle='ivory',seed=5)
plain(B/'s2.jpg','lav',sparkle='coral',seed=6)
plain(B/'s3.jpg','coral',sparkle='lime',seed=7)
product(B/'s4.jpg','lime',[('cbd-10','bottle',540,860)])
product(B/'s5.jpg','coral',[('cbd-10','bottle',400,720),('cbd-10','box',700,860)])
product(B/'s6.jpg','lav',[('cbd-10','bottle',540,640)])
print('ok')
