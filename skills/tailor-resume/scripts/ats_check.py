#!/usr/bin/env python3
"""Audit a resume PDF for ATS parseability and reading-order integrity.

Usage:
    python ats_check.py resume.pdf [--keywords "RAG,FastAPI,Python"] [--pages 1]

Exit codes:
    0  All checks passed
    1  One or more checks failed
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from dataclasses import dataclass
from typing import Iterable

try:
    from pypdf import PdfReader
except ImportError:
    subprocess.check_call(
        [sys.executable, "-m", "pip", "install", "pypdf", "-q", "--break-system-packages"]
    )
    from pypdf import PdfReader


REQUIRED_HEADINGS = ("SUMMARY", "SKILLS", "EXPERIENCE", "EDUCATION")
DANGLING_SUFFIX_RE = re.compile(
    r"\b(?:by|from|to|of|preventing|raising|cutting|driving|with|and|the|a)\s*$",
    re.IGNORECASE,
)
SPLIT_HYPHEN_RE = re.compile(r"\b\w+- \w+")
EMPTY_BULLET_RE = re.compile(r"^\s*[•\uf0b7\-\*]\s*$", re.MULTILINE)
EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.\w+")
PHONE_RE = re.compile(r"(\+?\d{1,3}[\s-]?)?[6-9]\d{9}")
ALNUM_RE = re.compile(r"[^a-z0-9]+")


@dataclass(frozen=True)
class CheckResult:
    """Single ATS audit check outcome."""

    passed: bool
    name: str
    detail: str = ""

    @property
    def status(self) -> str:
        return "PASS" if self.passed else "FAIL"


def extract_texts(pdf_path: str) -> tuple[int, dict[str, str], str | None]:
    """Extract PDF text using pypdf stream mode, optional pypdf layout mode, and optional pdftotext."""
    reader = PdfReader(pdf_path)
    page_count = len(reader.pages)
    extractors: dict[str, str] = {
        "pypdf": "\n".join((page.extract_text() or "") for page in reader.pages)
    }

    layout_text: str | None = None
    try:
        layout_text = "\n".join(
            (page.extract_text(extraction_mode="layout") or "") for page in reader.pages
        )
    except TypeError:
        layout_text = None

    try:
        proc = subprocess.run(
            ["pdftotext", pdf_path, "-"],
            capture_output=True,
            text=True,
            timeout=60,
        )
        if proc.returncode == 0 and proc.stdout.strip():
            extractors["pdftotext"] = proc.stdout
    except (FileNotFoundError, subprocess.TimeoutExpired):
        pass

    return page_count, extractors, layout_text


def measure_order_inversions(reference_text: str, stream_text: str) -> tuple[float, int]:
    """Return fraction of long lines whose relative positions invert between extractions.

    Designer PDFs (Canva, Figma, multi-column exports) often emit experience headings
    first in the PDF content stream and dump all bullet lines into a separate trailing
    block. Comparing visual/layout order against stream order exposes detached bullets.
    """
    normalize = lambda s: ALNUM_RE.sub("", s.lower())
    stream_flat = normalize(stream_text)
    positions: list[int] = []
    for raw_line in reference_text.splitlines():
        signature = normalize(raw_line)[:35]
        if len(signature) >= 24:
            offset = stream_flat.find(signature)
            if offset >= 0:
                positions.append(offset)

    if len(positions) < 6:
        return 0.0, len(positions)

    inversions = sum(
        1 for idx in range(1, len(positions)) if positions[idx] < positions[idx - 1]
    )
    return inversions / (len(positions) - 1), len(positions)


def audit_extractor_text(
    tool_name: str,
    text: str,
    keywords: Iterable[str],
) -> list[CheckResult]:
    """Run formatting, contact, section, and keyword checks on one extracted text stream."""
    results: list[CheckResult] = []
    compact = " ".join(text.split())

    pua_count = sum(1 for ch in text if 0xE000 <= ord(ch) <= 0xF8FF)
    results.append(
        CheckResult(
            passed=pua_count == 0,
            name=f"[{tool_name}] no junk bullet/symbol characters",
            detail=f"{pua_count} private-use chars",
        )
    )

    broken_hyphens = SPLIT_HYPHEN_RE.findall(compact)
    results.append(
        CheckResult(
            passed=not broken_hyphens,
            name=f"[{tool_name}] no keywords split at line wraps",
            detail=", ".join(broken_hyphens[:5]),
        )
    )

    empty_bullets = len(EMPTY_BULLET_RE.findall(text))
    results.append(
        CheckResult(
            passed=empty_bullets == 0,
            name=f"[{tool_name}] no empty bullets",
            detail=f"{empty_bullets} found",
        )
    )

    dangling = [
        line.strip()[-50:]
        for line in text.splitlines()
        if len(line.strip()) < 25 and DANGLING_SUFFIX_RE.search(line.strip())
    ]
    results.append(
        CheckResult(
            passed=not dangling,
            name=f"[{tool_name}] no orphaned sentence fragments",
            detail=" | ".join(dangling[:3]),
        )
    )

    upper = compact.upper()
    missing_headings = [heading for heading in REQUIRED_HEADINGS if heading not in upper]
    results.append(
        CheckResult(
            passed=not missing_headings,
            name=f"[{tool_name}] standard section headings present",
            detail=", ".join(missing_headings),
        )
    )

    results.append(
        CheckResult(
            passed=bool(EMAIL_RE.search(compact)),
            name=f"[{tool_name}] email parses",
        )
    )

    digits_squashed = compact.replace(" ", "")
    results.append(
        CheckResult(
            passed=bool(PHONE_RE.search(digits_squashed)),
            name=f"[{tool_name}] phone parses",
        )
    )

    kw_list = [kw for kw in keywords if kw]
    if kw_list:
        lower_compact = compact.lower()
        missing_kws = [kw for kw in kw_list if kw.lower() not in lower_compact]
        results.append(
            CheckResult(
                passed=not missing_kws,
                name=f"[{tool_name}] required keywords found intact",
                detail=", ".join(missing_kws),
            )
        )

    return results


def run_audit(pdf_path: str, keywords: list[str], max_pages: int) -> list[CheckResult]:
    """Run full ATS check suite against a PDF file."""
    page_count, extractors, layout_text = extract_texts(pdf_path)
    results: list[CheckResult] = [
        CheckResult(
            passed=page_count <= max_pages,
            name="page count",
            detail=f"{page_count} page(s), limit {max_pages}",
        )
    ]

    reference_text: str | None = None
    if "pdftotext" in extractors:
        reference_text = extractors["pdftotext"]
    elif layout_text and layout_text.strip():
        reference_text = layout_text

    if reference_text is not None:
        ratio, checked = measure_order_inversions(reference_text, extractors["pypdf"])
        results.append(
            CheckResult(
                passed=ratio <= 0.1,
                name="reading order consistent across parsers",
                detail=(
                    f"{ratio:.0%} of {checked} lines out of order - "
                    "bullets may be detached from their jobs in ATS parsing"
                ),
            )
        )

    for tool_name, text in extractors.items():
        results.extend(audit_extractor_text(tool_name, text, keywords))

    return results


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Audit a resume PDF for ATS parseability.")
    parser.add_argument("pdf", help="Path to resume PDF")
    parser.add_argument("--keywords", default="", help="Comma-separated must-have keywords")
    parser.add_argument("--pages", type=int, default=2, help="Maximum allowed page count")
    args = parser.parse_args(argv)

    keywords = [item.strip() for item in args.keywords.split(",") if item.strip()]
    results = run_audit(args.pdf, keywords, args.pages)

    for res in results:
        suffix = f"  ({res.detail})" if res.detail and not res.passed else ""
        print(f"{res.status}  {res.name}{suffix}")

    failures = sum(1 for res in results if not res.passed)
    print(f"\n{len(results) - failures}/{len(results)} checks passed")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
