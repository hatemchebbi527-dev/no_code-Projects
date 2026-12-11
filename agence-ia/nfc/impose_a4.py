"""Met 2 chevalets A6 sur une feuille A4 paysage, avec fond perdu 3 mm et traits de coupe.

Usage : python3 impose_a4.py Climbo_chevalet_<client>.pdf Climbo_chevalet_<client>_stampa_A4.pdf "<Nom client>" [Climbo_chevalet_<client>_en.pdf]
Avec un 4e argument, la carte de droite est la version anglaise (stand double face IT / EN).
Le PDF A6 vient du rendu Chromium du fichier chevalet-<client>.html (fond crème, bandeau corail en bas).
"""
import io
import sys

from pypdf import PageObject, PdfReader, PdfWriter, Transformation
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas

src, out = sys.argv[1], sys.argv[2]
nom = sys.argv[3] if len(sys.argv) > 3 else "Chevalet"
src2 = sys.argv[4] if len(sys.argv) > 4 else src

W, H = 297 * mm, 210 * mm          # A4 paysage
TW, TH = 105 * mm, 148 * mm        # format fini A6
B, G, BAND = 3 * mm, 16 * mm, 4 * mm
CREAM = (0xFA / 255, 0xF8 / 255, 0xF4 / 255)
CORAL = (1, 0x57 / 255, 0x58 / 255)

x0, y0 = (W - (2 * TW + G)) / 2, (H - TH) / 2
xs = [x0, x0 + TW + G]

a6 = PdfReader(src).pages[0]
a6b = PdfReader(src2).pages[0]
# Chromium arrondit la page (148,17 mm) et ancre le contenu en haut : on aligne le haut du contenu sur la coupe.
dy = float(a6.mediabox.height) - TH

buf = io.BytesIO()
c = canvas.Canvas(buf, pagesize=(W, H))
for x in xs:
    c.setFillColorRGB(*CREAM)
    c.rect(x - B, y0 + TH, TW + 2 * B, B, stroke=0, fill=1)                 # haut
    c.rect(x - B, y0 + BAND, B, TH - BAND, stroke=0, fill=1)                # gauche
    c.rect(x + TW, y0 + BAND, B, TH - BAND, stroke=0, fill=1)               # droite
    c.setFillColorRGB(*CORAL)
    c.rect(x - B, y0 - B, TW + 2 * B, B + BAND, stroke=0, fill=1)           # bandeau + fond perdu
    c.setFillColorRGB(1, 1, 1)                                              # nettoie ce qui dépasse du fond perdu
    c.rect(x + TW + B, y0 - B - 2 * mm, 3 * mm, TH + 2 * B + 4 * mm, stroke=0, fill=1)
    c.rect(x - B - 2 * mm, y0 + TH + B, TW + 2 * B + 4 * mm, 3 * mm, stroke=0, fill=1)
    c.rect(x - B - 2 * mm, y0 - B - 3 * mm, TW + 2 * B + 4 * mm, 3 * mm, stroke=0, fill=1)
c.setStrokeColorRGB(0, 0, 0)
c.setLineWidth(0.25)
for i, x in enumerate(xs):
    for cx in (x, x + TW):
        c.line(cx, y0 - B - 6 * mm, cx, y0 - B - 1 * mm)
        c.line(cx, y0 + TH + B + 1 * mm, cx, y0 + TH + B + 6 * mm)
    for cy in (y0, y0 + TH):
        c.line(x - B - 1 * mm - (5 * mm if i == 0 else 3 * mm), cy, x - B - 1 * mm, cy)
        c.line(x + TW + B + 1 * mm, cy, x + TW + B + 1 * mm + (3 * mm if i == 0 else 5 * mm), cy)
c.setFont("Helvetica", 7)
c.setFillColorRGB(0.45, 0.45, 0.45)
c.drawString(x0 - B, H - 10 * mm,
             f"{nom} - chevalet A6 (105 x 148 mm) x2{' (IT + EN)' if src2 != src else ''} - stampare al 100% (dimensione reale), "
             "carta 250-300 g - tagliare sui segni")
c.save()

page = PageObject.create_blank_page(width=W, height=H)
for x, pg in zip(xs, (a6, a6b)):
    page.merge_transformed_page(pg, Transformation().translate(x, y0 - (float(pg.mediabox.height) - TH)))
page.merge_page(PdfReader(io.BytesIO(buf.getvalue())).pages[0])
w = PdfWriter()
w.add_page(page)
w.write(out)
print("ok", out)
