"""Build the package's banner, editable DOCX, and print-ready PDF from whitepaper.md."""
from __future__ import annotations

from html import escape
from pathlib import Path
import re

from PIL import Image, ImageDraw, ImageFont
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    Image as RLImage, ListFlowable, ListItem, PageBreak, Paragraph,
    Preformatted, SimpleDocTemplate, Spacer, Table, TableStyle,
)

ROOT = Path(__file__).resolve().parents[1]
GRAPHICS = ROOT / "graphics"
PAPER = ROOT / "whitepaper.md"


def make_graphic():
    GRAPHICS.mkdir(parents=True, exist_ok=True)
    width, height = 1800, 620
    bg = (10, 22, 39)
    image = Image.new("RGB", (width, height), bg)
    draw = ImageDraw.Draw(image)
    try:
        font = ImageFont.truetype("arial.ttf", 46)
        subfont = ImageFont.truetype("arial.ttf", 24)
        small = ImageFont.truetype("arial.ttf", 21)
    except OSError:
        font = subfont = small = ImageFont.load_default()
    draw.text((84, 60), "SHARP SPECTRAL BOUNDS", fill=(242, 247, 255), font=font)
    draw.text((87, 120), "Weighted-loop extremizer: complete core plus one fringe vertex",
              fill=(167, 190, 216), font=subfont)
    cx, cy, radius = 500, 375, 175
    points = []
    for i in range(6):
        angle = -math_pi_over_two() + 2 * 3.141592653589793 * i / 6
        points.append((cx + radius * __import__("math").cos(angle),
                       cy + radius * __import__("math").sin(angle)))
    fringe = (900, 375)
    # Core clique, with selected-fringe edges on three vertices.
    for i in range(6):
        for j in range(i + 1, 6):
            draw.line((points[i], points[j]), fill=(65, 100, 144), width=4)
    for i in (0, 1, 5):
        draw.line((points[i], fringe), fill=(50, 207, 219), width=5)
    # Diagonal weight-two loops are shown as compact halos around core vertices.
    for i, (x, y) in enumerate(points):
        x, y = int(x), int(y)
        draw.ellipse((x - 24, y - 24, x + 24, y + 24),
                     fill=(66, 113, 177), outline=(157, 198, 255), width=3)
        draw.arc((x - 39, y - 39, x + 39, y + 39), 205, 330,
                 fill=(255, 191, 105), width=4)
    fx, fy = map(int, fringe)
    draw.ellipse((fx - 27, fy - 27, fx + 27, fy + 27),
                 fill=(43, 179, 196), outline=(155, 247, 245), width=3)
    draw.text((1030, 270), "CORE", fill=(157, 198, 255), font=subfont)
    draw.text((1030, 307), "complete graph on r vertices", fill=(221, 230, 242), font=small)
    draw.text((1030, 360), "FRINGE", fill=(105, 232, 231), font=subfont)
    draw.text((1030, 397), "one vertex joined to t core vertices", fill=(221, 230, 242), font=small)
    draw.text((1030, 457), "orange halo: diagonal weight 2", fill=(255, 204, 128), font=small)
    draw.text((1030, 496), "cyan edge: selected product x_i x_j", fill=(105, 232, 231), font=small)
    image.save(GRAPHICS / "core_fringe.png", optimize=True)

    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1800" height="620" viewBox="0 0 1800 620">',
           '<rect width="1800" height="620" fill="#0a1627"/>',
           '<text x="84" y="105" fill="#f2f7ff" font-family="Arial" font-size="46">SHARP SPECTRAL BOUNDS</text>',
           '<text x="87" y="150" fill="#a7bed8" font-family="Arial" font-size="24">Weighted-loop extremizer: complete core plus one fringe vertex</text>']
    for i in range(6):
        for j in range(i + 1, 6):
            x1, y1 = points[i]
            x2, y2 = points[j]
            svg.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#416490" stroke-width="4"/>')
    for i in (0, 1, 5):
        x1, y1 = points[i]
        svg.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{fringe[0]}" y2="{fringe[1]}" stroke="#32cfdb" stroke-width="5"/>')
    for x, y in points:
        svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="24" fill="#4271b1" stroke="#9dc6ff" stroke-width="3"/>')
        svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="39" fill="none" stroke="#ffbf69" stroke-width="4" stroke-dasharray="55 190"/>')
    svg.extend([
        f'<circle cx="{fringe[0]}" cy="{fringe[1]}" r="27" fill="#2bb3c4" stroke="#9bf7f5" stroke-width="3"/>',
        '<text x="1030" y="300" fill="#9dc6ff" font-family="Arial" font-size="26">CORE</text>',
        '<text x="1030" y="337" fill="#dde6f2" font-family="Arial" font-size="21">complete graph on r vertices</text>',
        '<text x="1030" y="390" fill="#69e8e7" font-family="Arial" font-size="26">FRINGE</text>',
        '<text x="1030" y="427" fill="#dde6f2" font-family="Arial" font-size="21">one vertex joined to t core vertices</text>',
        '<text x="1030" y="487" fill="#ffcc80" font-family="Arial" font-size="21">orange halo: diagonal weight 2</text>',
        '<text x="1030" y="526" fill="#69e8e7" font-family="Arial" font-size="21">cyan edge: selected product x_i x_j</text>',
        '</svg>'
    ])
    (GRAPHICS / "core_fringe.svg").write_text("\n".join(svg) + "\n", encoding="utf-8")


