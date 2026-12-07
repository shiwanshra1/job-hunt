#!/usr/bin/env python3
"""Application pipeline tracker (CSV). Standard library only.

Usage:
  tracker.py init   FILE
  tracker.py add    FILE --company C --role R --url U [--source S] [--fit N] [--job-id ID]
                         [--status found] [--contact NAME] [--note TEXT]
  tracker.py update FILE (--url U | --id N) [--status S] [--note TEXT] [--contact NAME]
                         [--followup-days N] [--followup-date YYYY-MM-DD]
  tracker.py list   FILE [--status S[,S2]] [--active]
  tracker.py due    FILE [--date YYYY-MM-DD]     follow-ups due + stale applications
  tracker.py stats  FILE
Dates default to today. Output is plain text / markdown tables.
"""
import argparse
import csv
import datetime as dt
import os
import sys

FIELDS = ["id", "company", "role", "url", "source", "job_id", "fit", "status", "contact",
          "date_found", "date_applied", "last_update", "next_followup", "notes"]
STATUSES = ["found", "tailored", "referral_requested", "referred", "applied", "screening",
            "interview", "assignment", "offer", "accepted", "rejected", "withdrawn", "ghosted"]
ACTIVE = {"found", "tailored", "referral_requested", "referred", "applied", "screening",
          "interview", "assignment", "offer"}
WAITING = {"referral_requested", "referred", "applied", "screening", "interview", "assignment"}
POST_APPLY = {"referred", "applied", "screening", "interview", "assignment", "offer", "accepted", "rejected"}
STALE_DAYS = 21


def today():
    return dt.date.today().isoformat()


def load(path):
    if not os.path.exists(path):
        sys.exit(f"No tracker at {path}. Run: tracker.py init {path}")
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def save(path, rows):
    tmp = path + ".tmp"
    with open(tmp, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in FIELDS})
    os.replace(tmp, path)


def norm(u):
    return (u or "").strip().rstrip("/").split("?")[0].lower()


def find(rows, a):
    for r in rows:
        if (a.id and r["id"] == str(a.id)) or (a.url and norm(r["url"]) == norm(a.url)):
            return r
    return None


def check_status(s):
    if s and s not in STATUSES:
        sys.exit(f"Unknown status '{s}'. Use one of: {', '.join(STATUSES)}")


def add_note(r, note):
    if note:
        stamp = f"[{today()}] {note}"
        r["notes"] = f"{r['notes']} | {stamp}" if r.get("notes") else stamp


def table(rows, cols):
    if not rows:
        return "(none)"
    out = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for r in rows:
        out.append("| " + " | ".join((r.get(c, "") or "").replace("|", "/") for c in cols) + " |")
    return "\n".join(out)


def cmd_init(a):
    if os.path.exists(a.file):
        print(f"Tracker already exists: {a.file}")
        return
    os.makedirs(os.path.dirname(os.path.abspath(a.file)), exist_ok=True)
    save(a.file, [])
    print(f"Created {a.file}")


def cmd_add(a):
    check_status(a.status)
    rows = load(a.file)
    existing = find(rows, argparse.Namespace(id=None, url=a.url))
    if existing:
        print(f"Already tracked as #{existing['id']} ({existing['status']}): {existing['company']} – {existing['role']}")
        return
    nid = str(max([int(r["id"]) for r in rows if r["id"].isdigit()] + [0]) + 1)
    r = {"id": nid, "company": a.company, "role": a.role, "url": a.url, "source": a.source or "",
         "job_id": a.job_id or "", "fit": str(a.fit) if a.fit is not None else "",
         "status": a.status, "contact": a.contact or "", "date_found": today(),
         "date_applied": "", "last_update": today(), "next_followup": "", "notes": ""}
    add_note(r, a.note)
    rows.append(r)
    save(a.file, rows)
    print(f"Added #{nid}: {a.company} – {a.role} ({a.status})")


def cmd_update(a):
    check_status(a.status)
    rows = load(a.file)
    r = find(rows, a)
    if not r:
        sys.exit("No matching row (check --url or --id). Add it first with 'add'.")
    if a.status:
        r["status"] = a.status
        if a.status in POST_APPLY and not r["date_applied"]:
            r["date_applied"] = today()
        if a.status not in ACTIVE:
            r["next_followup"] = ""
    if a.contact:
        r["contact"] = a.contact
    if a.followup_date:
        r["next_followup"] = a.followup_date
    elif a.followup_days is not None:
        r["next_followup"] = (dt.date.today() + dt.timedelta(days=a.followup_days)).isoformat()
    add_note(r, a.note)
    r["last_update"] = today()
    save(a.file, rows)
    fu = f", follow up {r['next_followup']}" if r["next_followup"] else ""
    print(f"Updated #{r['id']}: {r['company']} – {r['role']} → {r['status']}{fu}")


