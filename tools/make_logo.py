#!/usr/bin/env python3
"""Gera a capa do mod (assets/logo.jpg 1280x720) sobre um print real do jogo."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
W, H = 1280, 720
src = Image.open('assets/prints/cidade_ui_ptbr.png').convert('RGB')
bg = src.crop((760, 95, 760 + 2000, 95 + 1125)).resize((W, H), Image.LANCZOS)
bg = ImageEnhance.Color(bg).enhance(1.15)
# escurece bordas e parte de baixo para o texto respirar
shade = Image.new('L', (W, H), 0); s = ImageDraw.Draw(shade)
for y in range(H):
    s.line([(0, y), (W, y)], fill=int(40 + 175 * max(0, (y - H*0.35)) / (H*0.65)))
vign = Image.new('L', (W, H), 0); v = ImageDraw.Draw(vign)
v.ellipse([-W*0.2, -H*0.3, W*1.2, H*1.3], fill=255)
vign = vign.filter(ImageFilter.GaussianBlur(120))
from PIL import ImageChops
shade = ImageChops.lighter(shade, ImageChops.invert(vign).point(lambda p: int(p*0.8)))
img = Image.composite(Image.new('RGB', (W, H), (8, 12, 20)), bg, shade)
d = ImageDraw.Draw(img)
SERIF_B = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
SERIF = '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'
SANS_B = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
GOLD = (233, 196, 112)
def center(text, y, font, fill, shadow=True):
    w = d.textbbox((0, 0), text, font=font)[2]
    x = (W - w) / 2
    if shadow:
        for dx, dy in ((3, 3), (2, 2)):
            d.text((x + dx, y + dy), text, font=font, fill=(0, 0, 0))
    d.text((x, y), text, font=font, fill=fill)
d.rectangle([22, 22, W-23, H-23], outline=GOLD, width=3)
center('ANNO 1800', 300, ImageFont.truetype(SERIF_B, 132), GOLD)
center('TRADUÇÃO COMPLETA EM PORTUGUÊS DO BRASIL', 470, ImageFont.truetype(SERIF, 38), (245, 240, 228))
d.rectangle([W/2-230, 535, W/2, 543], fill=(0, 156, 59))
d.rectangle([W/2, 535, W/2+230, 543], fill=(255, 223, 0))
center('JOGO BASE  •  TODAS AS DLCs  •  58.682 TEXTOS', 575, ImageFont.truetype(SANS_B, 28), (215, 222, 226))
# selo PT-BR
d.rounded_rectangle([W-210, 50, W-50, 120], radius=12, fill=(0, 120, 50), outline=GOLD, width=2)
f = ImageFont.truetype(SANS_B, 40); w = d.textbbox((0, 0), 'PT-BR', font=f)[2]
d.text((W-130-w/2, 62), 'PT-BR', font=f, fill=(255, 223, 0))
img.save('assets/logo.jpg', quality=93)
print('ok')
