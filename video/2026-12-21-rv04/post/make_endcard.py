# RV04 end card: real DREAM pack on garage green, "עבר טסט" sticker (off the label)
from PIL import Image, ImageDraw, ImageFilter, ImageFont
W,H=1080,1920
bg=Image.new('RGB',(W,H),(30,58,52))
vig=Image.new('L',(W,H),0); d=ImageDraw.Draw(vig); d.ellipse((-300,0,W+300,H+100),fill=255); vig=vig.filter(ImageFilter.GaussianBlur(260))
bg=Image.composite(bg,Image.new('RGB',(W,H),(14,30,27)),vig)
bg=Image.blend(bg,Image.effect_noise((W,H),18).convert('RGB'),0.04).convert('RGBA')
pack=Image.open('social-studio/products/dream-10-8cbn-pack.png').convert('RGBA')
PW=680; pack=pack.resize((PW,int(pack.height*PW/pack.width)),Image.LANCZOS)
x=(W-PW)//2; y=500
sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).ellipse((x+30,y+pack.height-30,x+PW-30,y+pack.height+45),fill=(0,0,0,150))
bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(25))); bg.alpha_composite(pack,(x,y))
cx,cy,r=215,585,112
st=Image.new('RGBA',(W,H),(0,0,0,0)); dd=ImageDraw.Draw(st)
dd.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(255,104,79,255)); dd.ellipse((cx-r+10,cy-r+10,cx+r-10,cy+r-10),outline=(255,248,240,255),width=4)
f=ImageFont.truetype('video-studio/fonts/fredoka-700.ttf',54)
dd.text((cx,cy-34),'עבר',font=f,fill=(255,248,240,255),anchor='mm',direction='rtl',language='he')
dd.text((cx,cy+24),'טסט',font=f,fill=(255,248,240,255),anchor='mm',direction='rtl',language='he')
dd.line([(cx-26,cy+72),(cx-8,cy+88),(cx+28,cy+58)],fill=(255,248,240,255),width=8,joint='curve')
bg.alpha_composite(st.rotate(-12,center=(cx,cy),resample=Image.BICUBIC))
bg.convert('RGB').save('video/2026-12-21-rv04/post/endcard.jpg',quality=93)
