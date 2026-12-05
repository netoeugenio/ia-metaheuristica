"""Renderiza o relatório Markdown como PDF independente, com figuras embutidas."""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    HRFlowable, Image, KeepTogether, LongTable, PageBreak, Paragraph,
    SimpleDocTemplate, Spacer, TableStyle,
)


ROOT = Path(sys.argv[1]).resolve()
SOURCE = ROOT / "RELATORIO.md"
DEST = ROOT / "RELATORIO_novo.pdf"
FONT_DIR = Path("C:/Windows/Fonts")
pdfmetrics.registerFont(TTFont("Arial", str(FONT_DIR / "arial.ttf")))
pdfmetrics.registerFont(TTFont("Arial-Bold", str(FONT_DIR / "arialbd.ttf")))
pdfmetrics.registerFont(TTFont("Arial-Italic", str(FONT_DIR / "ariali.ttf")))
pdfmetrics.registerFontFamily("Arial", normal="Arial", bold="Arial-Bold", italic="Arial-Italic")

BLUE = colors.black
LIGHT = colors.HexColor("#F2F2F2")
GRAY = colors.black
PAGE_W, PAGE_H = A4
MARGIN_X = 45
WIDTH = PAGE_W - 2 * MARGIN_X

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name="TitleCustom", fontName="Arial-Bold", fontSize=19, leading=24,
    textColor=BLUE, spaceAfter=18, alignment=TA_LEFT,
))
styles.add(ParagraphStyle(
    name="Heading1Custom", fontName="Arial-Bold", fontSize=12.6, leading=17,
    textColor=BLUE, spaceBefore=15, spaceAfter=8, keepWithNext=True,
))
styles.add(ParagraphStyle(
    name="Heading2Custom", fontName="Arial-Bold", fontSize=10.4, leading=14,
    textColor=BLUE, spaceBefore=12, spaceAfter=7, keepWithNext=True,
))
styles.add(ParagraphStyle(
    name="BodyCustom", fontName="Arial", fontSize=9.3, leading=14,
    alignment=TA_JUSTIFY, spaceAfter=7,
))
styles.add(ParagraphStyle(
    name="BulletCustom", parent=styles["BodyCustom"], leftIndent=14,
    firstLineIndent=-10, alignment=TA_LEFT,
))
styles.add(ParagraphStyle(
    name="CaptionCustom", fontName="Arial", fontSize=8.5, leading=12,
    alignment=TA_CENTER, textColor=GRAY, spaceBefore=5, spaceAfter=12,
))
styles.add(ParagraphStyle(
    name="CellCustom", fontName="Arial", fontSize=6.7, leading=8.7,
    alignment=TA_LEFT,
))
styles.add(ParagraphStyle(
    name="CellHeadCustom", fontName="Arial-Bold", fontSize=6.7, leading=8.7,
    alignment=TA_LEFT, textColor=BLUE,
))


def inline(markdown: str) -> str:
    code_spans = []
    def protect(match):
        code_spans.append("<font color='#000000'>" + html.escape(match.group(1)) + "</font>")
        return f"@@CODE{len(code_spans)-1}@@"
    value = html.escape(re.sub(r"`([^`]+)`", protect, markdown.strip()))
    value = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", value)
    value = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<i>\1</i>", value)
    for index, span in enumerate(code_spans):
        value = value.replace(f"@@CODE{index}@@", span)
    return value


def header_footer(canvas, doc) -> None:
    canvas.saveState()
    if doc.page > 1:
        canvas.setFont("Arial", 8)
        canvas.setFillColor(GRAY)
        canvas.drawString(MARGIN_X, PAGE_H - 30, "Busca e otimização meta-heurística")
        canvas.setStrokeColor(colors.HexColor("#777777"))
        canvas.line(MARGIN_X, PAGE_H - 36, PAGE_W - MARGIN_X, PAGE_H - 36)
    canvas.setFont("Arial", 8)
    canvas.setFillColor(GRAY)
    canvas.drawCentredString(PAGE_W / 2, 27, f"Página {doc.page}")
    canvas.restoreState()


