#!/usr/bin/env python3
"""CSV-backed job application pipeline tracker (Python standard library only).

Usage:
    tracker.py init   FILE
    tracker.py add    FILE --company C --role R --url U [--source S] [--fit N] [--job-id ID]
                           [--status found] [--contact NAME] [--note TEXT]
    tracker.py update FILE (--url U | --id N) [--status S] [--note TEXT] [--contact NAME]
                           [--followup-days N] [--followup-date YYYY-MM-DD]
    tracker.py list   FILE [--status S[,S2]] [--active]
    tracker.py due    FILE [--date YYYY-MM-DD]
    tracker.py stats  FILE
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import os
import sys
from pathlib import Path
from typing import Sequence

CSV_COLUMNS = (
    "id",
    "company",
    "role",
    "url",
    "source",
    "job_id",
    "fit",
    "status",
    "contact",
    "date_found",
    "date_applied",
    "last_update",
    "next_followup",
    "notes",
)

ALL_STATUSES = (
    "found",
    "tailored",
    "referral_requested",
    "referred",
    "applied",
    "screening",
    "interview",
    "assignment",
    "offer",
    "accepted",
    "rejected",
    "withdrawn",
    "ghosted",
)

ACTIVE_STATUSES = frozenset(
    {
        "found",
        "tailored",
        "referral_requested",
        "referred",
        "applied",
        "screening",
        "interview",
        "assignment",
        "offer",
    }
)
WAITING_STATUSES = frozenset(
    {"referral_requested", "referred", "applied", "screening", "interview", "assignment"}
)
APPLIED_STAGE_STATUSES = frozenset(
    {"referred", "applied", "screening", "interview", "assignment", "offer", "accepted", "rejected"}
)
RESPONDED_STATUSES = frozenset(
    {"screening", "interview", "assignment", "offer", "accepted", "rejected"}
)
INTERVIEW_STATUSES = frozenset({"interview", "assignment", "offer", "accepted"})
STALE_THRESHOLD_DAYS = 21


def iso_today() -> str:
    return dt.date.today().isoformat()


def normalize_url(url: str | None) -> str:
    return (url or "").strip().rstrip("/").split("?")[0].lower()


def validate_status(status: str | None) -> None:
    if status and status not in ALL_STATUSES:
        sys.exit(f"Unknown status '{status}'. Valid values: {', '.join(ALL_STATUSES)}")


def read_rows(csv_path: Path) -> list[dict[str, str]]:
    if not csv_path.exists():
        sys.exit(f"No tracker at {csv_path}. Run: tracker.py init {csv_path}")
    with csv_path.open("r", newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


import time


def write_rows(csv_path: Path, rows: Sequence[dict[str, str]]) -> None:
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    temp_path = csv_path.with_name(f"{csv_path.name}.tmp")
    with temp_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(CSV_COLUMNS))
        writer.writeheader()
        for row in rows:
            writer.writerow({col: row.get(col, "") for col in CSV_COLUMNS})
    for attempt in range(5):
        try:
            os.replace(temp_path, csv_path)
            return
        except PermissionError:
            if attempt < 4:
                time.sleep(0.15)
            else:
                with csv_path.open("w", newline="", encoding="utf-8") as handle:
                    writer = csv.DictWriter(handle, fieldnames=list(CSV_COLUMNS))
                    writer.writeheader()
                    for row in rows:
                        writer.writerow({col: row.get(col, "") for col in CSV_COLUMNS})
                temp_path.unlink(missing_ok=True)


def locate_row(
    rows: Sequence[dict[str, str]],
    *,
    row_id: str | None = None,
    url: str | None = None,
) -> dict[str, str] | None:
    target_url = normalize_url(url)
    for row in rows:
        if row_id and row.get("id") == str(row_id):
            return row
        if url and normalize_url(row.get("url")) == target_url:
            return row
    return None


def append_timestamped_note(row: dict[str, str], note: str | None) -> None:
    if not note:
        return
    entry = f"[{iso_today()}] {note}"
    existing = row.get("notes", "")
    row["notes"] = f"{existing} | {entry}" if existing else entry


def format_markdown_table(rows: Sequence[dict[str, str]], columns: Sequence[str]) -> str:
    if not rows:
        return "(none)"
    lines = [
        "| " + " | ".join(columns) + " |",
        "|" + "---|" * len(columns),
    ]
    for row in rows:
        cells = [(row.get(col, "") or "").replace("|", "/") for col in columns]
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def handle_init(args: argparse.Namespace) -> None:
    path = Path(args.file)
    if path.exists():
        print(f"Tracker already exists: {path}")
        return
    write_rows(path, [])
    print(f"Created {path}")


def handle_add(args: argparse.Namespace) -> None:
    validate_status(args.status)
    path = Path(args.file)
    rows = read_rows(path)

    duplicate = locate_row(rows, url=args.url)
    if duplicate:
        print(
            f"Already tracked as #{duplicate['id']} ({duplicate['status']}): "
            f"{duplicate['company']} – {duplicate['role']}"
        )
        return

    next_num = max((int(r["id"]) for r in rows if r.get("id", "").isdigit()), default=0) + 1
    today_str = iso_today()
    row = {
        "id": str(next_num),
        "company": args.company,
        "role": args.role,
        "url": args.url,
        "source": args.source or "",
        "job_id": args.job_id or "",
        "fit": str(args.fit) if args.fit is not None else "",
        "status": args.status,
        "contact": args.contact or "",
        "date_found": today_str,
        "date_applied": today_str if args.status in APPLIED_STAGE_STATUSES else "",
        "last_update": today_str,
        "next_followup": "",
        "notes": "",
    }
    append_timestamped_note(row, args.note)
    rows.append(row)
    write_rows(path, rows)
    print(f"Added #{next_num}: {args.company} – {args.role} ({args.status})")


def handle_update(args: argparse.Namespace) -> None:
    validate_status(args.status)
    path = Path(args.file)
    rows = read_rows(path)
    row = locate_row(rows, row_id=args.id, url=args.url)
    if row is None:
        sys.exit("No matching row (check --url or --id). Add it first with 'add'.")

    today_str = iso_today()
    if args.status:
        row["status"] = args.status
        if args.status in APPLIED_STAGE_STATUSES and not row.get("date_applied"):
            row["date_applied"] = today_str
        if args.status not in ACTIVE_STATUSES:
            row["next_followup"] = ""

    if args.contact:
        row["contact"] = args.contact
    if args.followup_date:
        row["next_followup"] = args.followup_date
    elif args.followup_days is not None:
        row["next_followup"] = (dt.date.today() + dt.timedelta(days=args.followup_days)).isoformat()

    append_timestamped_note(row, args.note)
    row["last_update"] = today_str
    write_rows(path, rows)

    followup_note = f", follow up {row['next_followup']}" if row["next_followup"] else ""
    print(f"Updated #{row['id']}: {row['company']} – {row['role']} → {row['status']}{followup_note}")


def handle_list(args: argparse.Namespace) -> None:
    rows = read_rows(Path(args.file))
    if args.status:
        wanted = {item.strip() for item in args.status.split(",") if item.strip()}
        rows = [row for row in rows if row.get("status") in wanted]
    if args.active:
        rows = [row for row in rows if row.get("status") in ACTIVE_STATUSES]

    cols = ("id", "company", "role", "status", "fit", "date_applied", "next_followup", "contact", "url")
    print(format_markdown_table(rows, cols))


def handle_due(args: argparse.Namespace) -> None:
    rows = read_rows(Path(args.file))
    ref_date = dt.date.fromisoformat(args.date) if args.date else dt.date.today()

    due_rows = [
        row
        for row in rows
        if row.get("status") in ACTIVE_STATUSES
        and row.get("next_followup")
        and dt.date.fromisoformat(row["next_followup"]) <= ref_date
    ]

    stale_rows: list[dict[str, str]] = []
    for row in rows:
        if row.get("status") in WAITING_STATUSES and row.get("last_update"):
            silent_days = (ref_date - dt.date.fromisoformat(row["last_update"])).days
            if silent_days >= STALE_THRESHOLD_DAYS:
                stale_rows.append({**row, "days_silent": str(silent_days)})

    print("## Follow-ups due")
    print(
        format_markdown_table(
            due_rows,
            ("id", "company", "role", "status", "next_followup", "contact", "url"),
        )
    )
    print(
        f"\n## No update in {STALE_THRESHOLD_DAYS}+ days "
        "(consider one last follow-up, then mark ghosted)"
    )
    print(format_markdown_table(stale_rows, ("id", "company", "role", "status", "days_silent", "url")))


def handle_stats(args: argparse.Namespace) -> None:
    rows = read_rows(Path(args.file))
    counts = {status: 0 for status in ALL_STATUSES}
    for row in rows:
        status = row.get("status", "")
        counts[status] = counts.get(status, 0) + 1

    applied = [row for row in rows if row.get("date_applied")]
    responded = [row for row in applied if row.get("status") in RESPONDED_STATUSES]
    interviews = [row for row in applied if row.get("status") in INTERVIEW_STATUSES]
    week_cutoff = (dt.date.today() - dt.timedelta(days=7)).isoformat()
    recent_applied = [row for row in applied if row.get("date_applied", "") >= week_cutoff]

    print(f"Total tracked: {len(rows)}")
    print("By status: " + ", ".join(f"{k} {v}" for k, v in counts.items() if v))
    print(f"Applied: {len(applied)} (last 7 days: {len(recent_applied)})")
    if applied:
        resp_pct = (100 * len(responded)) // len(applied)
        int_pct = (100 * len(interviews)) // len(applied)
        print(f"Response rate: {resp_pct}% · Interview rate: {int_pct}%")

    source_totals: dict[str, list[int]] = {}
    for row in applied:
        src = row.get("source") or "unknown"
        bucket = source_totals.setdefault(src, [0, 0])
        bucket[0] += 1
        if row.get("status") in RESPONDED_STATUSES:
            bucket[1] += 1

    if source_totals:
        summary = ", ".join(f"{src} {vals[0]}→{vals[1]}" for src, vals in sorted(source_totals.items()))
        print(f"By source (applied → responses): {summary}")

    referrals = [row for row in applied if row.get("contact")]
    if referrals:
        ref_resp = [row for row in referrals if row.get("status") in RESPONDED_STATUSES]
        print(f"With a referral/contact: {len(referrals)} applied → {len(ref_resp)} responses")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_init = sub.add_parser("init")
    p_init.add_argument("file")
    p_init.set_defaults(fn=handle_init)

    p_add = sub.add_parser("add")
    p_add.add_argument("file")
    p_add.add_argument("--company", required=True)
    p_add.add_argument("--role", required=True)
    p_add.add_argument("--url", required=True)
    p_add.add_argument("--source")
    p_add.add_argument("--fit", type=int)
    p_add.add_argument("--job-id")
    p_add.add_argument("--status", default="found")
    p_add.add_argument("--contact")
    p_add.add_argument("--note")
    p_add.set_defaults(fn=handle_add)

    p_upd = sub.add_parser("update")
    p_upd.add_argument("file")
    p_upd.add_argument("--url")
    p_upd.add_argument("--id")
    p_upd.add_argument("--status")
    p_upd.add_argument("--note")
    p_upd.add_argument("--contact")
    p_upd.add_argument("--followup-days", type=int)
    p_upd.add_argument("--followup-date")
    p_upd.set_defaults(fn=handle_update)

    p_list = sub.add_parser("list")
    p_list.add_argument("file")
    p_list.add_argument("--status")
    p_list.add_argument("--active", action="store_true")
    p_list.set_defaults(fn=handle_list)

    p_due = sub.add_parser("due")
    p_due.add_argument("file")
    p_due.add_argument("--date")
    p_due.set_defaults(fn=handle_due)

    p_stats = sub.add_parser("stats")
    p_stats.add_argument("file")
    p_stats.set_defaults(fn=handle_stats)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.cmd == "update" and not (args.url or args.id):
        parser.error("update needs --url or --id")
    args.fn(args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
