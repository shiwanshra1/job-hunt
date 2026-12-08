"""Tests for build_resume.py and ats_check.py."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

from pypdf import PdfReader
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

REPO_ROOT = Path(__file__).resolve().parents[1]
RESUME_SCRIPTS = REPO_ROOT / "skills" / "tailor-resume" / "scripts"


def _load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


build_resume_mod = _load_module("build_resume", RESUME_SCRIPTS / "build_resume.py")
ats_check_mod = _load_module("ats_check", RESUME_SCRIPTS / "ats_check.py")


SAMPLE_RESUME = {
    "name": "Aarav Sharma",
    "headline": "Applied AI Engineer | RAG · FastAPI · Python",
    "contact": ["+91 9876543210", "aarav.sharma@example.in", "Bengaluru", "github.com/aarav-demo"],
    "summary": (
        "Applied AI Engineer with 1-2 years building production RAG pipelines, "
        "low-latency FastAPI microservices, and automated LLM evaluation harnesses."
    ),
    "skills": [
        {"label": "Languages", "items": "Python, SQL, TypeScript"},
        {"label": "AI & Backend", "items": "RAG, LLMs, FastAPI, Evaluation, Docker"},
    ],
    "experience": [
        {
            "title": "Applied AI Engineer",
            "company": "FinPulse Labs",
            "location": "Remote",
            "dates": "Jan 2025 – Present",
            "bullets": [
                "Built an event-driven RAG pipeline serving 45k monthly queries with sub-200ms retrieval.",
                "Automated LLM evaluation across 600 golden prompts, lifting groundedness by 22%.",
            ],
        },
        {
            "title": "Backend Intern",
            "company": "CloudGrid Systems",
            "location": "Bengaluru",
            "dates": "Jun 2024 – Dec 2024",
            "bullets": [
                "Shipped FastAPI ingestion endpoints processing 120k daily documents.",
            ],
        },
    ],
    "projects": [
        {
            "name": "DocAudit",
            "tech": "Python, pypdf",
            "bullets": ["Detects detached bullet blocks in designer PDFs across parsers."],
        }
    ],
    "education": [
        {
            "degree": "B.Tech Computer Science",
            "school": "NIT Demo",
            "dates": "2020 – 2024",
            "details": "CGPA 8.4",
        }
    ],
}


def test_build_resume_and_ats_pass(tmp_path: Path) -> None:
    out_base = tmp_path / "Aarav_Sharma_FinPulse_AI"
    docx_path, pdf_path = build_resume_mod.build_resume(SAMPLE_RESUME, out_base)

    assert docx_path.exists()
    assert pdf_path is not None and pdf_path.exists()

    reader = PdfReader(str(pdf_path))
    assert len(reader.pages) == 1

    results = ats_check_mod.run_audit(
        str(pdf_path),
        keywords=["RAG", "LLMs", "Python", "FastAPI", "Evaluation"],
        max_pages=1,
    )
    failures = [r for r in results if not r.passed]
    assert not failures, f"Unexpected ATS failures: {failures}"
    assert ats_check_mod.main([str(pdf_path), "--pages", "1", "--keywords", "RAG,FastAPI,Python"]) == 0


def test_build_resume_compact_and_custom_headings(tmp_path: Path) -> None:
    compact_payload = {
        **SAMPLE_RESUME,
        "compact": True,
        "headings": {"skills": "Core Technical Skills"},
    }
    out_base = tmp_path / "compact_resume"
    docx_path, pdf_path = build_resume_mod.build_resume(compact_payload, out_base)
    assert docx_path.exists()
    assert pdf_path is not None and pdf_path.exists()

    text = "\n".join(p.extract_text() or "" for p in PdfReader(str(pdf_path)).pages)
    assert "CORE TECHNICAL SKILLS" in text.upper()


def test_ats_check_detects_detached_bullets_and_bad_artifacts(tmp_path: Path) -> None:
    broken_pdf = tmp_path / "broken_designer.pdf"
    c = canvas.Canvas(str(broken_pdf), pagesize=A4)
    c.setFont("Helvetica-Bold", 11)
    # Emit all job headings in stream order BEFORE bullets, even though visually bullets sit under each job.
    c.drawString(50, 760, "SUMMARY SKILLS EXPERIENCE EDUCATION")
    c.drawString(50, 720, "Senior Backend Engineer at Alpha Systems (2023 - Present)")
    c.drawString(50, 620, "Software Engineer at Beta Cloud Services (2021 - 2023)")
    c.drawString(50, 520, "Associate Engineer at Gamma Platforms (2019 - 2021)")

    c.setFont("Helvetica", 10)
    c.drawString(65, 695, "\uf0b7 Designed high-throughput Kafka event streams handling 50k messages/sec.")
    c.drawString(65, 675, "\uf0b7 Reduced PostgreSQL query latency by 42% through index partitioning.")
    c.drawString(65, 595, "\uf0b7 Built resilient micro- services in Python and Go with full observability.")
    c.drawString(65, 575, "\uf0b7 Automated CI/CD deployment pipelines cutting release lead times by")
    c.drawString(65, 495, "\uf0b7 Implemented automated regression tests across 14 core billing APIs.")
    c.drawString(65, 475, "\uf0b7 Migrated legacy batch workers to containerized Kubernetes cron jobs.")
    c.save()

    results = ats_check_mod.run_audit(str(broken_pdf), keywords=["Kafka", "Kubernetes"], max_pages=1)
    failed_names = {r.name for r in results if not r.passed}

    assert "reading order consistent across parsers" in failed_names
    assert "[pypdf] no keywords split at line wraps" in failed_names
    assert "[pypdf] email parses" in failed_names
    assert "[pypdf] phone parses" in failed_names
    assert ats_check_mod.main([str(broken_pdf), "--pages", "1"]) == 1

    # Also verify PUA glyph, empty bullet, dangling fragment, and missing heading detection directly
    text_results = ats_check_mod.audit_extractor_text(
        "pypdf",
        "SUMMARY\n\uf0b7\n• \nCut release times by\nmissing@domain",
        keywords=["Kubernetes"],
    )
    text_failed = {r.name for r in text_results if not r.passed}
    assert "[pypdf] no junk bullet/symbol characters" in text_failed
    assert "[pypdf] no empty bullets" in text_failed
    assert "[pypdf] no orphaned sentence fragments" in text_failed
    assert "[pypdf] standard section headings present" in text_failed
    assert "[pypdf] required keywords found intact" in text_failed