def cmd_list(a):
    rows = load(a.file)
    if a.status:
        wanted = set(a.status.split(","))
        rows = [r for r in rows if r["status"] in wanted]
    if a.active:
        rows = [r for r in rows if r["status"] in ACTIVE]
    print(table(rows, ["id", "company", "role", "status", "fit", "date_applied", "next_followup", "contact", "url"]))


def cmd_due(a):
    rows = load(a.file)
    d = dt.date.fromisoformat(a.date) if a.date else dt.date.today()
    due = [r for r in rows if r["status"] in ACTIVE and r["next_followup"]
           and dt.date.fromisoformat(r["next_followup"]) <= d]
    stale = []
    for r in rows:
        if r["status"] in WAITING and r["last_update"]:
            age = (d - dt.date.fromisoformat(r["last_update"])).days
            if age >= STALE_DAYS:
                r = dict(r, days_silent=str(age))
                stale.append(r)
    print("## Follow-ups due")
    print(table(due, ["id", "company", "role", "status", "next_followup", "contact", "url"]))
    print(f"\n## No update in {STALE_DAYS}+ days (consider one last follow-up, then mark ghosted)")
    print(table(stale, ["id", "company", "role", "status", "days_silent", "url"]))


def cmd_stats(a):
    rows = load(a.file)
    counts = {s: 0 for s in STATUSES}
    for r in rows:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    applied_ever = [r for r in rows if r["date_applied"]]
    responded = [r for r in applied_ever if r["status"] in
                 {"screening", "interview", "assignment", "offer", "accepted", "rejected"}]
    interviews = [r for r in applied_ever if r["status"] in {"interview", "assignment", "offer", "accepted"}]
    week_ago = (dt.date.today() - dt.timedelta(days=7)).isoformat()
    this_week = [r for r in applied_ever if r["date_applied"] >= week_ago]
    print(f"Total tracked: {len(rows)}")
    print("By status: " + ", ".join(f"{k} {v}" for k, v in counts.items() if v))
    print(f"Applied: {len(applied_ever)} (last 7 days: {len(this_week)})")
    if applied_ever:
        print(f"Response rate: {100 * len(responded) // len(applied_ever)}% · "
              f"Interview rate: {100 * len(interviews) // len(applied_ever)}%")
    by_src = {}
    for r in applied_ever:
        s = r["source"] or "unknown"
        by_src.setdefault(s, [0, 0])
        by_src[s][0] += 1
        if r in responded:
            by_src[s][1] += 1
    if by_src:
        print("By source (applied → responses): " +
              ", ".join(f"{s} {v[0]}→{v[1]}" for s, v in sorted(by_src.items())))
    ref = [r for r in applied_ever if r["contact"]]
    if ref:
        rr = [r for r in ref if r in responded]
        print(f"With a referral/contact: {len(ref)} applied → {len(rr)} responses")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="cmd", required=True)
    s = sp.add_parser("init"); s.add_argument("file"); s.set_defaults(fn=cmd_init)
    s = sp.add_parser("add"); s.add_argument("file")
    s.add_argument("--company", required=True); s.add_argument("--role", required=True)
    s.add_argument("--url", required=True); s.add_argument("--source"); s.add_argument("--fit", type=int)
    s.add_argument("--job-id"); s.add_argument("--status", default="found"); s.add_argument("--contact")
    s.add_argument("--note"); s.set_defaults(fn=cmd_add)
    s = sp.add_parser("update"); s.add_argument("file"); s.add_argument("--url"); s.add_argument("--id")
    s.add_argument("--status"); s.add_argument("--note"); s.add_argument("--contact")
    s.add_argument("--followup-days", type=int); s.add_argument("--followup-date"); s.set_defaults(fn=cmd_update)
    s = sp.add_parser("list"); s.add_argument("file"); s.add_argument("--status")
    s.add_argument("--active", action="store_true"); s.set_defaults(fn=cmd_list)
    s = sp.add_parser("due"); s.add_argument("file"); s.add_argument("--date"); s.set_defaults(fn=cmd_due)
    s = sp.add_parser("stats"); s.add_argument("file"); s.set_defaults(fn=cmd_stats)
    a = p.parse_args()
    if a.cmd == "update" and not (a.url or a.id):
        p.error("update needs --url or --id")
    a.fn(a)


if __name__ == "__main__":
    main()
