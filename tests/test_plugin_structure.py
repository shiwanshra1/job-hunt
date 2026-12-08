"""Structural validation tests for Antigravity and Claude plugin metadata."""

from __future__ import annotations

import json
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]

ANTIGRAVITY_ALLOWED_PLUGIN_KEYS = {
    "name",
    "description",
    "logo",
    "suggestedPrompts",
    "displayName",
    "version",
    "author",
    "homepage",
    "repository",
    "disabled",
}

EXPECTED_SKILLS = (
    "apply",
    "cover-letter",
    "find-jobs",
    "job-alerts",
    "referral-scan",
    "setup",
    "tailor-resume",
    "tracker",
)


def _parse_frontmatter(text: str) -> dict[str, str]:
    match = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.DOTALL)
    assert match, "Missing YAML frontmatter"
    data: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" in line and not line.startswith((" ", "\t", "-")):
            key, val = line.split(":", 1)
            data[key.strip()] = val.strip().strip('"').strip("'")
    return data


def test_antigravity_manifest_valid() -> None:
    manifest_path = REPO_ROOT / "plugin.json"
    assert manifest_path.exists()
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    assert manifest["name"] == "job-hunt-india"
    assert set(manifest.keys()).issubset(ANTIGRAVITY_ALLOWED_PLUGIN_KEYS)
    assert len(manifest.get("suggestedPrompts", [])) <= 3
    logo_path = REPO_ROOT / manifest["logo"]
    assert logo_path.exists()


def test_claude_manifests_valid() -> None:
    claude_plugin = json.loads((REPO_ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    claude_market = json.loads((REPO_ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
    assert claude_plugin["name"] == "job-hunt-india"
    assert claude_market["plugins"][0]["name"] == "job-hunt-india"


def test_rules_and_agent_valid() -> None:
    agents_md = (REPO_ROOT / "rules" / "AGENTS.md").read_text(encoding="utf-8")
    assert not agents_md.lstrip().startswith("---"), "Plugin rules/AGENTS.md must not have YAML frontmatter"

    scout_text = (REPO_ROOT / "agents" / "source-scout.md").read_text(encoding="utf-8")
    fm = _parse_frontmatter(scout_text)
    assert fm["name"] == "source-scout"
    assert fm["subagent"] == "true"


def test_all_skills_valid() -> None:
    for skill_name in EXPECTED_SKILLS:
        skill_file = REPO_ROOT / "skills" / skill_name / "SKILL.md"
        assert skill_file.exists(), f"Missing {skill_file}"
        fm = _parse_frontmatter(skill_file.read_text(encoding="utf-8"))
        assert fm.get("name") == skill_name
        desc = fm.get("description", "")
        assert desc, f"Empty description in {skill_name}"
        assert "<" not in desc and ">" not in desc, f"Angle brackets disallowed in {skill_name} description"


def test_clean_standalone_attribution() -> None:
    forbidden = re.compile(r"\b(" + "om" + "kar|" + "cha" + "van|" + "profi" + "ciently)\b", re.IGNORECASE)
    for file_path in REPO_ROOT.rglob("*"):
        if not file_path.is_file() or ".git" in file_path.parts or "__pycache__" in file_path.parts:
            continue
        if file_path.suffix.lower() in {".md", ".py", ".json", ".svg", ".txt", ""}:
            content = file_path.read_text(encoding="utf-8", errors="ignore")
            assert not forbidden.search(content), f"Found legacy attribution in {file_path}"
