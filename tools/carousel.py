"""Génère un carrousel Running Towards (1080x1920) à partir d'un fichier JSON.

Usage : python3 carousel.py contenu.json dossier_sortie
Le JSON contient : {"slides": [ {...}, ... ]} avec 4 slides de contenu,
la slide finale (logo + appel à partager) est ajoutée automatiquement.
Champs d'une slide : label, title, body (lignes séparées par \n), source, hook.
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "fonts")
LOGO = os.path.join(HERE, "logo.png")

W, H = 1080, 1920
MARGIN = 96
CREAM = (243, 239, 231)
INK = (20, 20, 20)
TERRA = (181, 70, 42)
GREY = (110, 106, 100)


def font(name, size, weight):
    # Polices statiques (les polices variables décalent les accents)
    base = name.replace(".ttf", "")
    return ImageFont.truetype(os.path.join(FONTS, f"{base}-{weight}.ttf"), size)


def wrap(draw, text, fnt, width):
    lines = []
    for para in text.split("\n"):
        words, cur = [w for w in para.split(" ") if w], ""
        for w in words:
            test = (cur + " " + w).strip()
            if draw.textlength(test, font=fnt) <= width:
                cur = test
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
        lines.append("")  # espace entre paragraphes
    return lines[:-1]


def draw_block(draw, y, text, fnt, color, line_h, width=W - 2 * MARGIN, spacing=0):
    for line in wrap(draw, text, fnt, width):
        if line == "":
            y += int(line_h * 0.55)
            continue
        if spacing:
            x = MARGIN
            for ch in line:
                draw.text((x, y), ch, font=fnt, fill=color)
                x += draw.textlength(ch, font=fnt) + spacing
        else:
            draw.text((MARGIN, y), line, font=fnt, fill=color)
        y += line_h
    return y


def header(draw, idx, total):
    f = font("Montserrat.ttf", 26, "SemiBold")
    txt = "RUNNING TOWARDS"
    x = MARGIN
    for ch in txt:
        draw.text((x, 120), ch, font=f, fill=INK)
        x += draw.textlength(ch, font=f) + 6
    num = f"{idx:02d} / {total:02d}"
    draw.text((W - MARGIN - draw.textlength(num, font=f), 120), num, font=f, fill=GREY)


def content_slide(s, idx, total):
    im = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(im)
    header(d, idx, total)

    y = 470
    if s.get("label"):
        fl = font("Montserrat.ttf", 30, "SemiBold")
        y = draw_block(d, y, s["label"].upper(), fl, TERRA, 44, spacing=5)
        d.ellipse((MARGIN, y + 18, MARGIN + 18, y + 36), fill=TERRA)
        y += 80

    size = 140 if idx == 1 else 104
    ft = font("Cormorant.ttf", size, "Medium")
    y = draw_block(d, y, s["title"], ft, INK, int(size * 1.08))
    y += 50

    if s.get("body"):
        fb = font("Montserrat.ttf", 40, "Regular")
        y = draw_block(d, y, s["body"], fb, INK, 60)

    if s.get("source"):
        fs = font("Montserrat.ttf", 26, "Regular")
        draw_block(d, H - 420, "Source : " + s["source"], fs, GREY, 38)

    if s.get("hook"):
        d.line((MARGIN, H - 300, W - MARGIN, H - 300), fill=INK, width=2)
        fh = font("Montserrat.ttf", 38, "SemiBold")
        draw_block(d, H - 250, s["hook"], fh, TERRA, 52)
    return im


def final_slide(idx, total, cta):
    im = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(im)
    header(d, idx, total)
    logo = Image.open(LOGO).convert("RGBA")
    lw = 820
    logo = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS)
    im.paste(logo, ((W - lw) // 2, 470), logo)

    fsl = font("Montserrat.ttf", 30, "Medium")
    sl = "TO EACH THEIR OWN FINISH LINE"
    tw = sum(d.textlength(c, font=fsl) + 6 for c in sl) - 6
    x = (W - tw) / 2
    for c in sl:
        d.text((x, 1000), c, font=fsl, fill=INK)
        x += d.textlength(c, font=fsl) + 6

    fc = font("Cormorant.ttf", 72, "Medium")
    y = 1260
    for line in wrap(d, cta, fc, W - 2 * MARGIN):
        d.text(((W - d.textlength(line, font=fc)) / 2, y), line, font=fc, fill=INK)
        y += 84
    fh = font("Montserrat.ttf", 34, "SemiBold")
    h = "@runningtowards.co"
    d.text(((W - d.textlength(h, font=fh)) / 2, H - 250), h, font=fh, fill=TERRA)
    return im


def main(src, out):
    data = json.load(open(src, encoding="utf-8"))
    slides = data["slides"]
    total = len(slides) + 1
    os.makedirs(out, exist_ok=True)
    paths = []
    for i, s in enumerate(slides, 1):
        p = os.path.join(out, f"slide{i}.jpg")
        content_slide(s, i, total).save(p, quality=92)
        paths.append(p)
    cta = data.get("cta", "Envoie ce post à quelqu'un qui court vers son objectif")
    p = os.path.join(out, f"slide{total}.jpg")
    final_slide(total, total, cta).save(p, quality=92)
    paths.append(p)
    print("\n".join(paths))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
