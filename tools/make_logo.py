#!/usr/bin/env python3
"""Gera a capa do mod (assets/logo.jpg 1280x720)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1280, 720
img = Image.new('RGB', (W, H))
d = ImageDraw.Draw(img)
for y in range(H):  # degradê azul-marinho -> verde escuro
    t = y / H
    d.line([(0, y), (W, y)], fill=(int(10 + 4*t), int(22 + 40*t), int(48 - 10*t)))
# brilho suave
glow = Image.new('L', (W, H), 0); g = ImageDraw.Draw(glow)
g.ellipse([W*0.15, H*0.05, W*0.85, H*0.95], fill=90)
glow = glow.filter(ImageFilter.GaussianBlur(160))
img = Image.composite(Image.new('RGB', (W, H), (40, 70, 90)), img, glow)
d = ImageDraw.Draw(img)
SERIF_B = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
SERIF = '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'
SANS = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
GOLD = (226, 186, 104)
def center(text, y, font, fill):
    w = d.textbbox((0, 0), text, font=font)[2]
    d.text(((W - w) / 2, y), text, font=font, fill=fill)
# moldura dourada
d.rectangle([28, 28, W-29, H-29], outline=GOLD, width=3)
d.rectangle([40, 40, W-41, H-41], outline=(140, 115, 66), width=1)
center('ANNO 1800', 120, ImageFont.truetype(SERIF_B, 150), GOLD)
center('Tradução completa', 320, ImageFont.truetype(SERIF, 64), (240, 236, 225))
center('Português do Brasil', 400, ImageFont.truetype(SERIF, 64), (240, 236, 225))
# faixa verde e amarela
d.rectangle([W/2-260, 505, W/2, 515], fill=(0, 156, 59))
d.rectangle([W/2, 505, W/2+260, 515], fill=(255, 223, 0))
center('Jogo base  •  Todas as DLCs  •  58.682 textos', 560, ImageFont.truetype(SANS, 34), (200, 210, 215))
img.save('assets/logo.jpg', quality=92)
print('ok')
