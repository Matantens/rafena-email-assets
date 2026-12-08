# Stills for the 2026-12-08 trend videos: Rafena colour fields, drawn sufganiyot, real Nature-Pharm packshots.
import math, random, pathlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = pathlib.Path(__file__).resolve().parents[2]
F = R/'video-studio/fonts'
W,H = 1080,1920
C = dict(lav=(205,191,234), lime=(221,242,154), coral=(255,104,79), ink=(36,34,60), ivory=(255,248,240), plum=(59,47,102))
def shade(c,k): return tuple(max(0,min(255,int(v*k))) for v in c)
def bg(color, cx=540, cy=1500, n=28, k=1.07):
    im = Image.new('RGB',(W,H),C[color]); d = ImageDraw.Draw(im)
    col = shade(C[color], k if color not in ('ink','plum') else 1.35)
    for i in range(0,n,2):
        a0 = 2*math.pi*i/n; a1 = 2*math.pi*(i+1)/n; Rr=3000
        d.polygon([(cx,cy),(cx+Rr*math.cos(a0),cy+Rr*math.sin(a0)),(cx+Rr*math.cos(a1),cy+Rr*math.sin(a1))], fill=col)
    return im
def dots(im, color, seed=1, n=16, avoid=(300,620,780,1460)):
    random.seed(seed); d=ImageDraw.Draw(im)
    for _ in range(n):
        x=random.randint(60,1020); y=random.randint(560,1560); r=random.randint(8,24)
        if avoid[0]<x<avoid[2] and avoid[1]<y<avoid[3]: continue
        d.ellipse([x-r,y-r,x+r,y+r], fill=C[color])
def shadow(im, x0, x1, y, color, strength=120):
    sh = Image.new('L',(W,H),0); ImageDraw.Draw(sh).ellipse([x0, y-30, x1, y+32], fill=strength)
    sh = sh.filter(ImageFilter.GaussianBlur(24)); im.paste(Image.new('RGB',(W,H),shade(C[color],0.55)),(0,0),sh)
def sufganiya(im, color, top, cx=540, base=1380, w=640, seed=1):
    """A drawn sufganiya (front 3/4 view): golden dough, pale band, topping on top."""
    h = int(w*0.72); x0, x1 = cx-w//2, cx+w//2; y0 = base-h
    shadow(im, x0+20, x1-20, base, color, 140)
    lay = Image.new('RGBA',(W,H),(0,0,0,0)); d = ImageDraw.Draw(lay)
    for i in range(40):   # dough with a soft vertical gradient
        t = i/39; c = (int(222-40*t), int(150-55*t), int(60-25*t), 255)
        inset = int(i*1.2)
        d.ellipse([x0+inset, y0+inset, x1-inset, base-inset*0.2], fill=c)
    # the pale band around the middle
    d.ellipse([x0+6, y0+h*0.50, x1-6, y0+h*0.80], fill=(246,224,178,255))
    d.ellipse([x0+10, y0+h*0.44, x1-10, y0+h*0.70], fill=(214,140,58,255))
    # top highlight
    d.ellipse([cx-w*0.30, y0+h*0.06, cx+w*0.10, y0+h*0.24], fill=(240,178,96,255))
    random.seed(seed)
    if top == 'jam':      # powdered sugar + jam dot with a drip
        for _ in range(900):
            a = random.random()*2*math.pi; rr = random.random()**0.6
            x = cx + math.cos(a)*rr*w*0.46; y = y0 + h*0.22 + math.sin(a)*rr*h*0.20
            d.ellipse([x-3,y-3,x+3,y+3], fill=(255,253,248,235))
        d.ellipse([cx-70, y0+h*0.12, cx+70, y0+h*0.30], fill=(196,22,48,255))
        d.ellipse([cx-40, y0+h*0.14, cx+10, y0+h*0.20], fill=(240,90,110,255))
        d.rounded_rectangle([cx+20, y0+h*0.22, cx+52, y0+h*0.42], radius=16, fill=(196,22,48,255))
    else:
        main = {'pistachio': (150,190,80,255), 'dulce': (190,118,52,255)}[top]
        light = {'pistachio': (190,222,120,255), 'dulce': (226,160,92,255)}[top]
        d.ellipse([x0+40, y0-10, x1-40, y0+h*0.36], fill=main)
        for k in range(7):   # drips
            dx = x0+90+k*(w-180)/6; dl = random.randint(50,120)
            d.rounded_rectangle([dx-22, y0+h*0.18, dx+22, y0+h*0.18+dl], radius=22, fill=main)
        d.ellipse([cx-w*0.25, y0+8, cx+w*0.05, y0+h*0.12], fill=light)
        if top == 'pistachio':
            for _ in range(60):
                x = random.uniform(x0+80, x1-80); y = random.uniform(y0+10, y0+h*0.28)
                s = random.randint(6,13); d.rectangle([x-s,y-s/2,x+s,y+s/2], fill=(96,140,52,255))
        else:
            for k in range(5):
                yy = y0 + 20 + k*28
                d.line([(x0+110, yy), (x1-110, yy+30)], fill=(120,66,28,255), width=10)
    im.paste(lay,(0,0),lay)
