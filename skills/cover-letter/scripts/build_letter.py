#!/usr/bin/env python3
"""Render a clean one-page A4 cover letter (DOCX + PDF) from JSON.

Usage:
    python build_letter.py letter.json output/cover-letter

Expected JSON shape:
    {
      "name": "...",
      "contact": ["+91 ...", "email", "City", "linkedin.com/in/..."],
      "date": "7 December 2026",
      "recipient": ["Hiring Manager", "Company", "City"],
      "subject": "Application for <Role> (Job ID 123)",
      "greeting": "Dear Hiring Manager,",
      "paragraphs": ["...", "..."],
      "closing": "Regards,"
    }
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

try:
    from docx import Document
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Inches, Mm, Pt, RGBColor
except ImportError:
    subprocess.check_call(
        [sys.executable, "-m", "pip", "install", "python-docx", "-q", "--break-system-packages"]
    )
    from docx import Document
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Inches, Mm, Pt, RGBColor


FONT_FAMILY = "Calibri"
A4_WIDTH_MM = 210.0
A4_HEIGHT_MM = 297.0


def _append_paragraph(
    doc: Document,
    text: str,
    *,
    bold: bool = False,
    size_pt: float = 11.0,
    after_pt: float = 6.0,
) -> Any:
    p = doc.add_paragraph()
    fmt = p.paragraph_format
    fmt.space_before = Pt(0)
    fmt.space_after = Pt(after_pt)
    fmt.line_spacing = 1.1

    run = p.add_run(text)
    run.font.name = FONT_FAMILY
    r_pr = run._element.get_or_add_rPr()
    r_fonts = r_pr.find(qn("w:rFonts"))
    if r_fonts is None:
        r_fonts = OxmlElement("w:rFonts")
        r_pr.insert(0, r_fonts)
    r_fonts.set(qn("w:eastAsia"), FONT_FAMILY)
    run.font.size = Pt(size_pt)
    run.font.color.rgb = RGBColor(0, 0, 0)
    run.bold = bold
    return p


def _render_pdf_fallback(payload: dict[str, Any], pdf_path: Path) -> bool:
    """Render an A4 cover letter PDF via ReportLab when LibreOffice is unavailable."""
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.styles import ParagraphStyle
        from reportlab.lib.units import inch
        from reportlab.platypus import Paragraph, SimpleDocTemplate
    except ImportError:
        return False

    from xml.sax.saxutils import escape

    doc = SimpleDocTemplate(
        str(pdf_path),
        pagesize=A4,
        leftMargin=0.9 * inch,
        rightMargin=0.9 * inch,
        topMargin=0.8 * inch,
        bottomMargin=0.8 * inch,
    )

    name_style = ParagraphStyle(
        "LetterName",
        fontName="Helvetica-Bold",
        fontSize=15,
        leading=18,
        spaceAfter=2,
    )
    contact_style = ParagraphStyle(
        "LetterContact",
        fontName="Helvetica",
        fontSize=10,
        leading=13,
        spaceAfter=12,
    )
    body_style = ParagraphStyle(
        "LetterBody",
        fontName="Helvetica",
        fontSize=11,
        leading=13.5,
        spaceAfter=8,
    )
    tight_style = ParagraphStyle(
        "LetterTight",
        fontName="Helvetica",
        fontSize=11,
        leading=13.5,
        spaceAfter=1,
    )

    story: list[Any] = [Paragraph(escape(payload["name"]), name_style)]
    contact_line = " | ".join(str(item) for item in payload.get("contact", []) if item)
    if contact_line:
        story.append(Paragraph(escape(contact_line), contact_style))

    if payload.get("date"):
        story.append(Paragraph(escape(str(payload["date"])), body_style))

    recipients = payload.get("recipient", [])
    for idx, line in enumerate(recipients):
        style = body_style if idx == len(recipients) - 1 else tight_style
        story.append(Paragraph(escape(str(line)), style))

    if payload.get("subject"):
        story.append(Paragraph(f"<b>Subject: {escape(str(payload['subject']))}</b>", body_style))

    story.append(Paragraph(escape(payload.get("greeting", "Dear Hiring Manager,")), body_style))
    for para_text in payload.get("paragraphs", []):
        story.append(Paragraph(escape(str(para_text)), body_style))

    story.append(Paragraph(escape(payload.get("closing", "Regards,")), tight_style))
    story.append(Paragraph(escape(payload["name"]), tight_style))

    doc.build(story)
    return pdf_path.exists()


def build_letter(payload: dict[str, Any], out_base: str | os.PathLike[str]) -> tuple[Path, Path | None]:
    """Create `<out_base>.docx` and `<out_base>.pdf`."""
    base_path = Path(out_base).resolve()
    base_path.parent.mkdir(parents=True, exist_ok=True)

    doc = Document()
    section = doc.sections[0]
    section.page_width = Mm(A4_WIDTH_MM)
    section.page_height = Mm(A4_HEIGHT_MM)
    section.top_margin = section.bottom_margin = Inches(0.8)
    section.left_margin = section.right_margin = Inches(0.9)

    _append_paragraph(doc, payload["name"], bold=True, size_pt=15.0, after_pt=1.0)
    contact_line = " | ".join(str(item) for item in payload.get("contact", []) if item)
    _append_paragraph(doc, contact_line, size_pt=10.0, after_pt=12.0)

    if payload.get("date"):
        _append_paragraph(doc, str(payload["date"]), after_pt=10.0)

    recipients = payload.get("recipient", [])
    for idx, line in enumerate(recipients):
        after = 10.0 if idx == len(recipients) - 1 else 0.0
        _append_paragraph(doc, str(line), after_pt=after)

    if payload.get("subject"):
        _append_paragraph(doc, f"Subject: {payload['subject']}", bold=True, after_pt=10.0)

    _append_paragraph(doc, payload.get("greeting", "Dear Hiring Manager,"), after_pt=8.0)
    for para_text in payload.get("paragraphs", []):
        _append_paragraph(doc, str(para_text), after_pt=8.0)

    _append_paragraph(doc, payload.get("closing", "Regards,"), after_pt=2.0)
    _append_paragraph(doc, payload["name"], after_pt=0.0)

    docx_path = base_path.with_suffix(".docx")
    doc.save(str(docx_path))
    print(f"DOCX: {docx_path}")

    pdf_path = base_path.with_suffix(".pdf")
    office = shutil.which("soffice") or shutil.which("libreoffice")
    if office:
        subprocess.run(
            [
                office,
                "--headless",
                "--convert-to",
                "pdf",
                "--outdir",
                str(base_path.parent),
                str(docx_path),
            ],
            check=False,
            capture_output=True,
            timeout=120,
        )
        if pdf_path.exists():
            print(f"PDF: {pdf_path}")
            return docx_path, pdf_path

    if _render_pdf_fallback(payload, pdf_path):
        print(f"PDF: {pdf_path} (generated via ReportLab fallback)")
        return docx_path, pdf_path

    print("PDF: conversion unavailable (install LibreOffice or ReportLab)")
    return docx_path, None


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    if len(args) != 2:
        sys.exit(__doc__ or "Usage: python build_letter.py letter.json output/cover-letter")
    with open(args[0], encoding="utf-8") as handle:
        data = json.load(handle)
    build_letter(data, args[1])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
