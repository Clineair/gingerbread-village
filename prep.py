from PIL import Image, ImageOps, ImageFilter, ImageEnhance
import os
d="/home/box/agent-data/agents/a7ee5b18-6d0d-4b45-8a6e-7a514dd9ead3/attachments/"
os.makedirs("img",exist_ok=True)
m={"sign":"1675f7b1","summit":"d2e9b20c","ballgame":"520ccd85","matchday":"d15bd1d5","seahawks":"8a1c72bf","champion":"2ab8a9b8"}
import glob
for k,p in m.items():
    f=glob.glob(d+p+"*")[0]
    im=ImageOps.exif_transpose(Image.open(f)).convert("RGB")
    im.thumbnail((1600,1600), Image.LANCZOS)
    im.save(f"img/{k}.jpg","JPEG",quality=82,optimize=True,progressive=True)
    print(k, im.size, os.path.getsize(f"img/{k}.jpg"))
# OG
sign=Image.open("img/sign.jpg")
w,h=sign.size
bg=sign.resize((1200,int(1200*h/w)),Image.LANCZOS)
top=(bg.height-630)//2
bg=bg.crop((0,top,1200,top+630)).filter(ImageFilter.GaussianBlur(30))
bg=ImageEnhance.Brightness(bg).enhance(0.28)
# dark navy tint
tint=Image.new("RGB",(1200,630),(8,14,40))
bg=Image.blend(bg,tint,0.55)
# crop the circle from the sign: estimate bounds
sw,sh=sign.size
# circle spans roughly x 0.145..0.865 of width, y 0.155..0.56 of height (portrait)
cx0,cx1=int(sw*0.135),int(sw*0.875)
cy0,cy1=int(sh*0.150),int(sh*0.570)
crop=sign.crop((cx0,cy0,cx1,cy1))
side=600
cw,ch=crop.size
s=side/max(cw,ch)
crop=crop.resize((int(cw*s),int(ch*s)),Image.LANCZOS)
from PIL import ImageDraw
mask=Image.new("L",crop.size,0)
ImageDraw.Draw(mask).ellipse((0,0,crop.size[0]-1,crop.size[1]-1),fill=255)
mask=mask.filter(ImageFilter.GaussianBlur(1.5))
px=(1200-crop.size[0])//2; py=(630-crop.size[1])//2
bg.paste(crop,(px,py),mask)
bg.save("og-preview.jpg","JPEG",quality=90,optimize=True,progressive=True)
print("og",bg.size,os.path.getsize("og-preview.jpg"), crop.size)
