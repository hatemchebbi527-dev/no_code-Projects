#!/usr/bin/env python3
"""Carrousels Instagram AutomaIA : slides 1080x1350 (4:5) + PDF.

Usage : python3 gen_carosello.py natale|scheda|risposte
Même charte que gen_instagram_posts.py (bleu nuit, teal, Montserrat, Inter).
Montserrat : npm pack @fontsource/montserrat, puis extraire les .woff 600 et 700
dans FONT_DIR (variable d'environnement, sinon /tmp/fonts).
"""
import math
import os
import random
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

NAVY = (15, 42, 74)
NAVY_D = (10, 32, 56)
NAVY_L = (14, 58, 74)
TEAL = (22, 184, 166)
WHITE = (255, 255, 255)
GREY = (168, 187, 208)
LIGHT = (214, 224, 235)

FONT_DIR = os.environ.get("FONT_DIR", "/tmp/fonts")
MONT_B = f"{FONT_DIR}/montserrat-latin-700-normal.woff"
MONT_SB = f"{FONT_DIR}/montserrat-latin-600-normal.woff"
INTER_M = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
INTER_SB = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
BASE = "/home/user/no_code-Projects/agence-ia/contenuti"
W, H = 1080, 1350
PAD = 92


def font(path, size):
    return ImageFont.truetype(path, size)


def draw_mark(draw, cx, cy, R, ring, hands):
    bbox = [cx - R, cy - R, cx + R, cy + R]
    w = max(4, int(R / 5.2))
    end = 318
    draw.arc(bbox, start=22, end=end, fill=ring, width=w)
    hw = w * 1.35
    a = math.radians(end)
    at = a + (w * 2.3) / R

    def oc(ang, rad):
        return (cx + rad * math.cos(ang), cy + rad * math.sin(ang))

    draw.polygon([oc(at, R), oc(a, R - hw), oc(a, R + hw)], fill=ring)
    hwid = max(3, int(R / 9))
    draw.line([(cx, cy), (cx, cy - R * 0.58)], fill=hands, width=hwid)
    draw.line([(cx, cy), (cx + R * 0.44, cy + R * 0.19)], fill=hands, width=hwid)
    d = int(hwid * 1.5)
    draw.ellipse([cx - d, cy - d, cx + d, cy + d], fill=hands)


def spaced(draw, x, y, text, f, fill, extra):
    for ch in text:
        draw.text((x, y), ch, font=f, fill=fill)
        x += draw.textlength(ch, font=f) + extra
    return x


def spaced_w(draw, text, f, extra):
    return sum(draw.textlength(c, font=f) + extra for c in text) - extra


