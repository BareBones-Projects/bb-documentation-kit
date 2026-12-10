# BAREBONES PROJECTS®
# CULTURE BY CONCEPT
# © 2026 BareBones Projects®. All rights reserved. Client logos, brand marks, and featured project deliverables remain the property of their respective owners.
"""BareBones document banners. Requires Pillow; fonts are not bundled."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter, ImageChops
import math, os, sys, json
from PIL.PngImagePlugin import PngInfo
ROOT=Path(__file__).resolve().parent
BRAND=json.loads((ROOT/'brand.json').read_text(encoding='utf-8'))
W,H=1200,400
YELLOW=(223,254,0)
DOCS='README CHANGELOG COLORS FUNDRAISING POLICY INSTALLATION RELEASE LICENSE CONTRIBUTING SECURITY CODE_OF_CONDUCT ROADMAP SUPPORT API ARCHITECTURE FAQ'.split()
BOLD=os.environ.get('BAREBONES_BOLD_FONT','/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf')
MONO=os.environ.get('BAREBONES_MONO_FONT','/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf')
SOURCE=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'source'/'mountains.jpg'
OUT=ROOT/'assets'/'banners'; STATIC=OUT/'static'
OUT.mkdir(parents=True,exist_ok=True);STATIC.mkdir(exist_ok=True)
source=Image.open(SOURCE).convert('L');sw,sh=source.size
source=source.crop((int(sw*.013),int(sh*.035),int(sw*.982),int(sh*.947))).resize((W-20,H-20),Image.Resampling.LANCZOS)
source=ImageOps.autocontrast(source,cutoff=.35)
back=ImageOps.colorize(source,black=(9,9,9),white=(212,212,212))
shade=Image.new('L',source.size);sd=ImageDraw.Draw(shade)
for y in range(source.height):
 t=y/(source.height-1);sd.line((0,y,source.width,y),fill=round(8+105*math.exp(-((t-.58)/.23)**2)+38*t))
back=Image.composite(Image.new('RGB',source.size),back,shade)
base=Image.new('RGB',(W,H),(9,9,9));mask=Image.new('L',source.size)
ImageDraw.Draw(mask).rounded_rectangle((0,0,source.width-1,source.height-1),radius=23,fill=255)
base.paste(back,(10,10),mask);ImageDraw.Draw(base).rounded_rectangle((10,10,W-11,H-11),radius=23,outline=(54,54,54),width=1)
def tracked(draw,text,font,y,fill,spacing=2.4):
 widths=[draw.textlength(c,font=font) for c in text];x=(W-sum(widths)-spacing*(len(text)-1))/2
 for c,w in zip(text,widths):
  draw.text((round(x),y),c,font=font,fill=fill,anchor='lt');x+=w+spacing
palette=Image.new('P',(1,1));colors=[]
for i in range(192):
 v=round(i*255/191);colors.extend([v,v,v])
for i in range(64):
 t=i/63;colors.extend([round(c*t) for c in YELLOW])
palette.putpalette(colors)
def make(name):
 im=base.copy();d=ImageDraw.Draw(im);tracked(d,BRAND['brand']+'  •  '+BRAND['tagline'],ImageFont.truetype(MONO,20),132,(245,245,245),2.6)
 title=name+'.md';size=108
 while True:
  f=ImageFont.truetype(BOLD,size)
  if d.textlength(title,font=f)<=1080:break
  size-=2
 d.text((W/2,221),title,font=f,fill=YELLOW,anchor='mm')
 d.text((W/2,330),BRAND['copyright'],font=ImageFont.truetype(MONO,12),fill=(190,190,190),anchor='mm')
 d.line((40,358,1121,358),fill=(58,58,58),width=1)
 for x in (1132,1145,1158):d.polygon([(x,361),(x+8,350),(x+13,350),(x+5,361)],fill=(88,88,88))
 def frame(x):
  out=im.copy();g=Image.new('RGB',(W,H));gd=ImageDraw.Draw(g)
  gd.rounded_rectangle((x-25,355,x+25,361),radius=2,fill=(105,119,0));g=g.filter(ImageFilter.GaussianBlur(7));out=ImageChops.add(out,g)
  ImageDraw.Draw(out).rounded_rectangle((x-22,356,x+22,360),radius=2,fill=YELLOW);return out
 meta=PngInfo();meta.add_itxt('Copyright',BRAND['copyright']);meta.add_itxt('Brand',BRAND['brand']);meta.add_itxt('Tagline',BRAND['tagline'])
 frame(580).save(STATIC/(name+'.png'),optimize=True,pnginfo=meta)
 frames=[frame(round(92+(1067-92)*(1-math.cos(2*math.pi*i/24))/2)).quantize(palette=palette,dither=Image.Dither.NONE) for i in range(24)]
 frames[0].save(OUT/(name+'.gif'),save_all=True,append_images=frames[1:],duration=200,loop=0,disposal=1,optimize=True,comment=(BRAND['brand']+' | '+BRAND['tagline']+' | '+BRAND['copyright']).encode('utf-8'))
if __name__=='__main__':
 for n in DOCS:make(n)
