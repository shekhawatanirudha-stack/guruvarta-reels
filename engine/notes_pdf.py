"""One-page A4 revision sheet PDF for Guruvarta notes reels.
Usage: python3 engine/notes_pdf.py <notes.json> <out.pdf>
notes.json keys: title, subject, exams, number, blocks[{head, color, rows:[[a, b], ...]} or {head, color, items:[...]}],
pyq{exam, q, steps[], answer}, tips[] (optional). Text may use <b>, <i>, <font color="#...">, <sub>, <super>."""
import json, os, sys
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, Spacer, KeepTogether

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FD = os.path.join(ROOT, "assets", "fonts")
pdfmetrics.registerFont(TTFont("DV", os.path.join(FD, "DejaVuSans.ttf")))
pdfmetrics.registerFont(TTFont("DVB", os.path.join(FD, "DejaVuSans-Bold.ttf")))
pdfmetrics.registerFont(TTFont("Kalam", os.path.join(FD, "kalam-latin-700-normal.ttf")))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily("DV", normal="DV", bold="DVB", italic="DV", boldItalic="DVB")
C = colors.HexColor
INK, RED, PAPER, MUT = "#1c2f7a", "#d0392f", "#fbf8f0", "#6b7280"


def S(name, **kw):
    b = dict(fontName="DV", fontSize=9.6, leading=12.8, textColor=C("#22262b"))
    b.update(kw); return ParagraphStyle(name, **b)


body, small = S("b"), S("s", fontSize=8, leading=10, textColor=C(MUT))


def P(t, st=body): return Paragraph(t, st)


def build(d, out):
    doc = SimpleDocTemplate(out, pagesize=A4, leftMargin=13 * mm, rightMargin=13 * mm, topMargin=11 * mm,
                            bottomMargin=13 * mm, title=d["title"], author="Dr. Anirudha Shekhawat (Guruvarta)")
    W = doc.width
    def bg(cv, _):
        cv.saveState(); cv.setFillColor(C(PAPER)); cv.rect(0, 0, A4[0], A4[1], fill=1, stroke=0)
        cv.setStrokeColor(C("#e7a0a0")); cv.setLineWidth(1); cv.line(9 * mm, 0, 9 * mm, A4[1])
        cv.setFont("DV", 7.5); cv.setFillColor(C(MUT))
        cv.drawCentredString(A4[0] / 2, 7 * mm, "Free notes by Dr. Anirudha Shekhawat  |  Instagram @guruvarta_classes  |  "
                             "a new one-page sheet every day")
        cv.restoreState()
    st = []
    head = Table([[P(f'<font name="Kalam" size="22" color="{RED}">{d["title"]}</font>', S("t", leading=26)),
                   P(f'<b>{d["subject"]}</b><br/>{d["exams"]}<br/><font color="{MUT}">Guruvarta notes #{d["number"]}</font>',
                     S("r", fontSize=9, leading=12, alignment=2))]], colWidths=[W * .7, W * .3])
    head.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LINEBELOW", (0, 0), (-1, 0), 2, C(RED)),
                              ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
    st += [head, Spacer(1, 6)]
    for b in d["blocks"]:
        col = b.get("color", INK)
        hd = Table([[P(f'<font name="DVB" size="9.5" color="#ffffff">{b["head"].upper()}</font>')]], colWidths=[W])
        hd.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), C(col)), ("TOPPADDING", (0, 0), (-1, -1), 3),
                                ("BOTTOMPADDING", (0, 0), (-1, -1), 3), ("LEFTPADDING", (0, 0), (-1, -1), 6)]))
        if "rows" in b:
            w0 = b.get("w0", .28)
            t = Table([[P(f"<b>{a}</b>"), P(c)] for a, c in b["rows"]], colWidths=[W * w0, W * (1 - w0)])
        else:
            t = Table([[P("&bull;&nbsp; " + it)] for it in b["items"]], colWidths=[W])
        t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), C("#ffffff")), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                               ("LINEBELOW", (0, 0), (-1, -1), .4, C("#e3e3e3")), ("BOX", (0, 0), (-1, -1), .8, C(col)),
                               ("TOPPADDING", (0, 0), (-1, -1), 2.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5)]))
        st += [KeepTogether([hd, t]), Spacer(1, 6)]
    q = d.get("pyq")
    if q:
        steps = "".join(f"<br/>{s}" for s in q["steps"])
        bx = Table([[P(f'<font name="DVB" color="{RED}">PYQ  {q["exam"]}</font><br/>{q["q"]}'
                       f'<br/><font color="{INK}"><b>Solution:</b></font>{steps}'
                       f'<br/><font name="DVB" color="#1f8a4c">Answer: {q["answer"]}</font>', S("q", leading=13.5))]],
                   colWidths=[W])
        bx.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), C("#fff8e1")), ("BOX", (0, 0), (-1, -1), 1.2, C("#e07a10")),
                                ("LEFTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 6),
                                ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
        st += [KeepTogether([bx]), Spacer(1, 6)]
    if d.get("tips"):
        st += [P("<b>How to use this sheet:</b> " + "  ".join(f"{i + 1}. {t}" for i, t in enumerate(d["tips"])), small)]
    doc.build(st, onFirstPage=bg, onLaterPages=bg)


if __name__ == "__main__":
    build(json.load(open(sys.argv[1])), sys.argv[2]); print("ok", sys.argv[2])