def make_table(lines: list[str]) -> LongTable:
    values = [[c.strip() for c in row.strip().strip("|").split("|")] for row in lines]
    values = [values[0], *values[2:]]  # linha Markdown de separação
    header_labels = {
        "usar_semente": "rota inicial",
        "elitismo": "Ne",
        "custo_medio": "custo médio",
        "melhor_custo": "melhor custo",
        "custo_final_populacao_medio": "população final média",
        "mediana_geracoes": "mediana da geração",
        "moda_geracoes": "moda da geração",
        "tempo_medio": "tempo médio",
        "valor_medio": "valor médio",
        "melhor_valor": "melhor valor",
        "avaliacoes_medias": "avaliações médias",
        "geracao_5pct_media": "geração a 5% média",
        "populacao": "população",
        "de_populacao": "de N",
        "para_populacao": "para N",
        "reducao_valor": "redução de valor",
        "reducao_relativa": "redução relativa",
        "avaliacoes_extras": "avaliações extras",
        "ganho_por_100mil_avaliacoes": "ganho / 100 mil avaliações",
        "segundos_extras": "segundos extras",
    }
    values[0] = [header_labels.get(cell, cell) for cell in values[0]]
    count = len(values[0])
    widths = [WIDTH / count] * count
    if count >= 5:
        widths[0] = min(95, WIDTH * .19)
        remaining = WIDTH - widths[0]
        widths[1:] = [remaining / (count - 1)] * (count - 1)
    data = [
        [Paragraph(inline(cell), styles["CellHeadCustom" if row == 0 else "CellCustom"])
         for cell in cells]
        for row, cells in enumerate(values)
    ]
    table = LongTable(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), LIGHT),
        ("GRID", (0, 0), (-1, -1), .25, colors.HexColor("#D7E0E7")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    return table


def build() -> None:
    lines = SOURCE.read_text(encoding="utf-8").splitlines()
    doc = SimpleDocTemplate(
        str(DEST), pagesize=A4, leftMargin=MARGIN_X, rightMargin=MARGIN_X,
        topMargin=48, bottomMargin=45, title="Busca e otimização meta-heurística",
        author="José Eugenio e Atila Silvio",
    )
    story = []
    i = 0
    while i < len(lines):
        raw = lines[i].strip()
        i += 1
        if not raw:
            continue
        if raw.startswith("| "):
            rows = [raw]
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(lines[i].strip())
                i += 1
            story.extend([make_table(rows), Spacer(1, 11)])
            continue
        match = re.fullmatch(r"!\[(.*?)\]\((.*?)\)", raw)
        if match:
            image_path = (ROOT / match.group(2)).resolve()
            if not image_path.is_file() or ROOT not in image_path.parents:
                raise FileNotFoundError(f"Figura ausente ou fora do projeto: {image_path}")
            chart = Image(str(image_path))
            scale = min(WIDTH / chart.imageWidth, 440 / chart.imageHeight, 1)
            chart.drawWidth = chart.imageWidth * scale
            chart.drawHeight = chart.imageHeight * scale
            chart.hAlign = "CENTER"
            caption = None
            while i < len(lines) and not lines[i].strip():
                i += 1
            if i < len(lines) and lines[i].strip().startswith("**Figura"):
                caption = Paragraph(inline(lines[i]), styles["CaptionCustom"])
                i += 1
            story.append(KeepTogether([chart, caption] if caption else [chart]))
            continue
        if raw.startswith("# "):
            story.append(Paragraph(inline(raw[2:]), styles["TitleCustom"]))
            story.append(HRFlowable(width="100%", thickness=1.3, color=BLUE, spaceAfter=13))
        elif raw.startswith("## "):
            if "Apêndice A" in raw:
                story.append(PageBreak())
            story.append(Paragraph(inline(raw[3:]), styles["Heading1Custom"]))
        elif raw.startswith("### "):
            story.append(Paragraph(inline(raw[4:]), styles["Heading2Custom"]))
        elif raw.startswith("- "):
            story.append(Paragraph("• " + inline(raw[2:]), styles["BulletCustom"]))
        else:
            story.append(Paragraph(inline(raw), styles["BodyCustom"]))
    doc.build(story, onFirstPage=header_footer, onLaterPages=header_footer)
    print(f"Gerado: {DEST} ({DEST.stat().st_size} bytes)")


if __name__ == "__main__":
    build()
