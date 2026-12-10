# BAREBONES PROJECTS® | CULTURE BY CONCEPT
# © 2026 BareBones Projects®. All rights reserved. Client logos, brand marks, and featured project deliverables remain the property of their respective owners.
"""Generate matching raster assets and linked Markdown/HTML from one configuration."""
from pathlib import Path
from urllib.parse import urlsplit
from html import escape
import json, math, os, base64, re
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter, ImageChops
from PIL.PngImagePlugin import PngInfo
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'assets/footers'
BRAND=json.loads((ROOT/'brand.json').read_text())
DOCS='README CHANGELOG COLORS FUNDRAISING POLICY INSTALLATION RELEASE LICENSE CONTRIBUTING SECURITY CODE_OF_CONDUCT ROADMAP SUPPORT API ARCHITECTURE FAQ'.split()
Y=(223,254,0); W,H=1200,240
MONO=os.getenv('BAREBONES_MONO_FONT','/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf')
BOLD=os.getenv('BAREBONES_BOLD_FONT','/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf')
GLYPHS={'github':'<>','developer':'{}','website':'WWW','instagram':'[o]','x':'X','youtube':'>','discord':'::','linkedin':'in','bluesky':'~'}
def load_config():return json.loads((ROOT/'social-links.json').read_text())
def validate_url(u):
 if not isinstance(u,str) or any(c.isspace() or c in '<>"\\' for c in u):raise ValueError('Invalid URL')
 p=urlsplit(u)
 if p.scheme!='https' or not p.hostname or p.username or p.password:raise ValueError('Use an HTTPS URL without credentials')
 return u

def enabled_links(c):
 seen=set();out=[]
 for x in c['links']:
  if x['id'] not in GLYPHS or x['id'] in seen:raise ValueError('Unknown or duplicate link ID')
  seen.add(x['id'])
  if x['url'] is not None:
   validate_url(x['url']);out.append(x)
 return out

def markdown(c,prefix='assets',static=False):
 links=enabled_links(c);filename='FOOTER.png' if static else 'FOOTER.gif'
 # HTML is limited to tags supported by GitHub; escaping prevents attribute injection.
 row='\n'.join(f'  <a href="{escape(x["url"],quote=True)}"><img src="{escape(prefix)}/footers/social/{x["id"]}.png" width="126" alt="{escape(x["label"],quote=True)}"></a>' for x in links)
 return f'''<!-- barebones-footer:start -->
---
<p align="center">
  <img src="{escape(prefix)}/footers/{filename}" alt="{BRAND['brand']} | {BRAND['tagline']}" width="1200">
</p>
<p align="center">
{row}
</p>
<p align="center"><a href="{escape(validate_url(c['legal']),quote=True)}">Legal</a></p>

{BRAND['copyright']}
<!-- barebones-footer:end -->
'''

def meta():
 p=PngInfo()
 for k,v in [('Brand',BRAND['brand']),('Tagline',BRAND['tagline']),('Copyright',BRAND['copyright'])]:p.add_itxt(k,v)
 return p

