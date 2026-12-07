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

for name in ("index.html", "pricing.html", "start.html", "styles.css", "script.js"):
    if not (root / name).is_file():
        raise SystemExit(f"missing expected public source: {name}")

print(f"agent governance passed: {len(skills)} skills, {len(required)} required agent files")