def math_pi_over_two():
    return -3.141592653589793 / 2


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def add_page_number(paragraph):
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = paragraph.add_run()
    fld = OxmlElement("w:fldSimple")
    fld.set(qn("w:instr"), "PAGE")
    run._r.addnext(fld)


def markdown_plain(text):
    text = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r"\1", text)
    text = text.replace("**", "").replace("*", "")
    return text


def create_docx():
    lines = PAPER.read_text(encoding="utf-8").splitlines()
    doc = Document()
    sec = doc.sections[0]
    sec.top_margin = Inches(0.82)
    sec.bottom_margin = Inches(0.82)
    sec.left_margin = Inches(0.9)
    sec.right_margin = Inches(0.9)
    styles = doc.styles
    for name in ("Normal", "Title", "Subtitle", "Heading 1", "Heading 2", "Heading 3"):
        style = styles[name]
        style.font.name = "Times New Roman"
        style._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    styles["Normal"].font.size = Pt(11)
    styles["Normal"].paragraph_format.space_after = Pt(6)
    styles["Normal"].paragraph_format.line_spacing = 1.08
    styles["Title"].font.size = Pt(21)
    styles["Title"].font.bold = True
    styles["Title"].font.color.rgb = RGBColor(22, 48, 80)
    styles["Heading 1"].font.size = Pt(15)
    styles["Heading 1"].font.color.rgb = RGBColor(22, 48, 80)
    styles["Heading 2"].font.size = Pt(12.5)
    styles["Heading 2"].font.color.rgb = RGBColor(22, 75, 108)
    styles["Heading 3"].font.size = Pt(11.5)
    header = sec.header.paragraphs[0]
    header.text = "SHARP SPECTRAL BOUNDS FOR QUANTUM ENTANGLEMENT"
    header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    header.runs[0].font.name = "Times New Roman"
    header.runs[0].font.size = Pt(8)
    add_page_number(sec.footer.paragraphs[0])

    # Cover sheet.
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(26)
    p.add_run("RESEARCH PAPER").bold = True
    p.runs[0].font.color.rgb = RGBColor(29, 113, 143)
    title = doc.add_paragraph(style="Title")
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.add_run("Sharp Spectral Bounds for Quantum Entanglement")
    subtitle = doc.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sr = subtitle.add_run("A weighted-graph extremal theorem")
    sr.italic = True
    sr.font.size = Pt(15)
    imgp = doc.add_paragraph()
    imgp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    imgp.add_run().add_picture(str(GRAPHICS / "core_fringe.png"), width=Inches(6.45))
    for text in ("James Paul Jackson", "Version 1.0.0", "3 December 2026",
                 "Local research release, awaiting human review"):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run(text)
    doc.add_page_break()

    # Skip the markdown title/author lines; the cover carries this information.
    i = 0
    while i < len(lines) and not lines[i].startswith("### Abstract"):
        i += 1
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.startswith("### "):
            doc.add_heading(markdown_plain(line[4:]), level=1)
            i += 1
            continue
        if line.startswith("## "):
            doc.add_heading(markdown_plain(line[3:]), level=1)
            i += 1
            continue
        if line.startswith("# "):
            doc.add_heading(markdown_plain(line[2:]), level=1)
            i += 1
            continue
        if line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                row = [markdown_plain(cell.strip()) for cell in lines[i].strip().strip("|").split("|")]
                if row and all(re.fullmatch(r":?-{2,}:?", cell.replace(" ", "")) for cell in row):
                    i += 1
                    continue
                rows.append(row)
                i += 1
            if rows:
                table = doc.add_table(rows=1, cols=len(rows[0]))
                table.style = "Light Shading Accent 1"
                for j, value in enumerate(rows[0]):
                    table.rows[0].cells[j].text = value
                    set_cell_shading(table.rows[0].cells[j], "DCEAF3")
                for row in rows[1:]:
                    cells = table.add_row().cells
                    for j, value in enumerate(row):
                        cells[j].text = value
                for row in table.rows:
                    for cell in row.cells:
                        for p in cell.paragraphs:
                            p.paragraph_format.space_after = Pt(2)
                            for run in p.runs:
                                run.font.name = "Times New Roman"
                                run.font.size = Pt(8.5)
                doc.add_paragraph()
            continue
        if line.startswith("    "):
            block = []
            while i < len(lines) and lines[i].startswith("    "):
                block.append(lines[i][4:])
                i += 1
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.28)
            p.paragraph_format.right_indent = Inches(0.2)
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(7)
            run = p.add_run("\n".join(block))
            run.font.name = "Consolas"
            run.font.size = Pt(9)
            continue
        if line.startswith("- "):
            p = doc.add_paragraph(style="List Bullet")
            p.add_run(markdown_plain(line[2:]))
            i += 1
            continue
        if re.match(r"^\d+\.\s", line):
            p = doc.add_paragraph(style="List Number")
            p.add_run(markdown_plain(re.sub(r"^\d+\.\s", "", line)))
            i += 1
            continue
        para = [line.strip()]
        i += 1
        while i < len(lines) and lines[i].strip() and not lines[i].startswith(("#", "|", "    ", "- ")) and not re.match(r"^\d+\.\s", lines[i]):
            para.append(lines[i].strip())
            i += 1
        doc.add_paragraph(markdown_plain(" ".join(para)))
    doc.save(ROOT / "whitepaper.docx")


