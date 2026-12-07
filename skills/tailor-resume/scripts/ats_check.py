#!/usr/bin/env python3
"""ATS parse check for a resume PDF.

Usage: python3 ats_check.py resume.pdf [--keywords "Kafka,Spring Boot,event-driven"] [--pages 1]
Reads the PDF the way ATS parsers do (stream order, two extractors) and reports problems.
Exit code 0 = all checks pass, 1 = at least one FAIL.
"""
import argparse
import re
import subprocess
import sys

try:
    from pypdf import PdfReader
except ImportError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pypdf", "-q", "--break-system-packages"])
    from pypdf import PdfReader

DANGLING = r"\b(by|from|to|of|preventing|raising|cutting|driving|with|and|the|a)\s*$"
HEADINGS = ["SUMMARY", "SKILLS", "EXPERIENCE", "EDUCATION"]


def extract(path):
    texts = {}
    texts["pypdf"] = "\n".join(p.extract_text() or "" for p in PdfReader(path).pages)
    try:
        texts["pdftotext"] = subprocess.run(["pdftotext", path, "-"], capture_output=True,
                                            text=True, timeout=60).stdout
    except (FileNotFoundError, subprocess.TimeoutExpired):
        pass
    return texts


def order_inversions(a, b):
    """Share of text chunks whose relative order differs between two extractions.
    Catches PDFs whose stream order detaches bullets from their job (ATS sees jobs with
    no bullets and a pile of orphan bullets at the end), even when both texts look complete."""
    norm = lambda t: re.sub(r"[^a-z0-9]+", "", t.lower())
    flat_b = norm(b)
    idx = []
    for line in a.splitlines():
        key = norm(line)[:35]
        if len(key) >= 30:
            pos = flat_b.find(key)
            if pos >= 0:
                idx.append(pos)
    if len(idx) < 6:
        return 0.0, len(idx)
    inv = sum(1 for i in range(1, len(idx)) if idx[i] < idx[i - 1])
    return inv / (len(idx) - 1), len(idx)


def check(path, keywords, max_pages):
    results = []

    def rec(ok, name, detail=""):
        results.append(("PASS" if ok else "FAIL", name, detail))

    reader = PdfReader(path)
    rec(len(reader.pages) <= max_pages, "page count", f"{len(reader.pages)} page(s), limit {max_pages}")

    texts = extract(path)
    if "pdftotext" in texts:
        ratio, n = order_inversions(texts["pdftotext"], texts["pypdf"])
        rec(ratio <= 0.1, "reading order consistent across parsers",
            f"{ratio:.0%} of {n} lines out of order - bullets may be detached from their jobs in ATS parsing")

    for tool, text in texts.items():
        flat = " ".join(text.split())
        pua = sum(1 for c in text if 0xE000 <= ord(c) <= 0xF8FF)
        rec(pua == 0, f"[{tool}] no junk bullet/symbol characters", f"{pua} private-use chars")

        split_hyphen = re.findall(r"\b\w+- \w+", flat)
        rec(not split_hyphen, f"[{tool}] no keywords split at line wraps", ", ".join(split_hyphen[:5]))

        empty_bullets = len(re.findall(r"^\s*[•\uf0b7\-\*]\s*$", text, re.M))
        rec(empty_bullets == 0, f"[{tool}] no empty bullets", f"{empty_bullets} found")

        dangling = [l.strip()[-50:] for l in text.splitlines()
                    if re.search(DANGLING, l.strip(), re.I) and len(l.strip()) < 25]
        rec(not dangling, f"[{tool}] no orphaned sentence fragments", " | ".join(dangling[:3]))

        up = flat.upper()
        missing = [h for h in HEADINGS if h not in up]
        rec(not missing, f"[{tool}] standard section headings present", ", ".join(missing))

        rec(bool(re.search(r"[\w.+-]+@[\w-]+\.\w+", flat)), f"[{tool}] email parses")
        rec(bool(re.search(r"(\+91[\s-]?)?[6-9]\d{9}", flat.replace(" ", ""))), f"[{tool}] phone parses")

        if keywords:
            miss = [k for k in keywords if k.lower() not in flat.lower()]
            rec(not miss, f"[{tool}] required keywords found intact", ", ".join(miss))
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf")
    ap.add_argument("--keywords", default="")
    ap.add_argument("--pages", type=int, default=2)
    a = ap.parse_args()
    kws = [k.strip() for k in a.keywords.split(",") if k.strip()]
    res = check(a.pdf, kws, a.pages)
    for status, name, detail in res:
        print(f"{status}  {name}" + (f"  ({detail})" if detail and status == "FAIL" else ""))
    fails = sum(1 for r in res if r[0] == "FAIL")
    print(f"\n{len(res) - fails}/{len(res)} checks passed")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
