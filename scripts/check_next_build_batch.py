#!/usr/bin/env python3
"""Check that the future Next.js batch stays separate from the static site."""
from __future__ import annotations

import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = (
    ROOT / "scripts" / "check_caramel_repo.py",
    ROOT / "AGENT_HANDOFF_LOG.md",
    ROOT / "NEXT_JS_CONNECTED_SYSTEMS_HANDOFF_2026-11-18.md",
    ROOT / "CARAMEL_OPERATING_SYSTEM_MODEL_ROUTING_SUMMARY_2026-11-25.md",
)
FORBIDDEN_STATIC_PATHS = (
    ROOT / "app",
    ROOT / "pages",
    ROOT / "next.config.js",
    ROOT / "next.config.mjs",
    ROOT / "package.json",
)


def main() -> int:
    missing = [str(path.relative_to(ROOT)) for path in REQUIRED if not path.exists()]
    framework_files = [str(path.relative_to(ROOT)) for path in FORBIDDEN_STATIC_PATHS if path.exists()]
    handoff = (ROOT / "AGENT_HANDOFF_LOG.md").read_text(encoding="utf-8")
    latest_stable_note = "latest stable" in handoff.lower() and "next.js" in handoff.lower()
    checker = subprocess.run(
        ["python3", str(ROOT / "scripts" / "check_caramel_repo.py"), "--json"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    try:
        checker_result = json.loads(checker.stdout)
    except json.JSONDecodeError:
        checker_result = {"passed": False, "raw": checker.stdout[-500:]}
    result = {
        "static_site_preserved": not framework_files,
        "required_future_batch_files_present": not missing,
        "latest_stable_release_check_recorded": latest_stable_note,
        "offline_repository_checker_passed": checker_result.get("passed", False),
        "missing": missing,
        "framework_files_found_in_static_repo": framework_files,
    }
    print(json.dumps(result, indent=2))
    return 0 if all(result[key] for key in (
        "static_site_preserved",
        "required_future_batch_files_present",
        "latest_stable_release_check_recorded",
        "offline_repository_checker_passed",
    )) else 1


if __name__ == "__main__":
    raise SystemExit(main())
