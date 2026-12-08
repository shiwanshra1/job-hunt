#!/usr/bin/env python3
"""Render an ATS-compatible single-column A4 resume (DOCX + PDF) from JSON.

Usage:
    python build_resume.py content.json output/First_Last_Company_Role
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

try:
    from docx import Document
    from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Inches, Mm, Pt, RGBColor
except ImportError:
    subprocess.check_call(
        [sys.executable, "-m", "pip", "install", "python-docx", "-q", "--break-system-packages"]
    )
    from docx import Document
    from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Inches, Mm, Pt, RGBColor


DEFAULT_HEADINGS: dict[str, str] = {
    "summary": "Professional Summary",
    "skills": "Skills",
    "experience": "Professional Experience",
    "projects": "Projects",
    "certifications": "Certifications",
    "education": "Education",
    "achievements": "Achievements & Awards",
}

COMPOUND_HYPHEN_RE = re.compile(r"(?<=\w)-(?=\w)")
A4_WIDTH_MM = 210.0
A4_HEIGHT_MM = 297.0
FONT_FAMILY = "Calibri"


@dataclass(frozen=True)
class LayoutSpec:
    """Typography and spacing parameters for A4 single-column resume output."""

    compact: bool
    body_pt: float
    heading_pt: float
    name_pt: float
    margin_tb_in: float
    margin_lr_in: float
    line_spacing: float

    @classmethod
    def from_payload(cls, payload: dict[str, Any]) -> "LayoutSpec":
        compact = bool(payload.get("compact", False))
        default_body = 9.5 if compact else 10.5
        body_pt = float(payload.get("body_pt", default_body))
        return cls(
            compact=compact,
            body_pt=body_pt,
            heading_pt=11.0 if compact else 12.0,
            name_pt=17.0,
            margin_tb_in=0.35 if compact else 0.6,
            margin_lr_in=0.5 if compact else 0.7,
            line_spacing=1.0 if compact else 1.05,
        )


def _style_run(run: Any, size_pt: float, bold: bool = False, italic: bool = False) -> None:
    run.font.name = FONT_FAMILY
    r_pr = run._element.get_or_add_rPr()
    r_fonts = r_pr.find(qn("w:rFonts"))
    if r_fonts is None:
        r_fonts = OxmlElement("w:rFonts")
        r_pr.insert(0, r_fonts)
    r_fonts.set(qn("w:eastAsia"), FONT_FAMILY)
    run.font.size = Pt(size_pt)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = RGBColor(0, 0, 0)


def _append_unbroken_text(
    paragraph: Any,
    text: str,
    size_pt: float,
    bold: bool = False,
    italic: bool = False,
) -> None:
    """Insert text while turning word-internal hyphens into non-breaking hyphens."""
    segments = COMPOUND_HYPHEN_RE.split(text)
    for idx, segment in enumerate(segments):
        if idx > 0:
            hyphen_run = paragraph.add_run()
            hyphen_run._r.append(OxmlElement("w:noBreakHyphen"))
            _style_run(hyphen_run, size_pt=size_pt, bold=bold, italic=italic)
        if segment:
            text_run = paragraph.add_run(segment)
            _style_run(text_run, size_pt=size_pt, bold=bold, italic=italic)


def _apply_bottom_rule(paragraph: Any) -> None:
    p_pr = paragraph._p.get_or_add_pPr()
    border_group = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    for attr, value in (
        ("w:val", "single"),
        ("w:sz", "6"),
        ("w:space", "1"),
        ("w:color", "000000"),
    ):
        bottom.set(qn(attr), value)
    border_group.append(bottom)
    p_pr.append(border_group)


class DocxResumeBuilder:
    """Constructs a clean, single-column ATS-safe DOCX document."""

    def __init__(self, payload: dict[str, Any]) -> None:
        self.payload = payload
        self.spec = LayoutSpec.from_payload(payload)
        self.headings = {**DEFAULT_HEADINGS, **payload.get("headings", {})}
        self.doc = Document()

        section = self.doc.sections[0]
        section.page_width = Mm(A4_WIDTH_MM)
        section.page_height = Mm(A4_HEIGHT_MM)
        section.top_margin = Inches(self.spec.margin_tb_in)
        section.bottom_margin = Inches(self.spec.margin_tb_in)
        section.left_margin = Inches(self.spec.margin_lr_in)
        section.right_margin = Inches(self.spec.margin_lr_in)
        self.text_width = section.page_width - section.left_margin - section.right_margin

        normal = self.doc.styles["Normal"]
        normal.font.name = FONT_FAMILY
        normal.font.size = Pt(self.spec.body_pt)

    def _new_paragraph(self, before_pt: float = 0.0, after_pt: float = 2.0) -> Any:
        p = self.doc.add_paragraph()
        fmt = p.paragraph_format
        fmt.space_before = Pt(before_pt)
        fmt.space_after = Pt(after_pt)
        fmt.line_spacing = self.spec.line_spacing
        return p

    def _add_line(
        self,
        text: str,
        *,
        size_pt: float | None = None,
        bold: bool = False,
        italic: bool = False,
        before_pt: float = 0.0,
        after_pt: float = 2.0,
        align: Any = None,
    ) -> Any:
        p = self._new_paragraph(before_pt=before_pt, after_pt=after_pt)
        if align is not None:
            p.alignment = align
        _append_unbroken_text(
            p,
            text,
            size_pt=size_pt if size_pt is not None else self.spec.body_pt,
            bold=bold,
            italic=italic,
        )
        return p

    def _add_section_heading(self, key: str) -> None:
        title = self.headings[key].upper()
        p = self._add_line(
            title,
            size_pt=self.spec.heading_pt,
            bold=True,
            before_pt=4.0 if self.spec.compact else 8.0,
            after_pt=1.0 if self.spec.compact else 3.0,
        )
        _apply_bottom_rule(p)

    def _add_bullet(self, text: str) -> None:
        # Use literal U+2022 rather than Word list styles so parsers never read U+F0B7.
        p = self._new_paragraph(after_pt=0.0 if self.spec.compact else 1.0)
        fmt = p.paragraph_format
        fmt.left_indent = Inches(0.2)
        fmt.first_line_indent = Inches(-0.15)
        fmt.tab_stops.add_tab_stop(Inches(0.2))
        _append_unbroken_text(p, f"\u2022\t{text}", size_pt=self.spec.body_pt)

    def render(self) -> Document:
        self._add_line(
            self.payload["name"],
            size_pt=self.spec.name_pt,
            bold=True,
            after_pt=1.0,
            align=WD_ALIGN_PARAGRAPH.CENTER,
        )
        if self.payload.get("headline"):
            self._add_line(
                self.payload["headline"],
                bold=True,
                after_pt=1.0,
                align=WD_ALIGN_PARAGRAPH.CENTER,
            )
        contact_items = [str(item) for item in self.payload.get("contact", []) if item]
        if contact_items:
            self._add_line(
                " | ".join(contact_items),
                after_pt=4.0,
                align=WD_ALIGN_PARAGRAPH.CENTER,
            )

        if self.payload.get("summary"):
            self._add_section_heading("summary")
            self._add_line(self.payload["summary"])

        if self.payload.get("skills"):
            self._add_section_heading("skills")
            for group in self.payload["skills"]:
                p = self._new_paragraph(after_pt=1.0)
                _append_unbroken_text(p, f"{group['label']}: ", size_pt=self.spec.body_pt, bold=True)
                _append_unbroken_text(p, str(group["items"]), size_pt=self.spec.body_pt)

        if self.payload.get("experience"):
            self._add_section_heading("experience")
            for role in self.payload["experience"]:
                p = self._new_paragraph(
                    before_pt=2.0 if self.spec.compact else 4.0,
                    after_pt=0.0 if self.spec.compact else 1.0,
                )
                p.paragraph_format.tab_stops.add_tab_stop(self.text_width, WD_TAB_ALIGNMENT.RIGHT)
                _append_unbroken_text(
                    p,
                    f"{role['title']} | {role['company']}",
                    size_pt=self.spec.body_pt,
                    bold=True,
                )
                loc_prefix = f"{role['location']} | " if role.get("location") else ""
                _append_unbroken_text(
                    p,
                    f"\t{loc_prefix}{role.get('dates', '')}",
                    size_pt=self.spec.body_pt,
                    bold=True,
                )
                for item in role.get("bullets", []):
                    self._add_bullet(item)

        if self.payload.get("projects"):
            self._add_section_heading("projects")
            for project in self.payload["projects"]:
                p = self._new_paragraph(
                    before_pt=1.0 if self.spec.compact else 3.0,
                    after_pt=0.0,
                )
                _append_unbroken_text(p, project["name"], size_pt=self.spec.body_pt, bold=True)
                if project.get("tech"):
                    _append_unbroken_text(
                        p,
                        f" | {project['tech']}",
                        size_pt=self.spec.body_pt,
                        italic=True,
                    )
                for item in project.get("bullets", []):
                    self._add_bullet(item)

        if self.payload.get("certifications"):
            self._add_section_heading("certifications")
            for cert in self.payload["certifications"]:
                self._add_bullet(str(cert))

        if self.payload.get("education"):
            self._add_section_heading("education")
            for edu in self.payload["education"]:
                if isinstance(edu, str):
                    self._add_bullet(edu)
                    continue
                self._add_line(
                    f"{edu['degree']}, {edu['school']}",
                    bold=True,
                    after_pt=0.0,
                )
                meta = " | ".join(part for part in (edu.get("dates"), edu.get("details")) if part)
                if meta:
                    self._add_line(meta, after_pt=2.0)

        if self.payload.get("achievements"):
            self._add_section_heading("achievements")
            for item in self.payload["achievements"]:
                self._add_bullet(str(item))

        return self.doc


def _render_pdf_fallback(payload: dict[str, Any], pdf_path: Path) -> bool:
    """Generate an ATS-safe single-column A4 PDF via ReportLab when LibreOffice is absent."""
    try:
        from reportlab.lib.enums import TA_CENTER
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.styles import ParagraphStyle
        from reportlab.lib.units import inch
        from reportlab.platypus import HRFlowable, Paragraph, SimpleDocTemplate, Spacer
    except ImportError:
        return False

    from xml.sax.saxutils import escape

    spec = LayoutSpec.from_payload(payload)
    headings = {**DEFAULT_HEADINGS, **payload.get("headings", {})}

    doc = SimpleDocTemplate(
        str(pdf_path),
        pagesize=A4,
        leftMargin=spec.margin_lr_in * inch,
        rightMargin=spec.margin_lr_in * inch,
        topMargin=spec.margin_tb_in * inch,
        bottomMargin=spec.margin_tb_in * inch,
    )

    leading = spec.body_pt * spec.line_spacing * 1.15
    name_style = ParagraphStyle(
        "ResumeName",
        fontName="Helvetica-Bold",
        fontSize=spec.name_pt,
        leading=spec.name_pt * 1.15,
        alignment=TA_CENTER,
        spaceAfter=2,
    )
    center_style = ParagraphStyle(
        "ResumeCenter",
        fontName="Helvetica",
        fontSize=spec.body_pt,
        leading=leading,
        alignment=TA_CENTER,
        spaceAfter=2,
    )
    heading_style = ParagraphStyle(
        "ResumeHeading",
        fontName="Helvetica-Bold",
        fontSize=spec.heading_pt,
        leading=spec.heading_pt * 1.2,
        spaceBefore=5 if spec.compact else 8,
        spaceAfter=2,
    )
    body_style = ParagraphStyle(
        "ResumeBody",
        fontName="Helvetica",
        fontSize=spec.body_pt,
        leading=leading,
        spaceAfter=2,
    )
    bullet_style = ParagraphStyle(
        "ResumeBullet",
        fontName="Helvetica",
        fontSize=spec.body_pt,
        leading=leading,
        leftIndent=14,
        firstLineIndent=-10,
        spaceAfter=1 if spec.compact else 2,
    )

    story: list[Any] = [Paragraph(escape(payload["name"]), name_style)]
    if payload.get("headline"):
        story.append(Paragraph(f"<b>{escape(payload['headline'])}</b>", center_style))
    contact = [str(item) for item in payload.get("contact", []) if item]
    if contact:
        story.append(Paragraph(escape(" | ".join(contact)), center_style))
    story.append(Spacer(1, 3))

    def add_section(key: str) -> None:
        story.append(Paragraph(escape(headings[key].upper()), heading_style))
        story.append(HRFlowable(width="100%", thickness=0.6, spaceAfter=3))

    if payload.get("summary"):
        add_section("summary")
        story.append(Paragraph(escape(payload["summary"]), body_style))

    if payload.get("skills"):
        add_section("skills")
        for group in payload["skills"]:
            story.append(
                Paragraph(
                    f"<b>{escape(str(group['label']))}:</b> {escape(str(group['items']))}",
                    body_style,
                )
            )

    if payload.get("experience"):
        add_section("experience")
        for role in payload["experience"]:
            loc = f"{role['location']} | " if role.get("location") else ""
            header = f"<b>{escape(role['title'])} | {escape(role['company'])}</b> — {escape(loc + role.get('dates', ''))}"
            story.append(Paragraph(header, body_style))
            for item in role.get("bullets", []):
                story.append(Paragraph(f"\u2022 {escape(str(item))}", bullet_style))

    if payload.get("projects"):
        add_section("projects")
        for project in payload["projects"]:
            tech = f" | <i>{escape(project['tech'])}</i>" if project.get("tech") else ""
            story.append(Paragraph(f"<b>{escape(project['name'])}</b>{tech}", body_style))
            for item in project.get("bullets", []):
                story.append(Paragraph(f"\u2022 {escape(str(item))}", bullet_style))

    if payload.get("certifications"):
        add_section("certifications")
        for cert in payload["certifications"]:
            story.append(Paragraph(f"\u2022 {escape(str(cert))}", bullet_style))

    if payload.get("education"):
        add_section("education")
        for edu in payload["education"]:
            if isinstance(edu, str):
                story.append(Paragraph(f"\u2022 {escape(edu)}", bullet_style))
                continue
            story.append(Paragraph(f"<b>{escape(edu['degree'])}, {escape(edu['school'])}</b>", body_style))
            meta = " | ".join(part for part in (edu.get("dates"), edu.get("details")) if part)
            if meta:
                story.append(Paragraph(escape(meta), body_style))

    if payload.get("achievements"):
        add_section("achievements")
        for item in payload["achievements"]:
            story.append(Paragraph(f"\u2022 {escape(str(item))}", bullet_style))

    doc.build(story)
    return pdf_path.exists()


def build_resume(payload: dict[str, Any], out_base: str | os.PathLike[str]) -> tuple[Path, Path | None]:
    """Build DOCX and PDF resume files at `<out_base>.docx` and `<out_base>.pdf`."""
    base_path = Path(out_base).resolve()
    base_path.parent.mkdir(parents=True, exist_ok=True)

    docx_path = base_path.with_suffix(".docx")
    builder = DocxResumeBuilder(payload)
    builder.render().save(str(docx_path))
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
        sys.exit(__doc__ or "Usage: python build_resume.py content.json output/base")
    with open(args[0], encoding="utf-8") as handle:
        data = json.load(handle)
    build_resume(data, args[1])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
