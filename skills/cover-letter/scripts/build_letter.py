#!/usr/bin/env python3
"""Build a one-page A4 cover letter (DOCX + PDF) from letter.json.

Usage: python3 build_letter.py letter.json output/cover-letter
letter.json: {"name": "...", "contact": ["+91 ...", "email", "City", "linkedin.com/in/..."],
              "date": "7 December 2026", "recipient": ["Hiring Manager", "Company", "City"],
              "subject": "Application for <Role> (Job ID 123)", "greeting": "Dear Hiring Manager,",
              "paragraphs": ["...", "..."], "closing": "Regards,"}
"""
import json
import os
import shutil
import subprocess
import sys

try:
    from docx import Document
    from docx.shared import Pt, Mm, Inches, RGBColor
    from docx.oxml.ns import qn
except ImportError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "python-docx", "-q",
                           "--break-system-packages"])
    from docx import Document
    from docx.shared import Pt, Mm, Inches, RGBColor
    from docx.oxml.ns import qn

FONT = "Calibri"


def para(doc, text, bold=False, size=11, after=6):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.line_spacing = 1.1
    r = p.add_run(text)
    r.font.name = FONT
    r._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    r.font.size = Pt(size)
    r.font.color.rgb = RGBColor(0, 0, 0)
    r.bold = bold
    return p


def build(d, out_base):
    doc = Document()
    for s in doc.sections:
        s.page_width, s.page_height = Mm(210), Mm(297)
        s.top_margin = s.bottom_margin = Inches(0.8)
        s.left_margin = s.right_margin = Inches(0.9)
    para(doc, d["name"], bold=True, size=15, after=1)
    para(doc, " | ".join(d.get("contact", [])), size=10, after=12)
    if d.get("date"):
        para(doc, d["date"], after=10)
    for i, line in enumerate(d.get("recipient", [])):
        para(doc, line, after=0 if i < len(d["recipient"]) - 1 else 10)
    if d.get("subject"):
        para(doc, "Subject: " + d["subject"], bold=True, after=10)
    para(doc, d.get("greeting", "Dear Hiring Manager,"), after=8)
    for t in d["paragraphs"]:
        para(doc, t, after=8)
    para(doc, d.get("closing", "Regards,"), after=2)
    para(doc, d["name"], after=0)

    os.makedirs(os.path.dirname(os.path.abspath(out_base)), exist_ok=True)
    path = out_base + ".docx"
    doc.save(path)
    print(f"DOCX: {path}")
    office = shutil.which("soffice") or shutil.which("libreoffice")
    if office:
        subprocess.run([office, "--headless", "--convert-to", "pdf", "--outdir",
                        os.path.dirname(os.path.abspath(out_base)), path],
                       check=False, capture_output=True, timeout=120)
        pdf = out_base + ".pdf"
        print(f"PDF: {pdf}" if os.path.exists(pdf) else "PDF: conversion failed")
    else:
        print("PDF: LibreOffice not found - convert with the pdf skill instead")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as f:
        build(json.load(f), sys.argv[2])
