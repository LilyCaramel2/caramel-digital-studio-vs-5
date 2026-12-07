#!/usr/bin/env python3
"""Fast repository governance checks for agent handoffs."""
from pathlib import Path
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
for marker in ("### Inspected", "### Validation", "### Next concrete action"):
    if marker not in log:
        raise SystemExit(f"handoff log missing marker: {marker}")

agents = (root / "AGENTS.md").read_text(encoding="utf-8")
for marker in ("Verified-action rule", "Branch and security hygiene", "Branch reports are evidence, not authority", "Issue #1 is the mandatory agent board for every repository batch"):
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