def reportlab_text(text):
    text = escape(markdown_plain(text), quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    return text


def create_pdf():
    lines = PAPER.read_text(encoding="utf-8").splitlines()
    doc = SimpleDocTemplate(
        str(ROOT / "whitepaper.pdf"), pagesize=letter,
        rightMargin=0.76 * inch, leftMargin=0.76 * inch,
        topMargin=0.70 * inch, bottomMargin=0.70 * inch,
        title="Sharp Spectral Bounds for Quantum Entanglement",
        author="James Paul Jackson",
    )
    base = getSampleStyleSheet()
    body = ParagraphStyle("Body", parent=base["BodyText"], fontName="Times-Roman",
                          fontSize=9.4, leading=12.1, spaceAfter=6)
    h1 = ParagraphStyle("H1", parent=base["Heading1"], fontName="Times-Bold",
                        fontSize=15, leading=18, textColor=colors.HexColor("#163050"),
                        spaceBefore=13, spaceAfter=6, keepWithNext=True)
    h2 = ParagraphStyle("H2", parent=base["Heading2"], fontName="Times-Bold",
                        fontSize=11.5, leading=14, textColor=colors.HexColor("#164b6c"),
                        spaceBefore=10, spaceAfter=5, keepWithNext=True)
    title_style = ParagraphStyle("CoverTitle", parent=base["Title"], fontName="Times-Bold",
                                 fontSize=25, leading=30, alignment=TA_CENTER,
                                 textColor=colors.HexColor("#163050"), spaceAfter=8)
    sub_style = ParagraphStyle("CoverSub", parent=body, fontName="Times-Italic",
                               fontSize=15, leading=19, alignment=TA_CENTER)
    cap_style = ParagraphStyle("Caption", parent=body, fontSize=8.5,
                               textColor=colors.HexColor("#53667c"))
    code_style = ParagraphStyle("Code", parent=body, fontName="Courier",
                                fontSize=8.2, leading=10.5, leftIndent=15,
                                rightIndent=10, backColor=colors.HexColor("#f2f5f8"),
                                borderPadding=5, spaceBefore=3, spaceAfter=8)

    story = [
        Spacer(1, 0.34 * inch),
        Paragraph("RESEARCH PAPER", ParagraphStyle("Label", parent=body, alignment=TA_CENTER,
                                                    textColor=colors.HexColor("#1d718f"),
                                                    fontName="Times-Bold", fontSize=10)),
        Spacer(1, 0.18 * inch),
        Paragraph("Sharp Spectral Bounds for Quantum Entanglement", title_style),
        Paragraph("A weighted-graph extremal theorem", sub_style),
        Spacer(1, 0.22 * inch),
        RLImage(str(GRAPHICS / "core_fringe.png"), width=6.9 * inch, height=2.38 * inch),
        Spacer(1, 0.25 * inch),
        Paragraph("James Paul Jackson", ParagraphStyle("Author", parent=body, alignment=TA_CENTER, fontSize=12)),
        Paragraph("Version 1.0.0", ParagraphStyle("Version", parent=body, alignment=TA_CENTER)),
        Paragraph("3 December 2026", ParagraphStyle("Date", parent=body, alignment=TA_CENTER)),
        Paragraph("Local research release, awaiting human review", ParagraphStyle("Status", parent=body, alignment=TA_CENTER)),
        PageBreak(),
    ]

    i = 0
    while i < len(lines) and not lines[i].startswith("### Abstract"):
        i += 1
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.startswith("### "):
            story.append(Paragraph(reportlab_text(line[4:]), h2))
            i += 1
            continue
        if line.startswith("## ") or line.startswith("# "):
            title = line[3:] if line.startswith("## ") else line[2:]
            story.append(Paragraph(reportlab_text(title), h1))
            i += 1
            continue
        if line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                row = [cell.strip() for cell in lines[i].strip().strip("|").split("|")]
                if row and all(re.fullmatch(r":?-{2,}:?", c.replace(" ", "")) for c in row):
                    i += 1
                    continue
                rows.append([Paragraph(reportlab_text(c), body) for c in row])
                i += 1
            if rows:
                widths = [6.95 * inch / len(rows[0])] * len(rows[0])
                table = Table(rows, colWidths=widths, repeatRows=1, hAlign="LEFT")
                table.setStyle(TableStyle([
                    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#dceaf3")),
                    ("TEXTCOLOR", (0, 0), (-1, 0), colors.HexColor("#163050")),
                    ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#aab8c6")),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("LEFTPADDING", (0, 0), (-1, -1), 4),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 4),
                    ("TOPPADDING", (0, 0), (-1, -1), 4),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
                ]))
                story.extend([table, Spacer(1, 6)])
            continue
        if line.startswith("    "):
            block = []
            while i < len(lines) and lines[i].startswith("    "):
                block.append(lines[i][4:])
                i += 1
            story.append(Preformatted("\n".join(block), code_style))
            continue
        if line.startswith("- "):
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append(ListItem(Paragraph(reportlab_text(lines[i][2:]), body), leftIndent=11))
                i += 1
            story.append(ListFlowable(items, bulletType="bullet", leftIndent=16, bulletFontName="Times-Roman"))
            continue
        if re.match(r"^\d+\.\s", line):
            items = []
            while i < len(lines) and re.match(r"^\d+\.\s", lines[i]):
                items.append(ListItem(Paragraph(reportlab_text(re.sub(r"^\d+\.\s", "", lines[i])), body), leftIndent=11))
                i += 1
            story.append(ListFlowable(items, bulletType="1", leftIndent=18))
            continue
        para = [line.strip()]
        i += 1
        while i < len(lines) and lines[i].strip() and not lines[i].startswith(("#", "|", "    ", "- ")) and not re.match(r"^\d+\.\s", lines[i]):
            para.append(lines[i].strip())
            i += 1
        story.append(Paragraph(reportlab_text(" ".join(para)), body))

    def page(canvas, document):
        canvas.saveState()
        if document.page > 1:
            canvas.setFont("Times-Roman", 8)
            canvas.setFillColor(colors.HexColor("#53667c"))
            canvas.drawString(0.76 * inch, 0.43 * inch, "Jackson | Quantum Spectral Bounds | v1.0.0")
            canvas.drawRightString(letter[0] - 0.76 * inch, 0.43 * inch, str(document.page - 1))
        canvas.restoreState()
    doc.build(story, onFirstPage=page, onLaterPages=page)


if __name__ == "__main__":
    make_graphic()
    create_docx()
    create_pdf()
    print("Built graphics/core_fringe.png, graphics/core_fringe.svg, whitepaper.docx, whitepaper.pdf")
