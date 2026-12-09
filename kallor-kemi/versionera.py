# -*- coding: utf-8 -*-
"""Efterbearbetar kemi-häftena i hafte/ (idempotent, körs på färdiga PDF:er):
1. Tar bort den dubbla sidfoten ("spöktexten") på framsidan. Framsidan har både sidans egen
   sidfot och framsidans egen, så sidfoten och sidnumret fanns två gånger.
2. Stämplar versionen på framsidan (ruta) och längst ned på varje sida:
   "Version: Vanlig · elevhäfte · <datum>".
Kör: python3 kallor-kemi/versionera.py [datum]   (utan datum används dagens datum)
Körs efter att häftena byggts om, eftersom en ombyggnad ger nya PDF:er utan versionsstämpel."""
import glob, io, os, re, sys, datetime
from pypdf import PdfReader, PdfWriter
from pypdf.generic import DecodedStreamObject, NameObject
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

FONT = "/usr/share/fonts/truetype/crosextra/"
pdfmetrics.registerFont(TTFont("Carlito", FONT + "Carlito-Regular.ttf"))
pdfmetrics.registerFont(TTFont("Carlito-Bold", FONT + "Carlito-Bold.ttf"))

HAFTE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "hafte")
VERSION = {
    "vanlig": "Vanlig · elevhäfte",
    "vanlig-lararversion": "Vanlig · lärarversion",
    "lattlast": "Lättläst · elevhäfte",
    "lattlast-lararversion": "Lättläst · lärarversion",
    "fordjupning": "Fördjupning · elevhäfte",
    "fordjupning-lararversion": "Fördjupning · lärarversion",
    "pluggblad": "Pluggblad · elevversion",
    "lararhandledning": "Lärarhandledning",
}
GHOST = re.compile(rb"BT\n/F\d+ [\d.]+ Tf\n1 0 0 -1 [-\d.]+ 11(?:0[5-9]|1[0-5]) Tm\n.*?ET\n", re.S)
FOOTY = {"pluggblad": 17.0}  # pluggbladets egen sidfot ligger längst ned


def typ(fn):
    b = os.path.basename(fn)[:-4]
    for k in sorted(VERSION, key=len, reverse=True):  # längst först: "vanlig-lararversion" före "vanlig"
        if b.endswith("-" + k):
            return k
    return None


def ta_bort_spoke(pg):
    """Tar bort sidfotsblocken ovanför sidans nederkant på framsidan när framsidan också har en egen sidfot."""
    d = pg.get_contents().get_data()
    egen = re.search(rb"1 0 0 -1 [-\d.]+ 107[5-9] Tm", d)
    if not egen:
        return 0
    nd, n = GHOST.subn(b"", d)
    if n:
        s = DecodedStreamObject(); s.set_data(nd)
        pg[NameObject("/Contents")] = pg.pdf._add_object(s)
        pg.compress_content_streams()
    return n


def overlay(w, h, text, forsta, tp):
    buf = io.BytesIO()
    c = canvas.Canvas(buf, pagesize=(w, h))
    if forsta and tp not in ("pluggblad", "lararhandledning"):
        # ruta på framsidan, över sidfoten
        tw = pdfmetrics.stringWidth(text, "Carlito-Bold", 11)
        x, y = 68.0, 44.0
        c.setFillColorRGB(0.99, 0.93, 0.89); c.setStrokeColorRGB(0.66, 0.2, 0.16); c.setLineWidth(0.8)
        c.roundRect(x, y, tw + 20, 19, 5, fill=1, stroke=1)
        c.setFillColorRGB(0.48, 0.12, 0.12); c.setFont("Carlito-Bold", 11)
        c.drawString(x + 10, y + 5.6, text)
    else:
        c.setFillColorRGB(0.42, 0.38, 0.35); c.setFont("Carlito", 8)
        y = FOOTY.get(tp, 15.0)
        c.drawCentredString(w / 2, y, text)
    c.save(); buf.seek(0)
    return PdfReader(buf).pages[0]


def fixa(fn, datum):
    tp = typ(fn)
    if tp not in VERSION:
        return "hoppar över"
    r = PdfReader(fn)
    if "Version:" in (r.pages[0].extract_text() or ""):
        return "redan versionerad"
    w = PdfWriter(clone_from=r)
    text = f"Version: {VERSION[tp]} · {datum}"
    spoke = 0
    for i, pg in enumerate(w.pages):
        if i == 0:
            spoke = ta_bort_spoke(pg)
        pg.merge_page(overlay(float(pg.mediabox.width), float(pg.mediabox.height), text, i == 0, tp))
    tmp = fn + ".tmp"
    with open(tmp, "wb") as f:
        w.write(f)
    os.replace(tmp, fn)
    return f"{len(w.pages)} sidor, {spoke} spökblock borttagna"


if __name__ == "__main__":
    datum = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().isoformat()
    for fn in sorted(glob.glob(os.path.join(HAFTE, "kemi-*.pdf"))):
        print(os.path.basename(fn), "→", fixa(fn, datum))
