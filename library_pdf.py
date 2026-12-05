"""Typeset self-contained CyberLord Academy books as polished offline PDFs."""

import os
from io import BytesIO

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (Image, PageBreak, Paragraph, SimpleDocTemplate,
                                Spacer, Table, TableStyle, HRFlowable)


def create_library_pdf(guide, project_dir=None):
    """Return an in-memory PDF containing the book's instruction and photographs."""
    root = project_dir or os.path.dirname(os.path.abspath(__file__))
    font_dir = os.path.join(root, "static", "fonts")
    font_regular = os.path.join(font_dir, "calibri.ttf")
    font_bold = os.path.join(font_dir, "calibrib.ttf")
    try:
        if os.path.isfile(font_regular) and os.path.isfile(font_bold):
            if "CyberLordText" not in pdfmetrics.getRegisteredFontNames():
                pdfmetrics.registerFont(TTFont("CyberLordText", font_regular))
                pdfmetrics.registerFont(TTFont("CyberLordText-Bold", font_bold))
            pdfmetrics.registerFontFamily("CyberLordText", normal="CyberLordText", bold="CyberLordText-Bold")
            regular, bold = "CyberLordText", "CyberLordText-Bold"
        else:
            regular, bold = "Times-Roman", "Times-Bold"
    except Exception:
        regular, bold = "Times-Roman", "Times-Bold"

    navy = colors.HexColor("#172b43")
    teal = colors.HexColor("#087f8c")
    muted = colors.HexColor("#586a7d")
    gold = colors.HexColor("#d5aa58")
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="BookBrand", fontName=bold, fontSize=9, leading=13,
                              textColor=teal, tracking=1.4, spaceAfter=10))
    styles.add(ParagraphStyle(name="BookTitle", fontName=bold, fontSize=25, leading=30,
                              textColor=navy, spaceAfter=11))
    styles.add(ParagraphStyle(name="BookDeck", fontName=regular, fontSize=11.3, leading=17,
                              textColor=muted, spaceAfter=13))
    styles.add(ParagraphStyle(name="BookChapter", fontName=bold, fontSize=18, leading=23,
                              textColor=navy, spaceBefore=4, spaceAfter=11, keepWithNext=True))
    styles.add(ParagraphStyle(name="BookSection", fontName=bold, fontSize=11.7, leading=15.5,
                              textColor=teal, spaceBefore=9, spaceAfter=4, keepWithNext=True))
    styles.add(ParagraphStyle(name="BookBody", fontName=regular, fontSize=10.2, leading=15.4,
                              textColor=navy, spaceAfter=9, allowWidows=0, allowOrphans=0))
    styles.add(ParagraphStyle(name="BookSmall", fontName=regular, fontSize=8.2, leading=11.5,
                              textColor=muted, spaceAfter=4))
    styles.add(ParagraphStyle(name="BookNote", fontName=regular, fontSize=9.5, leading=14,
                              textColor=navy, backColor=colors.HexColor("#eef5f6"),
                              borderColor=colors.HexColor("#c4dce0"), borderWidth=.6,
                              borderPadding=9, spaceBefore=6, spaceAfter=10))

    def text(value):
        return (str(value).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
                .replace("\n", "<br/><br/>"))

    def footer(canvas, doc):
        canvas.saveState()
        width, _ = A4
        if doc.page > 1:
            canvas.setStrokeColor(colors.HexColor("#dce4e9"))
            canvas.setLineWidth(.55)
            canvas.line(18*mm, 15*mm, width - 18*mm, 15*mm)
            canvas.setFillColor(muted)
            canvas.setFont(regular, 8)
            canvas.drawString(18*mm, 10*mm, "CYBERLORD  /  ACADEMY LIBRARY")
            canvas.drawRightString(width - 18*mm, 10*mm,
                                   "%s  ·  %d" % (guide["category"].upper(), doc.page))
        canvas.restoreState()

    stream = BytesIO()
    document = SimpleDocTemplate(stream, pagesize=A4, rightMargin=21*mm,
                                 leftMargin=21*mm, topMargin=18*mm, bottomMargin=23*mm,
                                 title=guide["title"], author="CyberLord Academy",
                                 subject=guide["category"], pageCompression=1)
    story = []
    cover = os.path.join(root, "static", "library", "photos", "security-analyst.jpg")
    if os.path.isfile(cover):
        from PIL import Image as PILImage
        with PILImage.open(cover) as photo:
            ratio = photo.height / photo.width
        story.extend([Spacer(1, 3*mm), Image(cover, width=168*mm, height=168*mm*ratio),
                      Spacer(1, 7*mm)])
    story.extend([
        Paragraph("CYBERLORD  /  ACADEMY LIBRARY", styles["BookBrand"]),
        Paragraph(text(guide["title"]), styles["BookTitle"]),
        Paragraph(text(guide["description"]), styles["BookDeck"]),
        HRFlowable(width="100%", thickness=2, color=gold, spaceAfter=12),
        Paragraph("A self-contained learning volume", styles["BookSection"]),
        Paragraph("<b>Level:</b> %s &nbsp;&nbsp; <b>Subject:</b> %s" %
                  (text(guide["level"]), text(guide["category"])), styles["BookBody"]),
        Paragraph("Original written instruction, organized into clear chapters for independent study. The material is contained in this book and does not send the reader to external websites.", styles["BookNote"]),
        PageBreak(), Paragraph("Contents", styles["BookChapter"]),
    ])

    chapter_entries = guide.get("chapter_data", [])
    if chapter_entries:
        toc_rows = [[Paragraph("<b>%02d</b>" % index, styles["BookSmall"]),
                     Paragraph(text(chapter["title"]), styles["BookBody"])]
                    for index, chapter in enumerate(chapter_entries, 1)]
        toc = Table(toc_rows, colWidths=[14*mm, 136*mm], hAlign="LEFT")
        toc.setStyle(TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LINEBELOW", (0, 0), (-1, -1), .35, colors.HexColor("#dce5ea")),
            ("LEFTPADDING", (0, 0), (-1, -1), 4),
            ("RIGHTPADDING", (0, 0), (-1, -1), 7),
            ("TOPPADDING", (0, 0), (-1, -1), 5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
            ("TEXTCOLOR", (0, 0), (0, -1), teal),
        ]))
        story.append(toc)
    story.extend([Spacer(1, 8), Paragraph("How to use this book", styles["BookSection"]),
                  Paragraph("Follow the chapters in sequence or use the contents to return to a subject. Key concepts at the end summarize the main ideas.", styles["BookBody"]), PageBreak()])

    # Keep chapters substantial and readable; long chapters flow naturally across pages.
    for index, chapter in enumerate(chapter_entries, 1):
        story.extend([Spacer(1, 6*mm), HRFlowable(width="100%", thickness=.6,
                                                  color=colors.HexColor("#dce5ea"), spaceAfter=6),
                      Paragraph("CHAPTER %02d" % index, styles["BookSmall"]),
                      Paragraph(text(chapter["title"]), styles["BookChapter"])])
        for heading, body in chapter.get("sections", []):
            story.extend([Paragraph(text(heading), styles["BookSection"]),
                          Paragraph(text(body), styles["BookBody"])])

    story.extend([PageBreak(), Paragraph("Key concepts", styles["BookChapter"]),
                  Paragraph("A concise recap of the central ideas developed throughout this volume.", styles["BookBody"])])
    for point in guide.get("checklist", []):
        story.append(Paragraph("•  " + text(point), styles["BookBody"]))
    story.extend([Spacer(1, 10), Paragraph("CYBERLORD ACADEMY  ·  CYBERSECURITY LIBRARY", styles["BookSmall"])])
    document.build(story, onFirstPage=footer, onLaterPages=footer)
    stream.seek(0)
    return stream
