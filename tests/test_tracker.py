"""Tests for tracker.py CLI and CSV persistence."""

from __future__ import annotations

import csv
import importlib.util
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
TRACKER_SCRIPT = REPO_ROOT / "skills" / "tracker" / "scripts" / "tracker.py"

spec = importlib.util.spec_from_file_location("tracker", TRACKER_SCRIPT)
assert spec and spec.loader
tracker_mod = importlib.util.module_from_spec(spec)
sys.modules["tracker"] = tracker_mod
spec.loader.exec_module(tracker_mod)


def test_tracker_lifecycle_and_reports(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    csv_file = tmp_path / "tracker.csv"

    assert tracker_mod.main(["init", str(csv_file)]) == 0
    assert csv_file.exists()

    # Add two jobs and verify duplicate URL deduplication
    assert (
        tracker_mod.main(
            [
                "add",
                str(csv_file),
                "--company",
                "FinPulse",
                "--role",
                "Applied AI Engineer",
                "--url",
                "https://jobs.example.com/finpulse/123/",
                "--source",
                "lever",
                "--fit",
                "88",
                "--job-id",
                "FP-123",
                "--contact",
                "Rohan Verma",
            ]
        )
        == 0
    )
    capsys.readouterr()

    # Same URL without trailing slash + query string should dedupe
    assert (
        tracker_mod.main(
            [
                "add",
                str(csv_file),
                "--company",
                "FinPulse",
                "--role",
                "Applied AI Engineer",
                "--url",
                "https://jobs.example.com/finpulse/123?utm_source=board",
            ]
        )
        == 0
    )
    dup_out = capsys.readouterr().out
    assert "Already tracked as #1" in dup_out

    assert (
        tracker_mod.main(
            [
                "add",
                str(csv_file),
                "--company",
                "KitePay",
                "--role",
                "ML Engineer",
                "--url",
                "https://jobs.example.com/kitepay/456",
                "--source",
                "instahyre",
                "--fit",
                "82",
            ]
        )
        == 0
    )
    capsys.readouterr()

    # Update #1 to applied (auto-populates date_applied) with follow-up date in the past
    assert (
        tracker_mod.main(
            [
                "update",
                str(csv_file),
                "--id",
                "1",
                "--status",
                "applied",
                "--followup-date",
                "2026-12-01",
                "--note",
                "submitted via Lever",
            ]
        )
        == 0
    )
    capsys.readouterr()

    # Update #2 to interview
    assert (
        tracker_mod.main(
            [
                "update",
                str(csv_file),
                "--url",
                "https://jobs.example.com/kitepay/456",
                "--status",
                "interview",
                "--followup-days",
                "3",
            ]
        )
        == 0
    )
    capsys.readouterr()

    # Make row #2 appear silent for 25 days to test stale detection
    rows = tracker_mod.read_rows(csv_file)
    rows[1]["last_update"] = "2026-11-10"
    tracker_mod.write_rows(csv_file, rows)

    assert tracker_mod.main(["due", str(csv_file), "--date", "2026-12-08"]) == 0
    due_out = capsys.readouterr().out
    assert "FinPulse" in due_out
    assert "KitePay" in due_out
    assert "28" in due_out

    assert tracker_mod.main(["stats", str(csv_file)]) == 0
    stats_out = capsys.readouterr().out
    assert "Total tracked: 2" in stats_out
    assert "Applied: 2" in stats_out
    assert "Response rate: 50%" in stats_out
    assert "Interview rate: 50%" in stats_out
    assert "With a referral/contact: 1 applied" in stats_out

    # Terminal status clears next_followup
    assert tracker_mod.main(["update", str(csv_file), "--id", "1", "--status", "rejected"]) == 0
    with csv_file.open("r", encoding="utf-8", newline="") as handle:
        saved = list(csv.DictReader(handle))
    assert saved[0]["next_followup"] == ""
