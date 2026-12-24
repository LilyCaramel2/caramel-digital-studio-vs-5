#!/usr/bin/env python3
"""Fast repository governance checks for agent handoffs."""
from pathlib import Path
import re
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
required = [
    "AGENTS.md",
    "AGENT_SKILLS_INDEX.md",
    "AGENT_OPERATIONS_AND_TESTING.md",
    "AGENT_HANDOFF_LOG.md",
]
for name in required:
    path = root / name
    if not path.is_file():
        raise SystemExit(f"missing required agent file: {name}")

skills = sorted((root / ".agent-skills").glob("*/SKILL.md"))
if not skills:
    raise SystemExit("no repository skills found")
for path in skills:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n") or "\nname:" not in text or "\ndescription:" not in text:
        raise SystemExit(f"invalid skill frontmatter: {path.relative_to(root)}")

log = (root / "AGENT_HANDOFF_LOG.md").read_text(encoding="utf-8")
lines = log.splitlines()
if not log.startswith("# Caramel Digital Studio — Agent Handoff Log"):
    raise SystemExit("handoff log missing canonical title")
if "durable coordination log" not in log or "Add a dated entry after each meaningful" not in log:
    raise SystemExit("handoff log missing operating rules")
dated_entries = re.findall(r"^## \d{4}-\d{2}-\d{2} — .+$", log, flags=re.MULTILINE)
if len(lines) < 900 or len(dated_entries) < 10:
    raise SystemExit(
        f"handoff log content integrity failed: {len(lines)} lines, {len(dated_entries)} dated entries"
    )
for marker in ("### Inspected", "### Validation", "### Next concrete action"):
    if marker not in log:
        raise SystemExit(f"handoff log missing marker: {marker}")

# A commit must not shorten an established handoff history. This catches the
# regression that marker-only checks missed while remaining safe on a first
# commit or a checkout without a readable parent blob.
try:
    parent_log = subprocess.check_output(
        ["git", "show", "HEAD^:AGENT_HANDOFF_LOG.md"], cwd=root, text=True, stderr=subprocess.DEVNULL
    )
except (subprocess.CalledProcessError, FileNotFoundError):
    parent_log = ""
if parent_log and len(lines) < len(parent_log.splitlines()):
    raise SystemExit(
        f"handoff log deletion detected: {len(parent_log.splitlines())} parent lines -> {len(lines)} current lines"
    )

agents = (root / "AGENTS.md").read_text(encoding="utf-8")
for marker in ("Verified-action rule", "Append-only handoff integrity", "Branch and security hygiene", "Branch reports are evidence, not authority", "Issue #1 is the mandatory agent board for every repository batch"):
    if marker not in agents:
        raise SystemExit(f"AGENTS.md missing control: {marker}")

workflow = (root / ".github/workflows/agent-governance-audit.yml").read_text(encoding="utf-8")
for marker in ("check_branch_hygiene.py", "github/codeql-action/init@v4", "github/codeql-action/analyze@v4"):
    if marker not in workflow:
        raise SystemExit(f"governance workflow missing control: {marker}")

for name in ("index.html", "pricing.html", "start.html", "styles.css", "script.js"):
    if not (root / name).is_file():
        raise SystemExit(f"missing expected public source: {name}")

print(f"agent governance passed: {len(skills)} skills, {len(required)} required agent files")
