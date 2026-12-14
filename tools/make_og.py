"""Génère static/og.png (image affichée quand on partage le lien sur WhatsApp, Facebook, LinkedIn).
Usage : python tools/make_og.py   (nécessite Pillow : pip install pillow)"""
import glob, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1200, 630
ici = os.path.dirname(os.path.abspath(__file__))
sortie = os.path.join(ici, "..", "static", "og.png")

def police(taille, gras=True):
    for chemin in glob.glob("/usr/share/fonts/**/*.ttf", recursive=True) + glob.glob("C:/Windows/Fonts/*.ttf"):
        n = os.path.basename(chemin).lower()
        if ("bold" in n or "bd" in n) == gras and any(k in n for k in ("dejavusans", "arial", "segoeui", "liberationsans")):
            return ImageFont.truetype(chemin, taille)
    return ImageFont.load_default()

img = Image.new("RGB", (W, H))
px = img.load()
stops = [(0, (21, 12, 39)), (.45, (106, 44, 143)), (.75, (255, 94, 108)), (1, (255, 190, 100))]
for y in range(H):
    t = y / (H - 1)
    for (a, ca), (b, cb) in zip(stops, stops[1:]):
        if a <= t <= b:
            k = (t - a) / (b - a); col = tuple(int(ca[i] + (cb[i] - ca[i]) * k) for i in range(3)); break
    for x in range(W): px[x, y] = col
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(glow)
d.ellipse((760, 70, 1160, 470), fill=(255, 211, 110, 255)); glow = glow.filter(ImageFilter.GaussianBlur(8))
img.paste(glow, (0, 0), glow)
d = ImageDraw.Draw(img)
d.rectangle((0, 470, W, H), fill=(21, 12, 39))
for i, w in enumerate((520, 400, 280)): d.rounded_rectangle((640 - w // 2 + 260, 490 + i * 38, 640 + w // 2 + 260, 502 + i * 38), 6, fill=(255, 159, 90))
d.text((70, 130), "MWALI IDONGE Jacob", font=police(64), fill=(253, 241, 234))
d.text((70, 225), "Développeur Full Stack", font=police(46), fill=(255, 176, 103))
d.text((70, 290), "Web  •  Android  •  iOS", font=police(40, False), fill=(253, 241, 234))
d.text((70, 380), "Ingénieur civil en génie informatique", font=police(32, False), fill=(223, 205, 232))
d.text((70, 520), "Kinshasa, RD Congo   •   +243 813 417 315", font=police(30, False), fill=(253, 241, 234))
img.save(sortie)
print("OK ->", os.path.abspath(sortie))
