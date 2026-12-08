# Changelog

## 0.3.0 — 2026-12-08
Dual-platform support (Antigravity + Claude), clean codebase rewrite, and automated test coverage.

### Added
- **Native Antigravity plugin support:** root `plugin.json`, `assets/logo.svg`, `rules/AGENTS.md`, and Antigravity-compatible `agents/source-scout.md`.
- **Platform-agnostic skill workflows:** updated `browser.md`, `job-alerts`, `find-jobs`, `apply`, `setup`, `cover-letter`, `referral-scan`, and `tracker` to work natively with Antigravity (`browser` subagent, `schedule`, `invoke_subagent`, `ask_question`, `search_web`) as well as Claude Code / Claude Desktop.
- **ReportLab A4 PDF fallback** in `build_resume.py` and `build_letter.py` so PDF generation succeeds even when LibreOffice is not installed.
- **`pypdf` layout-vs-stream reading order check** in `ats_check.py` so reading-order inversions are detected even when `pdftotext` is unavailable.
- **Comprehensive `pytest` suite** under `tests/` verifying resume generation, ATS failure checks, cover letters, tracker CLI commands, and plugin/skill metadata.

### Changed
- Rewrote `build_resume.py`, `ats_check.py`, `build_letter.py`, `tracker.py`, shared references, and all 8 skills from scratch as clean, typed, original implementations authored for Job Hunt India.
- Updated `LICENSE` and `README.md` with standalone MIT attribution to Shiwansh Rai.

## 0.2.0 — 2026-12-07
Lessons from the first real run (one candidate, one afternoon, 5 jobs, 1 submitted).

### Added
- **job-alerts skill** and self-contained `alert-prompt.md` template.
- **ATS reading-order check** across parsers to catch designer PDFs with detached bullets.
- **Experience display rule** (`experience_display`, `remote_roles` in profile).
- **Expected CTC policy** (`market` vs `fixed`) and total vs fixed separation.
- **Email account check** in setup and draft-only cold-email workflow.

## 0.1.0
Initial release: setup, find-jobs, tailor-resume, cover-letter, apply, referral-scan, tracker, source-scout agent.
