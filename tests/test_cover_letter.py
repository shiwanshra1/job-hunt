"""Tests for build_letter.py."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

from pypdf import PdfReader

REPO_ROOT = Path(__file__).resolve().parents[1]
LETTER_SCRIPT = REPO_ROOT / "skills" / "cover-letter" / "scripts" / "build_letter.py"

spec = importlib.util.spec_from_file_location("build_letter", LETTER_SCRIPT)
assert spec and spec.loader
build_letter_mod = importlib.util.module_from_spec(spec)
sys.modules["build_letter"] = build_letter_mod
spec.loader.exec_module(build_letter_mod)


def test_build_letter_generates_docx_and_pdf(tmp_path: Path) -> None:
    payload = {
        "name": "Aarav Sharma",
        "contact": ["+91 9876543210", "aarav.sharma@example.in", "Bengaluru"],
        "date": "8 December 2026",
        "recipient": ["Hiring Manager", "FinPulse Labs", "Bengaluru"],
        "subject": "Application for Applied AI Engineer (Job ID FP-402)",
        "greeting": "Dear Hiring Manager,",
        "paragraphs": [
            "I am applying for the Applied AI Engineer role (FP-402). In my current role I scaled a RAG service to 45k monthly queries.",
            "I can join immediately and would welcome the chance to discuss how I can contribute.",
        ],
        "closing": "Regards,",
    }
    out_base = tmp_path / "cover-letter"
    docx_path, pdf_path = build_letter_mod.build_letter(payload, out_base)

    assert docx_path.exists()
    assert pdf_path is not None and pdf_path.exists()

    text = "\n".join(page.extract_text() or "" for page in PdfReader(str(pdf_path)).pages)
    assert "Aarav Sharma" in text
    assert "FP-402" in text
    assert "45k monthly queries" in text
