"""Quadro da sala: serras em camadas, feito por conta."""
from PIL import Image, ImageDraw, ImageFilter
import math, random
r = random.Random(7); W, H = 1000, 1400; im = Image.new('RGB', (W, H), (226, 211, 184)); d = ImageDraw.Draw(im)
d.ellipse((560, 250, 830, 520), fill=(196, 92, 48))
for k, (y, c) in enumerate([(640, (178, 160, 122)), (770, (140, 138, 98)), (900, (96, 108, 74)), (1040, (150, 82, 48)), (1190, (58, 66, 48))]):
    p = [(x, y + 60 * math.sin(x / (150 + 30 * k) + k * 1.7) + 26 * math.sin(x / 57 + k * 2.3)) for x in range(0, W + 10, 10)]; d.polygon(p + [(W, H), (0, H)], fill=c)
n = Image.effect_noise((W, H), 22).filter(ImageFilter.GaussianBlur(.8)).convert('RGB'); im = Image.blend(im, n, .07).filter(ImageFilter.GaussianBlur(.7)); im.save('assets/arte.jpg', quality=92)
def folha_(nome, fundo, cor, cor2, seed):
    r = random.Random(seed); im = Image.new('RGB', (800, 1100), fundo); d = ImageDraw.Draw(im); d.ellipse((230, 150, 640, 560), fill=cor2)
    d.line([(400, 1010), (404, 700), (420, 300)], fill=cor, width=9)
    for k in range(7):
        y = 330 + k * 88; L = 210 - abs(k - 3) * 16
        for s in (-1, 1):
            x0 = 412; pts = [];
            for i in range(41): t = i / 40; w = 40 * math.sin(math.pi * t) ** .8; pts.append((x0 + s * L * t, y - 95 * t - w))
            for i in range(40, -1, -1): t = i / 40; w = 34 * math.sin(math.pi * t) ** .8; pts.append((x0 + s * L * t, y - 95 * t + w))
            d.polygon(pts, fill=cor); d.line([(x0, y), (x0 + s * L * .96, y - 91)], fill=fundo, width=3)
    n = Image.effect_noise(im.size, 22).filter(ImageFilter.GaussianBlur(.8)).convert('RGB'); Image.blend(im, n, .07).save(f'assets/{nome}.jpg', quality=92)
folha_('arte2', (228, 216, 192), (72, 88, 60), (204, 128, 82), 1); folha_('arte3', (190, 96, 58), (236, 222, 196), (146, 62, 36), 2)
