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

# V5 identity and brand lock. Historical handoff evidence is intentionally excluded.
public_names = ("index.html", "capabilities.html", "pricing.html", "start.html", "work.html", "styles.css", "script.js")
public_text = "\n".join((root / name).read_text(encoding="utf-8", errors="ignore") for name in public_names)
for marker in ("South Africa", "South African", "Cape Town", "Fish Hoek", "en-ZA", "Capitec", "Mukuru", "+27", "wa.me/277", ".co.za"):
    if marker.lower() in public_text.lower():
        raise SystemExit(f"V5 public source contains prohibited V3/local marker: {marker}")
for name in ("index.html", "capabilities.html", "pricing.html", "start.html", "work.html"):
    if 'lang="en-GB"' not in (root / name).read_text(encoding="utf-8"):
        raise SystemExit(f"V5 route missing en-GB locale: {name}")
css_text = (root / "styles.css").read_text(encoding="utf-8")
if "#0B1424" not in css_text or "#030508" in css_text:
    raise SystemExit("V5 lapis-blue token regression detected")
for token in ("#F3B6C7", "#FCE78B", "#A9E59A"):
    if token not in css_text and token not in public_text:
        raise SystemExit(f"V5 approved brand token missing: {token}")
active_rules = "\n".join((root / name).read_text(encoding="utf-8", errors="ignore") for name in ("AGENTS.md", "AGENT_OPERATIONS_AND_TESTING.md", "AGENT_LANGUAGE_PROTOCOL.md", ".agent-skills/caramel-digital-studio/SKILL.md", ".agent-skills/portfolio-page-build/SKILL.md", "docs/caramel/V3-V5-SEO-MIGRATION-CHECKLIST-AND-CONTENT-SCHEDULE.md"))
for marker in ("South Africa", "South African", "Cape Town", "Fish Hoek", "en-ZA", "Capitec", "Mukuru"):
    if marker.lower() in active_rules.lower():
        raise SystemExit(f"active V5 guidance contains prohibited V3/local marker: {marker}")
for marker in ("V3", "UK-facing and international", "#0B1424", "USD, GBP, and EUR"):
    if marker not in active_rules:
        raise SystemExit(f"active V5 guidance missing separation/brand control: {marker}")

print(f"agent governance passed: {len(skills)} skills, {len(required)} required agent files; V5 identity and brand lock passed")
