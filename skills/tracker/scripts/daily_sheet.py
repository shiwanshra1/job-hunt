#!/usr/bin/env python3
"""Generate a day-wise Excel workbook (.xlsx), Google Sheets JSON payload, and Gmail daily digest from DATA_DIR.

Usage:
    python daily_sheet.py DATA_DIR [--date YYYY-MM-DD] [--xlsx OUT_XLSX] [--digest-md OUT_MD] [--export-json OUT_JSON] [--drive-links JSON_FILE]
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any
from urllib.parse import quote

try:
    import openpyxl
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter
    HAS_OPENPYXL = True
except ImportError:
    try:
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "openpyxl", "-q", "--break-system-packages"]
        )
        import openpyxl
        from openpyxl.styles import Alignment, Font, PatternFill
        from openpyxl.utils import get_column_letter
        HAS_OPENPYXL = True
    except Exception:
        HAS_OPENPYXL = False


HEADERS = [
    "ID",
    "Date",
    "Company",
    "Role",
    "Location / Mode",
    "Pay / CTC",
    "Exp Asked",
    "Fit",
    "Status",
    "Apply Link",
    "Tailored Resume PDF",
    "Screening Q&As / Answers",
    "Outreach / Notes",
]


def _slug_match_score(folder_name: str, company: str, role: str) -> int:
    norm_folder = re.sub(r"[^a-z0-9]+", "", folder_name.lower())
    norm_comp = re.sub(r"[^a-z0-9]+", "", company.lower())
    norm_role = re.sub(r"[^a-z0-9]+", "", role.lower())
    if not norm_comp or norm_comp not in norm_folder:
        return 0
    score = len(norm_comp) * 10
    for token in re.findall(r"[a-z0-9]+", role.lower()):
        if len(token) >= 2 and token in norm_folder:
            score += len(token)
    if norm_role and norm_role in norm_folder:
        score += 50
    return score


def _find_output_folder(output_dir: Path, company: str, role: str) -> Path | None:
    if not output_dir.exists():
        return None
    best_path: Path | None = None
    best_score = 0
    for item in output_dir.iterdir():
        if item.is_dir():
            score = _slug_match_score(item.name, company, role)
            if score > best_score:
                best_score = score
                best_path = item
    return best_path


def _parse_jobs_md(data_dir: Path) -> dict[tuple[str, str], dict[str, str]]:
    """Extract location, CTC, exp, and JD summary keyed by normalized (company, role)."""
    meta: dict[tuple[str, str], dict[str, str]] = {}
    for md_path in sorted(data_dir.glob("jobs-*.md")):
        text = md_path.read_text(encoding="utf-8", errors="ignore")
        blocks = re.split(r"(?m)^###\s+\d+\.\s+", text)
        for block in blocks[1:]:
            lines = block.splitlines()
            if not lines:
                continue
            header = lines[0]
            parts = [p.strip() for p in re.split(r"\s+[—–-]{1,2}\s+", header, maxsplit=1)]
            if len(parts) != 2:
                continue
            role_part, comp_part = parts[0], re.sub(r"\s*\(.*?\)\s*$", "", parts[1]).strip()
            body = "\n".join(lines[1:])
            loc_m = re.search(r"\*\*Location:\*\*\s*([^|\n]+)", body)
            exp_m = re.search(r"\*\*Exp:\*\*\s*([^|\n]+)", body)
            ctc_m = re.search(r"\*\*(?:CTC|Pay):\*\*\s*([^|\n]+)", body)
            jd_m = re.search(r"\*\*(?:JD Snapshot|Summary):\*\*\s*(.+)", body)
            key = (re.sub(r"[^a-z0-9]+", "", comp_part.lower()), re.sub(r"[^a-z0-9]+", "", role_part.lower()))
            meta[key] = {
                "location": loc_m.group(1).strip() if loc_m else "",
                "exp": exp_m.group(1).strip() if exp_m else "",
                "ctc": ctc_m.group(1).strip() if ctc_m else "",
                "jd": jd_m.group(1).strip() if jd_m else "",
            }
    return meta


def _parse_app_defaults(data_dir: Path) -> dict[str, str]:
    app_path = data_dir / "application-data.md"
    defaults = {
        "experience": "1-2 years",
        "current_ctc": "4.8 LPA",
        "expected_ctc": "Market standard (10-12 LPA, negotiable > 4 LPA)",
        "notice": "Serving notice (LWD 31 Dec 2026; joins 1 Jan 2027)",
        "location": "Noida, UP (Open to relocation anywhere / Remote)",
    }
    if not app_path.exists():
        return defaults
    text = app_path.read_text(encoding="utf-8", errors="ignore")
    for key, pattern in (
        ("experience", r"-\s*Total experience:\s*(.+)"),
        ("current_ctc", r"-\s*Current CTC \(LPA\):\s*(.+)"),
        ("expected_ctc", r"-\s*Expected CTC \(LPA\):\s*(.+)"),
        ("notice", r"-\s*Notice period:\s*(.+)"),
    ):
        m = re.search(pattern, text)
        if m:
            defaults[key] = m.group(1).strip()
    return defaults


def _read_screening_and_outreach(folder: Path | None, defaults: dict[str, str], notes: str) -> tuple[str, str, Path | None]:
    pdf_path: Path | None = None
    qa_parts: list[str] = [
        f"Exp: {defaults['experience']}",
        f"Current CTC: {defaults['current_ctc']}",
        f"Expected CTC: {defaults['expected_ctc']}",
        f"Notice: {defaults['notice']}",
    ]
    outreach_text = notes or ""

    if folder and folder.exists():
        pdfs = sorted(folder.glob("*.pdf"))
        if pdfs:
            # Prefer tailored resume PDF over cover-letter.pdf
            resume_pdfs = [p for p in pdfs if "cover-letter" not in p.name.lower()]
            pdf_path = resume_pdfs[0] if resume_pdfs else pdfs[0]

        for candidate_file in ("outreach.md", "match-report.md", "copilot-sheet.md"):
            fp = folder / candidate_file
            if fp.exists():
                txt = fp.read_text(encoding="utf-8", errors="ignore")
                gap_m = re.search(r"\*\*Honest Gap[s]?:\*\*\s*(.+)", txt)
                if gap_m:
                    qa_parts.append(f"Gap note: {gap_m.group(1).strip()}")
                note_m = re.search(r"## (?:YC Founder|Outreach|Recruiter).*?\n+(.+?)(?:\n## |\Z)", txt, re.S)
                if note_m:
                    outreach_text = note_m.group(1).strip().splitlines()[0][:240]

    return " | ".join(qa_parts), outreach_text, pdf_path


def _build_rows(
    data_dir: Path,
    drive_links: dict[str, str],
) -> list[dict[str, Any]]:
    tracker_path = data_dir / "tracker.csv"
    if not tracker_path.exists():
        raise FileNotFoundError(f"tracker.csv not found at {tracker_path}")

    jobs_meta = _parse_jobs_md(data_dir)
    defaults = _parse_app_defaults(data_dir)
    output_dir = data_dir / "output"

    rows: list[dict[str, Any]] = []
    with tracker_path.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        for rec in reader:
            company = (rec.get("company") or "").strip()
            role = (rec.get("role") or "").strip()
            comp_key = re.sub(r"[^a-z0-9]+", "", company.lower())
            role_key = re.sub(r"[^a-z0-9]+", "", role.lower())
            meta = jobs_meta.get((comp_key, role_key), {})
            if not meta:
                for (mk_c, _mk_r), val in jobs_meta.items():
                    if comp_key and comp_key == mk_c:
                        meta = val
                        break

            folder = _find_output_folder(output_dir, company, role)
            qa_str, outreach_str, pdf_path = _read_screening_and_outreach(
                folder, defaults, (rec.get("notes") or "").strip()
            )

            resume_label = ""
            resume_url = ""
            if pdf_path:
                resume_label = pdf_path.name
                resume_url = drive_links.get(pdf_path.name) or ("file:///" + quote(pdf_path.as_posix(), safe="/:"))

            rows.append(
                {
                    "id": (rec.get("id") or "").strip(),
                    "date": (rec.get("date_found") or str(dt.date.today())).strip(),
                    "company": company,
                    "role": role,
                    "location": meta.get("location") or "",
                    "ctc": meta.get("ctc") or "",
                    "exp": meta.get("exp") or "",
                    "fit": (rec.get("fit") or "").strip(),
                    "status": (rec.get("status") or "").strip(),
                    "url": (rec.get("url") or "").strip(),
                    "resume_label": resume_label,
                    "resume_url": resume_url,
                    "qa": qa_str,
                    "outreach": outreach_str,
                }
            )
    return rows


def _write_xlsx(rows: list[dict[str, Any]], out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    wb = openpyxl.Workbook()
    default_ws = wb.active
    default_ws.title = "All_Active"

    header_fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF", size=10)
    link_font = Font(color="0563C1", underline="single", size=10)
    body_font = Font(size=10)

    def populate_sheet(ws: Any, sheet_rows: list[dict[str, Any]]) -> None:
        ws.append(HEADERS)
        ws.freeze_panes = "A2"
        for col_idx in range(1, len(HEADERS) + 1):
            cell = ws.cell(row=1, column=col_idx)
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

        for r_idx, item in enumerate(sheet_rows, start=2):
            vals = [
                int(item["id"]) if item["id"].isdigit() else item["id"],
                item["date"],
                item["company"],
                item["role"],
                item["location"],
                item["ctc"],
                item["exp"],
                int(item["fit"]) if item["fit"].isdigit() else item["fit"],
                item["status"],
                "Apply" if item["url"] else "",
                item["resume_label"] or "Pending tailor",
                item["qa"],
                item["outreach"],
            ]
            ws.append(vals)
            for c_idx in range(1, len(HEADERS) + 1):
                cell = ws.cell(row=r_idx, column=c_idx)
                cell.font = body_font
                cell.alignment = Alignment(vertical="top", wrap_text=True)

            if item["url"]:
                apply_cell = ws.cell(row=r_idx, column=10)
                apply_cell.hyperlink = item["url"]
                apply_cell.font = link_font
            if item["resume_url"]:
                res_cell = ws.cell(row=r_idx, column=11)
                res_cell.hyperlink = item["resume_url"]
                res_cell.font = link_font

        widths = [6, 12, 22, 30, 22, 16, 12, 7, 12, 12, 34, 45, 38]
        for idx, width in enumerate(widths, start=1):
            ws.column_dimensions[get_column_letter(idx)].width = width

    populate_sheet(default_ws, rows)

    by_date: dict[str, list[dict[str, Any]]] = {}
    for row in rows:
        by_date.setdefault(row["date"], []).append(row)

    for date_str in sorted(by_date.keys(), reverse=True):
        tab_name = date_str[:31]
        ws = wb.create_sheet(title=tab_name)
        populate_sheet(ws, by_date[date_str])

    wb.save(out_path)


def _write_digest_md(rows: list[dict[str, Any]], target_date: str, xlsx_path: Path, out_md: Path) -> None:
    day_rows = [r for r in rows if r["date"] == target_date] or rows
    ready_count = sum(1 for r in day_rows if r["resume_url"])
    applied_count = sum(1 for r in day_rows if r["status"] == "applied")

    lines = [
        f"# Daily Job Hunt Sheet — {target_date}",
        "",
        f"- **Total jobs logged:** {len(day_rows)} | **Tailored resumes ready:** {ready_count} | **Applied:** {applied_count}",
        f"- **Local Excel Workbook:** `{xlsx_path}`",
        "",
        "## Today's Queue (Click Apply + Use Tailored Resume)",
        "",
    ]
    for r in day_rows:
        res_part = f"Resume: `{r['resume_label']}`" if r["resume_label"] else "Resume: pending"
        loc_part = f" ({r['location']})" if r["location"] else ""
        ctc_part = f" | {r['ctc']}" if r["ctc"] else ""
        lines.append(
            f"- **#{r['id']} {r['company']} — {r['role']}**{loc_part}{ctc_part} | Fit {r['fit']} | Status: `{r['status']}` | {res_part} | [Apply Link]({r['url']})"
        )
        lines.append(f"  - Screening answers: {r['qa']}")
        if r["outreach"]:
            lines.append(f"  - Note/Outreach: {r['outreach']}")

    out_md.parent.mkdir(parents=True, exist_ok=True)
    out_md.write_text("\n".join(lines) + "\n", encoding="utf-8")


def _write_export_json(rows: list[dict[str, Any]], out_json: Path) -> None:
    matrix: list[list[Any]] = [HEADERS]
    for r in rows:
        resume_cell = (
            f'=HYPERLINK("{r["resume_url"]}", "{r["resume_label"]}")'
            if r["resume_url"] and r["resume_url"].startswith("http")
            else (r["resume_label"] or "Pending tailor")
        )
        apply_cell = f'=HYPERLINK("{r["url"]}", "Apply")' if r["url"] else ""
        matrix.append(
            [
                r["id"],
                r["date"],
                r["company"],
                r["role"],
                r["location"],
                r["ctc"],
                r["exp"],
                r["fit"],
                r["status"],
                apply_cell,
                resume_cell,
                r["qa"],
                r["outreach"],
            ]
        )
    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(matrix, indent=2, ensure_ascii=False), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Build day-wise Excel sheet, JSON export, and digest markdown.")
    parser.add_argument("data_dir", help="Path to DATA_DIR (e.g. job-hunt/)")
    parser.add_argument("--date", default=str(dt.date.today()), help="Target date YYYY-MM-DD for digest")
    parser.add_argument("--xlsx", default=None, help="Output .xlsx path")
    parser.add_argument("--digest-md", default=None, help="Output digest markdown path")
    parser.add_argument("--export-json", default=None, help="Output 2D JSON matrix for gsheets")
    parser.add_argument("--drive-links", default=None, help="Optional JSON mapping pdf filename -> Drive URL")
    args = parser.parse_args()

    data_dir = Path(args.data_dir)
    drive_links: dict[str, str] = {}
    if args.drive_links and Path(args.drive_links).exists():
        drive_links = json.loads(Path(args.drive_links).read_text(encoding="utf-8"))

    rows = _build_rows(data_dir, drive_links)
    xlsx_path = Path(args.xlsx) if args.xlsx else data_dir / "daily" / "Job_Hunt_Daily.xlsx"
    digest_path = Path(args.digest_md) if args.digest_md else data_dir / "daily" / f"digest-{args.date}.md"

    _write_digest_md(rows, args.date, xlsx_path, digest_path)
    if HAS_OPENPYXL:
        _write_xlsx(rows, xlsx_path)
        print(f"Wrote XLSX: {xlsx_path} ({len(rows)} rows)")
    else:
        csv_fallback = xlsx_path.with_suffix(".csv")
        csv_fallback.parent.mkdir(parents=True, exist_ok=True)
        with csv_fallback.open("w", encoding="utf-8", newline="") as fh:
            writer = csv.writer(fh)
            writer.writerow(HEADERS)
            for r in rows:
                writer.writerow([
                    r["id"], r["date"], r["company"], r["role"], r["location"],
                    r["ctc"], r["exp"], r["fit"], r["status"], r["url"],
                    r["resume_url"] or r["resume_label"], r["qa"], r["outreach"],
                ])
        print(f"openpyxl unavailable; wrote CSV fallback: {csv_fallback} ({len(rows)} rows)")
    if args.export_json:
        _write_export_json(rows, Path(args.export_json))

    print(f"Wrote Digest: {digest_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
