# RV05 end card: real CBD 10% pack on lavender; a call-timer chip "04:00" struck through beside "45 יום"
from PIL import Image, ImageDraw, ImageFilter, ImageFont
W,H=1080,1920
INK=(36,34,60); IVORY=(255,248,240); CORAL=(255,104,79); LAV=(205,191,234)
bg=Image.new('RGB',(W,H),LAV)
vig=Image.new('L',(W,H),0); d=ImageDraw.Draw(vig); d.ellipse((-300,100,W+300,H+100),fill=255); vig=vig.filter(ImageFilter.GaussianBlur(280))
bg=Image.composite(bg,Image.new('RGB',(W,H),(176,160,214)),vig)
bg=Image.blend(bg,Image.effect_noise((W,H),18).convert('RGB'),0.035).convert('RGBA')
pack=Image.open('social-studio/products/cbd-10-pack.png').convert('RGBA')
PW=560; pack=pack.resize((PW,int(pack.height*PW/pack.width)),Image.LANCZOS)
x=(W-PW)//2; y=640
sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).ellipse((x+30,y+pack.height-30,x+PW-30,y+pack.height+40),fill=(40,30,70,120))
bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(25))); bg.alpha_composite(pack,(x,y))
# timer chips, top area between headline and pack
dd=ImageDraw.Draw(bg)
fm=ImageFont.truetype('video-studio/fonts/fredoka-700.ttf',64)
def chip(cx,cy,w,h,fill,txt,col,rtl=False):
    dd.rounded_rectangle((cx-w//2,cy-h//2,cx+w//2,cy+h//2),radius=h//2,fill=fill)
    kw=dict(direction='rtl',language='he') if rtl else {}
    dd.text((cx,cy-2),txt,font=fm,fill=col,anchor='mm',**kw)
chip(750,540,250,100,IVORY,'04:00',INK)
dd.line([(645,545),(855,535)],fill=CORAL,width=9)
dd.line([(575,540),(505,540)],fill=INK,width=9); dd.line([(505,540),(530,515)],fill=INK,width=9); dd.line([(505,540),(530,565)],fill=INK,width=9)
chip(330,540,250,100,CORAL,'45 יום',IVORY,rtl=True)
bg.convert('RGB').save('video/2026-12-23-rv05/post/endcard.jpg',quality=93)