def background(variant):
    if variant == "teal":
        img = Image.new("RGB", (W, H), TEAL)
        glow = Image.new("L", (W, H), 0)
        ImageDraw.Draw(glow).ellipse([-W * 0.3, H * 0.55, W * 0.6, H * 1.4], fill=60)
        glow = glow.filter(ImageFilter.GaussianBlur(W // 7))
        return Image.composite(Image.new("RGB", (W, H), (16, 150, 140)), img, glow)
    small = Image.new("RGB", (40, 50))
    sp = small.load()
    for y in range(50):
        for x in range(40):
            t = max(0.0, min(1.0, ((1 - x / 39) * 0.55 + (y / 49) * 0.45)))
            sp[x, y] = tuple(int(NAVY_D[i] + (NAVY_L[i] - NAVY_D[i]) * t) for i in range(3))
    img = small.resize((W, H), Image.BICUBIC)
    glow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(glow).ellipse([-W * 0.3, H * 0.6, W * 0.55, H * 1.45], fill=70)
    glow = glow.filter(ImageFilter.GaussianBlur(W // 7))
    return Image.composite(Image.new("RGB", (W, H), (16, 92, 96)), img, glow)


def wrap(draw, text, f, maxw):
    words, lines, cur = text.split(" "), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=f) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_x(d, cx, cy, r, col):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=3)
    k = r * 0.42
    d.line([(cx - k, cy - k), (cx + k, cy + k)], fill=col, width=4)
    d.line([(cx - k, cy + k), (cx + k, cy - k)], fill=col, width=4)


def draw_arrow(d, x, y, length, col, width=4):
    d.line([(x, y), (x + length, y)], fill=col, width=width)
    d.polygon([(x + length + 4, y), (x + length - 12, y - 10), (x + length - 12, y + 10)], fill=col)


def draw_bookmark(d, x, y, w, h, col):
    d.polygon([(x, y), (x + w, y), (x + w, y + h), (x + w / 2, y + h * 0.72), (x, y + h)], fill=col)


def draw_star(d, cx, cy, r, fill=None, outline=None, width=3):
    pts = []
    for i in range(10):
        ang = math.radians(-90 + i * 36)
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    if fill:
        d.polygon(pts, fill=fill)
    else:
        d.line(pts + [pts[0]], fill=outline, width=width, joint="curve")


def rich_words(text):
    """Découpe en mots ; chaque mot = liste de (texte, accent). Les [crochets] sont en accent."""
    words, inside = [], False
    for w in text.split(" "):
        runs, cur = [], ""
        for ch in w:
            if ch == "[":
                if cur:
                    runs.append((cur, inside))
                cur, inside = ch, True
            elif ch == "]":
                runs.append((cur + ch, True))
                cur, inside = "", False
            else:
                cur += ch
        if cur:
            runs.append((cur, inside))
        words.append(runs)
    return words


def wrap_rich(draw, text, f, maxw):
    sp = draw.textlength(" ", font=f)
    lines, cur, curw = [], [], 0
    for runs in rich_words(text):
        ww = sum(draw.textlength(t, font=f) for t, _ in runs)
        add = ww if not cur else curw + sp + ww
        if cur and add > maxw:
            lines.append(cur)
            cur, curw = [runs], ww
        else:
            cur.append(runs)
            curw = add
    if cur:
        lines.append(cur)
    return lines


def render(n, slide, total, out):
    variant = slide.get("variant", "navy")
    img = background(variant)
    # Grand chiffre en filigrane (moments 1 à 4), sur un calque transparent
    if slide.get("big"):
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        fb = font(MONT_B, 620)
        txt = slide["big"]
        tw = ld.textlength(txt, font=fb)
        ld.text((W - PAD - tw + 40, H - 900), txt, font=fb, fill=(22, 184, 166, 20))
        img = Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB")
    d = ImageDraw.Draw(img, "RGBA")
    teal_bg = variant == "teal"
    fg = NAVY if teal_bg else WHITE
    accent = WHITE if teal_bg else TEAL
    body_c = (18, 60, 60) if teal_bg else LIGHT
    subc = (18, 60, 60) if teal_bg else GREY

    if not teal_bg:
        random.seed(n * 7)
        for _ in range(18):
            cx = random.randint(int(W * 0.72), W - 50)
            cy = random.randint(220, int(H * 0.26))
            r = random.choice([3, 4, 4])
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(22, 184, 166, random.randint(25, 70)))

    # Badge
    badge = slide["badge"]
    f_badge = font(MONT_SB, 25)
    ex = 2.2
    bw = spaced_w(d, badge, f_badge, ex)
    bh = 60
    badge_c = NAVY if teal_bg else TEAL
    badge_fill = (255, 255, 255, 60) if teal_bg else (22, 184, 166, 26)
    d.rounded_rectangle([PAD, 110, PAD + bw + 64, 110 + bh], radius=bh // 2,
                        fill=badge_fill, outline=badge_c, width=3)
    spaced(d, PAD + 32, 110 + 17, badge, f_badge, badge_c, ex)

    # Compteur
    f_cnt = font(MONT_SB, 26)
    cnt = f"{n}/{total}"
    d.text((W - PAD - d.textlength(cnt, font=f_cnt), 125), cnt, font=f_cnt, fill=subc)

    # Contenu : liste de blocs, mesurés puis centrés verticalement
    maxw = W - 2 * PAD
    blocks = []
    for b in slide["blocks"]:
        kind = b[0]
        if kind == "title":
            size = b[2]
            f = font(MONT_B, size)
            lh = int(size * 1.2)
            blocks.append((kind, b[1], f, lh * len(b[1]), lh))
        elif kind in ("p", "strong", "accent"):
            f = font(INTER_SB if kind != "p" else INTER_M, b[2] if len(b) > 2 else 38)
            lines = wrap(d, b[1], f, maxw - (b[3] if len(b) > 3 else 0))
            lh = int(f.size * 1.42)
            blocks.append((kind, lines, f, lh * len(lines), lh))
        elif kind == "quote":
            f = font(INTER_SB, 40)
            lines = wrap(d, b[1], f, maxw - 120)
            lh = int(40 * 1.45)
            blocks.append((kind, lines, f, lh * len(lines) + 96, lh))
        elif kind == "dont":
            f = font(INTER_M, 38)
            lines = wrap(d, b[1], f, maxw - 90)
            lh = int(38 * 1.42)
            blocks.append((kind, lines, f, lh * len(lines), lh))
        elif kind == "keyword":
            f = font(MONT_B, 96)
            blocks.append((kind, b[1], f, 170, 0))
        elif kind == "save":
            f = font(INTER_M, 36)
            lines = wrap(d, b[1], f, maxw - 70)
            lh = int(36 * 1.42)
            blocks.append((kind, lines, f, lh * len(lines), lh))
        elif kind == "swipe":
            f = font(MONT_SB, 32)
            blocks.append((kind, b[1], f, 44, 0))
        elif kind == "check":
            st, sb = b[4] if len(b) > 4 else (52, 41)
            ft = font(MONT_B, st)
            fb = font(INTER_M, sb)
            tl = wrap(d, b[2], ft, W - (PAD + 130) - 60)
            lines = wrap(d, b[3], fb, maxw - 130)
            lh = int(sb * 1.42)
            off = 74 + (len(tl) - 1) * int(st * 1.2) - (52 - st)
            blocks.append((kind, (b[1], tl, lines, ft, fb, off, int(st * 1.2)), None, off + lh * len(lines), lh))
        elif kind == "stars":
            blocks.append((kind, b[1], None, 64, 0))
        elif kind == "step":
            f = font(MONT_B, 46)
            blocks.append((kind, (b[1], b[2]), f, 84, 0))
        elif kind == "example":
            f = font(INTER_SB, 38)
            lines = wrap(d, b[2], f, maxw - 120)
            lh = int(38 * 1.45)
            blocks.append((kind, (b[1], lines), f, lh * len(lines) + 140, lh))
        elif kind == "reply":
            f = font(INTER_M, b[2] if len(b) > 2 else 40)
            lines = wrap_rich(d, b[1], f, maxw - 112)
            lh = int(f.size * 1.48)
            blocks.append((kind, lines, f, lh * len(lines) + 150, lh))
        elif kind == "score":
            fb = font(INTER_M, 40)
            lines = wrap(d, b[2], fb, maxw - 300)
            lh = int(40 * 1.42)
            blocks.append((kind, (b[1], lines, fb, b[3]), None, max(76, lh * len(lines)), lh))
        elif kind == "gap":
            blocks.append((kind, None, None, b[1], 0))

    total = sum(bl[3] for bl in blocks) + 34 * (len([b for b in blocks if b[0] != "gap"]) - 1)
    top, bottom = 230, H - 200
    y = top + max(0, (bottom - top - total) // 2)

    for kind, content, f, hgt, lh in blocks:
        if kind == "title":
            yy = y
            for segs in content:
                x = PAD
                for txt, k in segs:
                    d.text((x, yy), txt, font=f, fill=accent if k == "a" else fg)
                    x += d.textlength(txt, font=f)
                yy += lh
        elif kind in ("p", "strong", "accent"):
            col = {"p": body_c, "strong": fg, "accent": accent}[kind]
            for i, ln in enumerate(content):
                d.text((PAD, y + i * lh), ln, font=f, fill=col)
        elif kind == "quote":
            fill = (255, 255, 255, 70) if teal_bg else (255, 255, 255, 18)
            d.rounded_rectangle([PAD, y, W - PAD, y + hgt], radius=26, fill=fill)
            d.rounded_rectangle([PAD, y, PAD + 10, y + hgt], radius=5, fill=TEAL)
            for i, ln in enumerate(content):
                d.text((PAD + 56, y + 48 + i * lh), ln, font=f, fill=fg)
        elif kind == "dont":
            draw_x(d, PAD + 26, y + 26, 24, accent)
            for i, ln in enumerate(content):
                d.text((PAD + 80, y + i * lh), ln, font=f, fill=fg)
        elif kind == "keyword":
            tw = d.textlength(content, font=f)
            bx0, bx1 = PAD, PAD + tw + 120
            d.rounded_rectangle([bx0, y, bx1, y + 150], radius=34, fill=NAVY)
            d.text((bx0 + 60, y + 22), content, font=f, fill=WHITE)
        elif kind == "save":
            draw_bookmark(d, PAD + 4, y + 6, 30, 40, fg)
            for i, ln in enumerate(content):
                d.text((PAD + 62, y + i * lh), ln, font=f, fill=fg)
        elif kind == "check":
            num, tl, lines, ft, fb, off, tlh = content
            r = 42
            d.ellipse([PAD, y, PAD + 2 * r, y + 2 * r], fill=(22, 184, 166, 30), outline=accent, width=4)
            fn = font(MONT_B, 38)
            nw = d.textlength(num, font=fn)
            d.text((PAD + r - nw / 2, y + r - 25), num, font=fn, fill=accent)
            x0 = PAD + 2 * r + 46
            for i, tln in enumerate(tl):
                d.text((x0, y + 2 + i * tlh), tln, font=ft, fill=fg)
            for i, ln in enumerate(lines):
                d.text((x0, y + off + i * lh), ln, font=fb, fill=body_c)
        elif kind == "stars":
            r = 30
            for i in range(5):
                cx = PAD + r + i * (2 * r + 18)
                if i < content:
                    draw_star(d, cx, y + r + 2, r, fill=accent)
                else:
                    draw_star(d, cx, y + r + 2, r, outline=GREY, width=3)
        elif kind == "step":
            num, txt = content
            r = 38
            d.ellipse([PAD, y, PAD + 2 * r, y + 2 * r], fill=(22, 184, 166, 30), outline=accent, width=4)
            fn = font(MONT_B, 34)
            nw = d.textlength(num, font=fn)
            d.text((PAD + r - nw / 2, y + r - 22), num, font=fn, fill=accent)
            d.text((PAD + 2 * r + 40, y + r - 30), txt, font=f, fill=fg)
        elif kind == "example":
            label, lines = content
            d.rounded_rectangle([PAD, y, W - PAD, y + hgt], radius=26, fill=(255, 255, 255, 18),
                                outline=(255, 255, 255, 40), width=2)
            draw_x(d, PAD + 66, y + 66, 22, accent)
            fl = font(MONT_SB, 24)
            spaced(d, PAD + 106, y + 52, label, fl, GREY, 2.2)
            for i, ln in enumerate(lines):
                d.text((PAD + 56, y + 112 + i * lh), ln, font=f, fill=fg)
        elif kind == "reply":
            d.rounded_rectangle([PAD, y, W - PAD, y + hgt], radius=26, fill=(255, 255, 255, 20))
            d.rounded_rectangle([PAD, y, PAD + 10, y + hgt], radius=5, fill=TEAL)
            fl = font(MONT_SB, 24)
            draw_mark(d, PAD + 70, y + 62, 16, ring=accent, hands=fg)
            spaced(d, PAD + 102, y + 49, "RISPOSTA DEL TITOLARE", fl, GREY, 2.2)
            sp = d.textlength(" ", font=f)
            for i, line in enumerate(content):
                x = PAD + 56
                for runs in line:
                    for t, acc in runs:
                        d.text((x, y + 110 + i * lh), t, font=f, fill=accent if acc else fg)
                        x += d.textlength(t, font=f)
                    x += sp
        elif kind == "score":
            label, lines, fb, style = content
            fl = font(MONT_B, 32)
            pw, ph = 260, 76
            if style == "full":
                d.rounded_rectangle([PAD, y, PAD + pw, y + ph], radius=32, fill=TEAL)
                lc = NAVY
            elif style == "outline":
                d.rounded_rectangle([PAD, y, PAD + pw, y + ph], radius=32, outline=TEAL, width=3)
                lc = TEAL
            else:
                d.rounded_rectangle([PAD, y, PAD + pw, y + ph], radius=32, outline=GREY, width=3)
                lc = GREY
            lw = d.textlength(label, font=fl)
            d.text((PAD + (pw - lw) / 2, y + 19), label, font=fl, fill=lc)
            ty = y + (ph - lh * len(lines)) / 2 + 4 if len(lines) == 1 else y + 4
            for i, ln in enumerate(lines):
                d.text((PAD + pw + 40, ty + i * lh), ln, font=fb, fill=fg)
        elif kind == "swipe":
            d.text((PAD, y), content, font=f, fill=accent)
            draw_arrow(d, PAD + d.textlength(content, font=f) + 20, y + 22, 60, accent)
        y += hgt + (0 if kind == "gap" else 34)

    # Pied de page (identique aux posts existants)
    f_word = font(MONT_B, 34)
    wa, wb = "Automa", "IA"
    wwa = d.textlength(wa, font=f_word)
    icon_r, gap = 19, 13
    d.text((PAD + icon_r * 2 + gap, H - 128), wa, font=f_word, fill=fg)
    d.text((PAD + icon_r * 2 + gap + wwa, H - 128), wb, font=f_word, fill=accent)
    draw_mark(d, PAD + icon_r, H - 110, icon_r, ring=accent, hands=fg)
    f_url = font(MONT_SB, 25)
    u = "automa-ia.net"
    d.text((W - PAD - d.textlength(u, font=f_url), H - 122), u, font=f_url, fill=subc)

    p = f"{out}/{n:02d}.jpg"
    img.save(p, "JPEG", quality=94, optimize=True)
    print("saved", p)
    return img


NATALE = [
    {"badge": "RISTORANTI · DICEMBRE", "blocks": [
        ("title", [[("A dicembre si siedono", "n")], [("a tavola tanti", "n")],
                   [("clienti nuovi.", "n")]], 70),
        ("gap", 10),
        ("title", [[("Quanti Le lasceranno", "a")], [("una recensione?", "a")]], 70),
        ("gap", 40),
        ("p", "4 momenti per chiederla, e 1 errore da evitare."),
        ("swipe", "Scorra"),
    ]},
    {"badge": "PERCHÉ ORA", "blocks": [
        ("title", [[("Perché dicembre", "n")], [("conta.", "a")]], 74),
        ("gap", 16),
        ("p", "Cene aziendali, pranzi di famiglia, amici tornati per le feste."),
        ("p", "Il cliente soddisfatto raramente pensa a lasciare una recensione."),
        ("strong", "Eppure a gennaio, chi cerca dove mangiare leggerà proprio quelle."),
    ]},
    {"badge": "MOMENTO 1 DI 4", "big": "1", "blocks": [
        ("title", [[("Il ", "n"), ("conto.", "a")]], 84),
        ("gap", 10),
        ("p", "È il momento migliore: il cliente è ancora seduto, e contento."),
        ("p", "Un QR sul piattino del conto, con una frase semplice:"),
        ("quote", "« Grazie per la serata. Ci racconta com'è andata su Google? »"),
    ]},
    {"badge": "MOMENTO 2 DI 4", "big": "2", "blocks": [
        ("title", [[("Il cartoncino", "n")], [("sul tavolo.", "a")]], 80),
        ("gap", 10),
        ("p", "Discreto, accanto al menu o al centrotavola."),
        ("p", "Lo stesso QR, la stessa frase."),
        ("strong", "Chi aspetta il dolce lo nota."),
    ]},
    {"badge": "MOMENTO 3 DI 4", "big": "3", "blocks": [
        ("title", [[("Un messaggio", "n")], [("il giorno dopo.", "a")]], 80),
        ("gap", 10),
        ("p", "A chi ha prenotato e ha accettato di essere ricontattato."),
        ("p", "Un solo messaggio, cortese, con il link diretto alla recensione."),
        ("strong", "Mai insistere."),
    ]},
    {"badge": "MOMENTO 4 DI 4", "big": "4", "blocks": [
        ("title", [[("Rispondere a ogni", "n")], [("recensione", "n")],
                   [("delle feste.", "a")]], 76),
        ("gap", 10),
        ("p", "Entro 48 ore, anche a quelle negative."),
        ("p", "Chi legge a gennaio non vede solo la recensione."),
        ("accent", "Vede se qualcuno risponde.", 42),
    ]},
    {"badge": "ATTENZIONE", "blocks": [
        ("title", [[("Da ", "n"), ("non", "a"), (" fare.", "n")]], 84),
        ("gap", 10),
        ("dont", "Uno sconto, un dolce o un amaro in cambio di una recensione."),
        ("dont", "Chiedere la recensione solo ai clienti contenti."),
        ("gap", 6),
        ("p", "Google lo vieta, e quelle recensioni possono essere rimosse."),
        ("accent", "Stesso invito per tutti.", 42),
    ]},
    {"badge": "TESTI PRONTI · GRATIS", "variant": "teal", "blocks": [
        ("title", [[("Vuole i testi", "n")], [("pronti da copiare?", "n")]], 72),
        ("strong", "Il cartoncino e il messaggio.", 40),
        ("gap", 10),
        ("p", "Scriva nei commenti:", 38),
        ("keyword", "NATALE"),
        ("p", "e glieli mando in privato.", 38),
        ("gap", 20),
        ("save", "Salvi il post per rileggerlo prima delle feste."),
    ]},
]

SCHEDA = [
    {"badge": "HOTEL E RISTORANTI · CHECKLIST", "blocks": [
        ("title", [[("La Sua scheda Google", "n")], [("è pronta per la", "n")],
                   [("stagione 2027?", "a")]], 72),
        ("gap", 20),
        ("p", "10 controlli. Bastano 10 minuti, con il telefono in mano.", 40),
        ("swipe", "Scorra"),
    ]},
    {"badge": "CONTROLLI 1 E 2 DI 10", "blocks": [
        ("check", "1", "Nome e categoria", "Il nome vero del locale, senza parole aggiunte. E la categoria giusta: «\u00a0Hotel\u00a0», «\u00a0Ristorante\u00a0di\u00a0pesce\u00a0», «\u00a0Pizzeria\u00a0»."),
        ("gap", 56),
        ("check", "2", "Orari", "Aggiornati, con gli orari speciali delle feste e la chiusura di stagione."),
    ]},
    {"badge": "CONTROLLI 3 E 4 DI 10", "blocks": [
        ("check", "3", "Foto", "Recenti, scattate nell'ultimo anno: facciata, camere o sala, piatti, vista."),
        ("gap", 56),
        ("check", "4", "Descrizione", "Dove si trova, cosa La distingue, per chi è pensato il locale. Niente frasi fatte."),
    ]},
    {"badge": "CONTROLLI 5 E 6 DI 10", "blocks": [
        ("check", "5", "Servizi", "Parcheggio, animali ammessi, colazione, terrazza, accessibilità. Molti ospiti cercano proprio questi dettagli."),
        ("gap", 56),
        ("check", "6", "Telefono e link", "Un numero che risponde, e il link al Suo sito o alla prenotazione diretta."),
    ]},
    {"badge": "CONTROLLI 7 E 8 DI 10", "blocks": [
        ("check", "7", "Recensioni recenti", "Ne arrivano ogni mese? Chi sceglie guarda soprattutto quelle recenti."),
        ("gap", 56),
        ("check", "8", "Risposte", "Una risposta a ogni recensione, anche alle vecchie rimaste senza risposta."),
    ]},
    {"badge": "CONTROLLI 9 E 10 DI 10", "blocks": [
        ("check", "9", "Aggiornamenti", "Una novità recente: un'offerta, un evento, il menu delle feste. Mostra che il locale è vivo."),
        ("gap", 56),
        ("check", "10", "Stesse informazioni ovunque", "Stesso nome, indirizzo e telefono su Google, Booking, TripAdvisor e sul sito."),
    ]},
    {"badge": "IL RISULTATO", "blocks": [
        ("title", [[("Quanti controlli", "n")], [("ha superato?", "a")]], 76),
        ("gap", 20),
        ("score", "9 o 10", "La Sua scheda lavora per Lei.", "full"),
        ("score", "da 6 a 8", "Qualche ritocco, prima di marzo.", "outline"),
        ("score", "meno di 6", "Chi La cerca oggi trova una scheda incompleta.", "grey"),
    ]},
    {"badge": "REPORT GRATUITO", "variant": "teal", "blocks": [
        ("title", [[("Preferisce che", "n")], [("il controllo", "n")], [("lo faccia io?", "n")]], 72),
        ("gap", 10),
        ("p", "Scriva nei commenti:", 38),
        ("keyword", "CONTROLLO"),
        ("strong", "Le mando il report di visibilità gratuito della Sua scheda.", 38),
        ("gap", 20),
        ("save", "Salvi il post per fare il controllo con calma."),
    ]},
]

RISPOSTE = [
    {"badge": "RISPONDERE ALLE RECENSIONI", "blocks": [
        ("stars", 1),
        ("gap", 6),
        ("title", [[("Recensione a 1 stella?", "n")], [("3 risposte pronte", "a")],
                   [("da copiare.", "a")]], 72),
        ("gap", 16),
        ("p", "E l'errore che peggiora tutto.", 40),
        ("swipe", "Scorra"),
    ]},
    {"badge": "L'ERRORE", "blocks": [
        ("title", [[("L'errore che", "n")], [("peggiora tutto:", "n")],
                   [("rispondere sulla", "a")], [("difensiva.", "a")]], 68),
        ("gap", 6),
        ("example", "ESEMPIO DA EVITARE", "« Strano, nessun altro si è mai lamentato. Forse è arrivato all'ora di punta senza prenotare. »"),
        ("p", "Chi legge non vede un titolare che si difende."),
        ("strong", "Vede un titolare che dà la colpa al cliente."),
    ]},
    {"badge": "I 4 PASSI, IN BREVE", "blocks": [
        ("title", [[("I 4 passi,", "n")], [("in breve.", "a")]], 76),
        ("gap", 16),
        ("step", "1", "Non risponda a caldo."),
        ("step", "2", "Ringrazi e riconosca."),
        ("step", "3", "Spieghi, senza giustificarsi."),
        ("step", "4", "Lasci la porta aperta."),
        ("gap", 10),
        ("p", "Le 3 risposte che seguono li applicano\u00a0tutti\u00a0e\u00a0quattro."),
    ]},
    {"badge": "RISPOSTA 1 DI 3 · RISTORANTE", "blocks": [
        ("title", [[("Servizio ", "n"), ("lento.", "a")]], 80),
        ("gap", 10),
        ("reply", "Gentile [Nome], grazie per averci scritto. Ha ragione: l'attesa è stata troppo lunga, e ci dispiace. Quella sera [il motivo, in una frase], e abbiamo già [cosa è cambiato]. Ci farebbe piacere riaverLa a cena: ci scriva a [contatto]."),
    ]},
    {"badge": "RISPOSTA 2 DI 3 · HOTEL", "blocks": [
        ("title", [[("Camera ", "n"), ("non pulita.", "a")]], 80),
        ("gap", 10),
        ("reply", "Gentile [Nome], grazie per la segnalazione. Trovare la camera non in ordine non è l'accoglienza che vogliamo offrire, e ci scusiamo. Abbiamo condiviso la Sua recensione con il personale e rafforzato i controlli prima di ogni arrivo. Se tornerà a trovarci, ci contatti direttamente a [contatto]."),
    ]},
    {"badge": "RISPOSTA 3 DI 3 · HOTEL E RISTORANTE", "blocks": [
        ("title", [[("Il ", "n"), ("prezzo.", "a")]], 80),
        ("gap", 10),
        ("reply", "Gentile [Nome], grazie per il Suo parere. Ci dispiace che il prezzo Le sia sembrato alto per l'esperienza vissuta. Il nostro prezzo tiene conto di [ingredienti locali, posizione, servizi inclusi], ma il valore si misura anche nell'accoglienza. Ci scriva a [contatto]: vorremmo capire cosa non L'ha convinta."),
    ]},
    {"badge": "PRIMA DI PUBBLICARE", "blocks": [
        ("title", [[("Prima di pubblicare,", "n")], [("3 controlli.", "a")]], 64),
        ("gap", 10),
        ("check", "1", "Un dettaglio vero.", "Il piatto, la camera, la sera. Una risposta identica per tutti si riconosce subito.", (44, 36)),
        ("gap", 10),
        ("check", "2", "Nessun dato del soggiorno.", "Niente numero di camera, date o importo del conto: la risposta è pubblica.", (44, 36)),
        ("gap", 10),
        ("check", "3", "Nessuno sconto in cambio di una modifica.", "Google vieta le recensioni legate\u00a0a\u00a0un\u00a0incentivo.", (44, 36)),
    ]},
    {"badge": "RISPOSTE PRONTE · GRATIS", "variant": "teal", "blocks": [
        ("title", [[("Vuole le 3 risposte", "n")], [("in testo, da copiare", "n")],
                   [("e incollare?", "n")]], 66),
        ("gap", 10),
        ("p", "Scriva nei commenti:", 38),
        ("keyword", "RISPOSTA"),
        ("strong", "Gliele mando in privato.", 40),
        ("gap", 20),
        ("save", "Salvi il post per la prossima recensione difficile."),
    ]},
]

CAROUSELS = {
    "natale": ("carosello-03-natale", NATALE),
    "scheda": ("carosello-01-scheda-google", SCHEDA),
    "risposte": ("carosello-02-risposte", RISPOSTE),
}

if __name__ == "__main__":
    name = sys.argv[1] if len(sys.argv) > 1 else "scheda"
    folder, slides = CAROUSELS[name]
    out = os.environ.get("OUT_DIR", f"{BASE}/{folder}")
    os.makedirs(out, exist_ok=True)
    imgs = [render(i + 1, s, len(slides), out) for i, s in enumerate(slides)]
    imgs[0].save(f"{out}/{folder}.pdf", save_all=True, append_images=imgs[1:], resolution=150)
    print("pdf", f"{out}/{folder}.pdf")
    n = len(imgs)
    cols = 4
    rows = (n + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 276, rows * 342), (255, 255, 255))
    for i, im in enumerate(imgs):
        sheet.paste(im.resize((264, 330), Image.LANCZOS), ((i % cols) * 276 + 6, (i // cols) * 342 + 6))
    sheet.save(os.environ.get("SHEET", "/tmp/planche.jpg"), "JPEG", quality=92)
