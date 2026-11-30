#!/usr/bin/env python3
"""Gera a identidade visual do Gamer OS (wallpaper, logótipo, imagens do Plymouth).
Requer: python3-pil e fonts-dejavu-core. Os PNG gerados ficam no repositório."""
import math, os, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "live", "config", "includes.chroot", "usr", "share")
SG = os.path.join(RAIZ, "gameros"); SP = os.path.join(RAIZ, "plymouth", "themes", "gameros"); SB = os.path.join(RAIZ, "backgrounds", "gameros")
for d in (SG, SP, SB): os.makedirs(d, exist_ok=True)
FONTE = "/usr/share/fonts/truetype/dejavu/DejaVuSans-BoldOblique.ttf"
VERMELHO = (225, 6, 0); VERMELHO_CLARO = (255, 70, 50)

def raios(w, h, origem, n=34, seed=7, comprimento=1.6):
    rnd = random.Random(seed); cam = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(cam); ox, oy = origem
    for _ in range(n):
        ang = rnd.uniform(0, 2 * math.pi); larg = rnd.uniform(0.008, 0.05)
        comp = rnd.uniform(0.5, 1.0) * comprimento * max(w, h); alfa = int(rnd.uniform(35, 120))
        p1 = (ox + math.cos(ang - larg) * comp, oy + math.sin(ang - larg) * comp)
        p2 = (ox + math.cos(ang + larg) * comp, oy + math.sin(ang + larg) * comp)
        d.polygon([origem, p1, p2], fill=(*VERMELHO, alfa))
    return cam.filter(ImageFilter.GaussianBlur(1.2))

def brilho(w, h, centro, raio, cor, intensidade=0.55):
    pw, ph = w // 8, h // 8; peq = Image.new("RGBA", (pw, ph)); pp = peq.load(); cx, cy = centro
    for y in range(ph):
        for x in range(pw):
            a = max(0.0, 1 - math.hypot(x * 8 - cx, y * 8 - cy) / raio) ** 2 * intensidade
            pp[x, y] = (*cor, int(255 * a))
    return peq.resize((w, h), Image.BICUBIC)

def texto_logo(texto, tamanho):
    fonte = ImageFont.truetype(FONTE, tamanho); tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    esp = int(tamanho * 0.12); lg = [tmp.textlength(c, font=fonte) for c in texto]; total = int(sum(lg) + esp * (len(texto) - 1)); m = tamanho
    img = Image.new("RGBA", (total + 2 * m, int(tamanho * 1.4) + 2 * m), (0, 0, 0, 0)); d = ImageDraw.Draw(img); x = m
    for c, l in zip(texto, lg):
        d.text((x, m), c, font=fonte, fill=VERMELHO if c != " " else (0, 0, 0, 0)); x += l + esp
    glow = img.filter(ImageFilter.GaussianBlur(tamanho * 0.12)); base = Image.alpha_composite(Image.new("RGBA", img.size), glow)
    img = Image.alpha_composite(Image.alpha_composite(base, glow), img); d = ImageDraw.Draw(img); x = m
    for i, (c, l) in enumerate(zip(texto, lg)):
        if i < 5: d.text((x, m), c, font=fonte, fill=(245, 245, 245))
        x += l + esp
    return img.crop(img.getbbox())

def fundo(w, h, com_nome=True):
    img = Image.new("RGBA", (w, h), (4, 4, 6, 255)); c = (int(w * 0.5), int(h * 1.15))
    img = Image.alpha_composite(img, brilho(w, h, c, h * 1.1, (200, 0, 0), 0.45))
    img = Image.alpha_composite(img, raios(w, h, c))
    img = Image.alpha_composite(img, raios(w, h, c, n=14, seed=21, comprimento=1.9).filter(ImageFilter.GaussianBlur(10)))
    vig = Image.new("L", (w, h), 0); ImageDraw.Draw(vig).ellipse((-w * 0.25, -h * 0.35, w * 1.25, h * 1.3), fill=255)
    img = Image.composite(img, Image.new("RGBA", (w, h), (0, 0, 0, 255)), vig.filter(ImageFilter.GaussianBlur(h * 0.18)))
    if com_nome:
        lg = texto_logo("GAMER OS", int(h * 0.13)); img.alpha_composite(lg, ((w - lg.width) // 2, int(h * 0.30)))
    return img.convert("RGB")

fundo(1920, 1080).save(os.path.join(SB, "wallpaper.png"), optimize=True)
fundo(1920, 1080, False).save(os.path.join(SP, "background.png"), optimize=True)
lg = texto_logo("GAMER OS", 150); lg.save(os.path.join(SP, "logo.png")); lg.save(os.path.join(SG, "logo.png"))
BW, BH = 420, 8
t = Image.new("RGBA", (BW, BH)); ImageDraw.Draw(t).rounded_rectangle((0, 0, BW - 1, BH - 1), radius=4, fill=(60, 60, 64, 255)); t.save(os.path.join(SP, "bar-track.png"))
f = Image.new("RGBA", (BW, BH)); ImageDraw.Draw(f).rounded_rectangle((0, 0, BW - 1, BH - 1), radius=4, fill=VERMELHO_CLARO + (255,)); f.save(os.path.join(SP, "bar-fill.png"))
ic = Image.new("RGBA", (256, 256)); d = ImageDraw.Draw(ic)
d.rounded_rectangle((8, 8, 247, 247), radius=56, fill=(10, 10, 12, 255), outline=VERMELHO + (255,), width=6)
d.text((128, 128), "G", font=ImageFont.truetype(FONTE, 110), fill=(245, 245, 245), anchor="mm")
d.polygon([(150, 60), (120, 130), (145, 130), (118, 200), (190, 108), (160, 108), (180, 60)], fill=VERMELHO + (255,))
ic.save(os.path.join(SG, "icon.png")); print("Assets gerados")
