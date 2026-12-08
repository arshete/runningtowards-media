"""Génère un carrousel Running Towards (1080x1920) à partir d'un fichier JSON.

Usage : python3 carousel.py contenu.json dossier_sortie
        python3 carousel.py contenu.json dossier_sortie --instagram
  --instagram : format 4:5 (1080x1350) pour Instagram, fichiers ig_slideN.jpg
Le JSON contient : {"slides": [ {...}, ... ]} avec 4 slides de contenu,
la slide finale (logo + appel à partager) est ajoutée automatiquement.
Champs d'une slide : label, title, body (lignes séparées par \n), source, hook.
"""
import json
import os
import re
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "fonts")
LOGO = os.path.join(HERE, "logo.png")

W, H = 1080, 1920
MARGIN = 96
# Positions verticales (TikTok 9:16 par défaut, Instagram 4:5 avec --instagram)
L = dict(header=120, top=470, title1=140, title=104, gap=50, body=40, body_lh=60,
         source=420, rule=300, hook=250, logo_w=820, slogan=1000, cta=1260, cta_size=72)
L_IG = dict(header=80, top=250, title1=118, title=92, gap=36, body=37, body_lh=54,
            source=250, rule=175, hook=135, logo_w=640, slogan=640, cta=820, cta_size=64)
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
    # Espaces insécables typographiques : jamais de « ? » ou « : » seul en début de ligne
    for a, b in ((" ?", "\u00a0?"), (" !", "\u00a0!"), (" :", "\u00a0:"), (" »", "\u00a0»"), ("« ", "«\u00a0")):
        text = text.replace(a, b)
    # Ne pas couper les nombres et leurs unités : « 16 500 m », « 2 h 54 », « 3 min 59 s »
    text = re.sub(r"(\d) (?=\d{3}\b)", "\\1\u00a0", text)
    text = re.sub(r"(\d) (?=(?:h|min|s|m|km|km/h|mm|ans|jours)\b|%)", "\\1\u00a0", text)
    text = re.sub(r"\b(h|min|s) (?=\d)", "\\1\u00a0", text)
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
        draw.text((x, L["header"]), ch, font=f, fill=INK)
        x += draw.textlength(ch, font=f) + 6
    num = f"{idx:02d} / {total:02d}"
    draw.text((W - MARGIN - draw.textlength(num, font=f), L["header"]), num, font=f, fill=GREY)


def content_slide(s, idx, total):
    im = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(im)
    header(d, idx, total)

    y = L["top"]
    if s.get("label"):
        fl = font("Montserrat.ttf", 30, "SemiBold")
        y = draw_block(d, y, s["label"].upper(), fl, TERRA, 44, spacing=5)
        d.ellipse((MARGIN, y + 18, MARGIN + 18, y + 36), fill=TERRA)
        y += 80

    size = L["title1"] if idx == 1 else L["title"]
    ft = font("Cormorant.ttf", size, "Medium")
    y = draw_block(d, y, s["title"], ft, INK, int(size * 1.08))
    y += L["gap"]

    if s.get("body"):
        fb = font("Montserrat.ttf", L["body"], "Regular")
        y = draw_block(d, y, s["body"], fb, INK, L["body_lh"])
        if y > H - L["source"] - 20:
            print(f"ATTENTION slide {idx} : le texte touche la source, raccourcir", file=sys.stderr)

    if s.get("source"):
        fs = font("Montserrat.ttf", 26, "Regular")
        draw_block(d, H - L["source"], "Source : " + s["source"], fs, GREY, 38)

    if s.get("hook"):
        d.line((MARGIN, H - L["rule"], W - MARGIN, H - L["rule"]), fill=INK, width=2)
        fh = font("Montserrat.ttf", 38, "SemiBold")
        draw_block(d, H - L["hook"], s["hook"], fh, TERRA, 52)
    return im


def final_slide(idx, total, cta):
    im = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(im)
    header(d, idx, total)
    logo = Image.open(LOGO).convert("RGBA")
    lw = L["logo_w"]
    logo = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS)
    im.paste(logo, ((W - lw) // 2, L["top"]), logo)

    fsl = font("Montserrat.ttf", 30, "Medium")
    sl = "TO EACH THEIR OWN FINISH LINE"
    tw = sum(d.textlength(c, font=fsl) + 6 for c in sl) - 6
    x = (W - tw) / 2
    for c in sl:
        d.text((x, L["slogan"]), c, font=fsl, fill=INK)
        x += d.textlength(c, font=fsl) + 6

    fc = font("Cormorant.ttf", L["cta_size"], "Medium")
    y = L["cta"]
    for line in wrap(d, cta, fc, W - 2 * MARGIN):
        d.text(((W - d.textlength(line, font=fc)) / 2, y), line, font=fc, fill=INK)
        y += int(L["cta_size"] * 1.17)
    fh = font("Montserrat.ttf", 34, "SemiBold")
    h = "@runningtowards.co"
    d.text(((W - d.textlength(h, font=fh)) / 2, H - L["hook"]), h, font=fh, fill=TERRA)
    return im


def main(src, out, prefix="slide"):
    data = json.load(open(src, encoding="utf-8"))
    slides = data["slides"]
    total = len(slides) + 1
    os.makedirs(out, exist_ok=True)
    paths = []
    for i, s in enumerate(slides, 1):
        p = os.path.join(out, f"{prefix}{i}.jpg")
        content_slide(s, i, total).save(p, quality=92)
        paths.append(p)
    cta = data.get("cta", "Envoie ce post à quelqu'un qui court vers son objectif")
    p = os.path.join(out, f"{prefix}{total}.jpg")
    final_slide(total, total, cta).save(p, quality=92)
    paths.append(p)
    print("\n".join(paths))


if __name__ == "__main__":
    if "--instagram" in sys.argv[3:]:
        H = 1350
        L = L_IG
        main(sys.argv[1], sys.argv[2], prefix="ig_slide")
    else:
        main(sys.argv[1], sys.argv[2])