def packshot(im, color, pid, part, cx, h, base=1440):
    p = Image.open(R/f'social-studio/products/{pid}-{part}.png').convert('RGBA'); p = p.crop(p.getbbox())
    s = h/p.height; p = p.resize((round(p.width*s), h), Image.LANCZOS)
    x = int(cx - p.width/2); y = base - h
    shadow(im, x-20, x+p.width+20, base, color); im.paste(p,(x,y),p)
def stamp(im, cx, cy, r=150, fill='ink', fg='lime', text='10/10', ang=-12):
    s = Image.new('RGBA',(2*r+20,2*r+20),(0,0,0,0)); d = ImageDraw.Draw(s)
    d.ellipse([10,10,2*r+10,2*r+10], fill=C[fill]+(255,), outline=C[fg]+(255,), width=10)
    f = ImageFont.truetype(str(F/'fredoka-700.ttf'), int(r*0.62)); tw = d.textlength(text, font=f)
    d.text(((2*r+20-tw)/2, r+10-r*0.42), text, font=f, fill=C[fg]+(255,))
    s = s.rotate(ang, resample=Image.BICUBIC, expand=True)
    im.paste(s,(int(cx-s.width/2), int(cy-s.height/2)), s)
def bignum(im, text, color, y=760, size=260):
    d = ImageDraw.Draw(im); f = ImageFont.truetype(str(F/'fredoka-700.ttf'), size)
    w = d.textlength(text, font=f); d.text(((W-w)/2, y), text, font=f, fill=C[color])
def chat(im):
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([170, 760, 760, 930], radius=60, fill=C['ivory'])          # their message (left)
    d.rounded_rectangle([340, 990, 910, 1160], radius=60, fill=C['lime'])          # adviser answer (right)
    d.rounded_rectangle([170, 1220, 560, 1360], radius=60, fill=C['ivory'])
    for y, x0, x1 in ((845, 230, 690), (1075, 400, 850), (1290, 230, 500)):
        for k in range(3):
            d.rounded_rectangle([x0, y-12+k*0, x1-k*90, y+12], radius=12, fill=C['ink'] if k==0 else C['ink'])
            break

if __name__ == '__main__':
    A = R/'video/2026-12-08/rated-10'
    im = bg('lime'); dots(im,'coral',seed=2); packshot(im,'lime','cbd-10','bottle',540,880); im.save(A/'s1.jpg', quality=93)
    im = bg('lime'); dots(im,'coral',seed=3); packshot(im,'lime','cbd-10','bottle',640,880); stamp(im,290,1000,170); im.save(A/'s2.jpg', quality=93)
    im = bg('lav');  packshot(im,'lav','cbd-10','box',650,860); stamp(im,280,1040,135,ang=8); im.save(A/'s3.jpg', quality=93)
    im = bg('coral'); dots(im,'lime',seed=4); packshot(im,'coral','cbd-10','bottle',650,860); stamp(im,280,1040,135,ang=-8); im.save(A/'s4.jpg', quality=93)
    im = bg('lav'); dots(im,'ivory',seed=5); chat(im); stamp(im,820,1330,120,ang=10); im.save(A/'s5.jpg', quality=93)
    im = bg('lime'); packshot(im,'lime','pawsitive-10','bottle',650,860); stamp(im,280,1040,135,ang=-10); im.save(A/'s6.jpg', quality=93)
    im = bg('coral'); dots(im,'lime',seed=6); packshot(im,'coral','cbd-10','bottle',420,700); packshot(im,'coral','cbd-10','box',700,820); im.save(A/'s7.jpg', quality=93)
    B = R/'video/2026-12-08/sufganiya-town'
    im = bg('coral'); dots(im,'ivory',seed=7,avoid=(180,800,900,1460)); sufganiya(im,'coral','jam',seed=1); im.save(B/'s1.jpg', quality=93)
    im = bg('lav'); sufganiya(im,'lav','jam',w=720,seed=2); im.save(B/'s2.jpg', quality=93)
    im = bg('lime'); sufganiya(im,'lime','pistachio',w=720,seed=3); im.save(B/'s3.jpg', quality=93)
    im = bg('coral'); sufganiya(im,'coral','dulce',w=720,seed=4); im.save(B/'s4.jpg', quality=93)
    im = bg('lime'); dots(im,'coral',seed=8,n=26,avoid=(0,0,0,0)); im.save(B/'s5.jpg', quality=93)
    im = bg('lav'); dots(im,'ivory',seed=9); chat(im); im.save(B/'s6.jpg', quality=93)
    im = bg('coral'); dots(im,'lime',seed=10,avoid=(0,620,1080,1420)); bignum(im,'3,200+','ink',y=700,size=270); im.save(B/'s7.jpg', quality=93)
    im = bg('lime')
    for cx, top in ((260,'jam'),(540,'pistachio'),(820,'dulce')): sufganiya(im,'lime',top,cx=cx,base=1380,w=300,seed=cx)
    im.save(B/'s8.jpg', quality=93)
    print('ok')