def art():
 OUT.mkdir(parents=True,exist_ok=True);(OUT/'social').mkdir(exist_ok=True)
 src=Image.open(ROOT/'source/mountains.jpg').convert('L');sw,sh=src.size
 src=src.crop((int(sw*.013),int(sh*.035),int(sw*.982),int(sh*.947))).resize((1180,220),Image.Resampling.LANCZOS)
 src=ImageOps.autocontrast(src,cutoff=.35); back=ImageOps.colorize(src,black=(9,9,9),white=(170,170,170)); shade=Image.new('L',src.size);d=ImageDraw.Draw(shade)
 for y in range(220):d.line((0,y,1180,y),fill=round(35+130*min(1,y/160)))
 back=Image.composite(Image.new('RGB',src.size,(9,9,9)),back,shade)
 base=Image.new('RGB',(W,H),(9,9,9));mask=Image.new('L',src.size);ImageDraw.Draw(mask).rounded_rectangle((0,0,1179,219),radius=18,fill=255);base.paste(back,(10,10),mask)
 d=ImageDraw.Draw(base);d.rounded_rectangle((10,10,1189,229),radius=18,outline=(54,54,54));d.text((600,83),BRAND['brand'],font=ImageFont.truetype(BOLD,62),fill=Y,anchor='mm',stroke_width=0)
 d.text((600,128),BRAND['tagline'],font=ImageFont.truetype(MONO,22),fill=(245,245,245),anchor='mm')
 d.text((600,177),BRAND['copyright'],font=ImageFont.truetype(MONO,12),fill=(200,200,200),anchor='mm');d.line((40,216,1121,216),fill=(67,67,67))
 for x in (1132,1145,1158):d.polygon([(x,219),(x+8,208),(x+13,208),(x+5,219)],fill=(88,88,88))
 pal=Image.new('P',(1,1));colors=[]
 for i in range(192):v=round(i*255/191);colors.extend([v,v,v])
 for i in range(64):colors.extend([round(v*i/63) for v in Y])
 pal.putpalette(colors)
 def frame(x):
  im=base.copy();glow=Image.new('RGB',(W,16));gd=ImageDraw.Draw(glow);gd.rounded_rectangle((x-24,6,x+24,10),radius=2,fill=(110,125,0));glow=glow.filter(ImageFilter.GaussianBlur(3));overlay=Image.new('RGB',(W,H));overlay.paste(glow,(0,208));im=ImageChops.add(im,overlay);ImageDraw.Draw(im).rounded_rectangle((x-22,214,x+22,218),radius=2,fill=Y);return im
 frame(580).save(OUT/'FOOTER.png',optimize=True,pnginfo=meta())
 frames=[frame(round(92+975*(1-math.cos(2*math.pi*i/24))/2)).quantize(palette=pal,dither=Image.Dither.NONE) for i in range(24)]
 frames[0].save(OUT/'FOOTER.gif',save_all=True,append_images=frames[1:],loop=0,duration=200,disposal=1,optimize=True,comment=BRAND['copyright'].encode())
 for x in load_config()['links']:
  for active in (False,True):
   im=Image.new('RGB',(252,72),(9,9,9));d=ImageDraw.Draw(im);d.rounded_rectangle((1,1,250,70),radius=12,fill=(26,30,0) if active else (20,20,20),outline=Y if active else (68,68,68),width=2)
   d.text((16,36),GLYPHS[x['id']],font=ImageFont.truetype(MONO,22),fill=Y,anchor='lm');d.text((148,36),x['label'],font=ImageFont.truetype(MONO,19),fill=Y if active else (235,235,235),anchor='mm')
   im.save(OUT/'social'/(x['id']+('-hover' if active else '')+'.png'),optimize=True,pnginfo=meta())

def html_footer(c,asset):
 links='\n'.join(f'<a href="{escape(x["url"],quote=True)}"><span class="bb-glyph" aria-hidden="true">{escape(GLYPHS[x["id"]])}</span>{escape(x["label"])}</a>' for x in enabled_links(c))
 return f'''<footer class="bb-footer" aria-label="BareBones Projects footer">
<picture><source media="(prefers-reduced-motion: reduce)" srcset="{asset('FOOTER.png')}"><img src="{asset('FOOTER.gif')}" alt="{BRAND['brand']} | {BRAND['tagline']}" width="1200" height="240"></picture>
<nav aria-label="BareBones links">{links}</nav>
<a class="bb-legal" href="{escape(validate_url(c['legal']),quote=True)}">Legal</a>
<small>{BRAND['copyright']}</small>
</footer>'''

def data_asset(name):
 return 'data:image/'+('gif' if name.endswith('.gif') else 'png')+';base64,'+base64.b64encode((OUT/name).read_bytes()).decode()

def main():
 c=load_config();enabled_links(c);art()
 (ROOT/'FOOTER.md').write_text(markdown(c),encoding='utf-8');(ROOT/'FOOTER-STATIC.md').write_text(markdown(c,static=True),encoding='utf-8')
 for n in DOCS:
  (ROOT/'snippets'/f'{n}.md').write_text(f'![{BRAND["brand"]} — {n}](assets/banners/{n}.gif)\n\n# {n.replace("_"," ")}\n\n<!-- Your document content goes here. -->\n\n'+markdown(c),encoding='utf-8')
 (ROOT/'web/footer.html').write_text(html_footer(c,lambda n:'../assets/footers/'+n),encoding='utf-8')
 css=(ROOT/'web/footer.css').read_text()
 demo='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>BareBones Footer Demo</title><style>body{background:#161616;color:#ddd;margin:24px;font-family:system-ui}h1,p{text-align:center}'+css+'</style></head><body><h1>BAREBONES / FOOTER LAB</h1><p>Hover or tab to a link to preview the interaction.</p>'+html_footer(c,data_asset)+'</body></html>'
 (ROOT/'web/footer-demo.html').write_text(demo,encoding='utf-8')
if __name__=='__main__':main()
