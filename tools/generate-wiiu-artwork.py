#!/usr/bin/env python3
# Generate Wii U-themed PS5 package artwork. Requires Pillow.
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SYS=ROOT/"sce_sys"
SYS.mkdir(exist_ok=True)
size=512
icon=Image.new("RGB",(size,size)); px=icon.load()
for y in range(size):
    ty=y/(size-1)
    for x in range(size):
        glow=max(0.0,1.0-math.sqrt(((x/size-.28)/.9)**2+((y/size-.2)/.85)**2))
        px[x,y]=(int(18+20*glow),int(116+48*glow-22*ty),int(190+48*glow-20*ty))
draw=ImageDraw.Draw(icon)
draw.rounded_rectangle((34,34,478,478),radius=94,outline=(255,255,255),width=3)
fonts=["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf","/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf"]
font_path=next((p for p in fonts if Path(p).exists()),None)
font=ImageFont.truetype(font_path,112) if font_path else ImageFont.load_default()
wordmark="Wii U"; bbox=draw.textbbox((0,0),wordmark,font=font,stroke_width=1)
draw.text(((size-(bbox[2]-bbox[0]))//2,(size-(bbox[3]-bbox[1]))//2-5),wordmark,font=font,fill="white",stroke_width=1,stroke_fill="white")
icon.save(SYS/"icon0.png",optimize=True)
width,height=1920,1080
background=Image.new("RGBA",(width,height)); p=background.load()
for y in range(height):
    ty=y/(height-1)
    for x in range(width):
        tx=x/(width-1); glow=max(0.0,1.0-math.sqrt(((tx-.36)/.9)**2+((ty-.28)/.85)**2))
        p[x,y]=(int(191+31*glow-10*ty),int(226+20*glow-16*ty),int(244+10*glow-8*ty),255)
light=Image.new("RGBA",(width,height),(0,0,0,0)); ld=ImageDraw.Draw(light)
for cx,cy,r,a in [(310,260,300,17),(1540,190,260,12),(980,900,390,10)]:
    ld.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(255,255,255,a))
background=Image.alpha_composite(background,light.filter(ImageFilter.GaussianBlur(80)))
def dds_rgba(image):
    raw=image.tobytes("raw","RGBA")
    header=struct.pack("<7I",124,0x0002100F,image.height,image.width,image.width*4,0,1)+bytes(44)
    header+=struct.pack("<II4sIIIII",32,0x4,b"DX10",0,0,0,0,0)
    header+=struct.pack("<5I",0x1000,0,0,0,0)
    return b"DDS "+header+struct.pack("<5I",28,3,0,1,0)+raw
payload=dds_rgba(background)
for name in ("pic0.dds","pic1.dds","pic01.dds"):
    (SYS/name).write_bytes(payload)
print("Generated Wii U icon0.png and blank-menu pic0.dds/pic01.dds")
