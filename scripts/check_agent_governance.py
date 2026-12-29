#!/usr/bin/env python3
"""Fast repository governance checks for the owner-controlled CDS V5 repository."""
from pathlib import Path
import re
import subprocess

root = Path(__file__).resolve().parents[1]
required = ["AGENTS.md", "AGENT_SKILLS_INDEX.md", "AGENT_OPERATIONS_AND_TESTING.md", "AGENT_HANDOFF_LOG.md"]
for name in required:
    if not (root / name).is_file():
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
dated = re.findall(r"^## \d{4}-\d{2}-\d{2} — .+$", log, flags=re.MULTILINE)
if len(lines) < 900 or len(dated) < 10:
    raise SystemExit(f"handoff log content integrity failed: {len(lines)} lines, {len(dated)} dated entries")
for marker in ("### Inspected", "### Validation", "### Next concrete action"):
    if marker not in log:
        raise SystemExit(f"handoff log missing marker: {marker}")
try:
    parent = subprocess.check_output(["git", "show", "HEAD^:AGENT_HANDOFF_LOG.md"], cwd=root, text=True, stderr=subprocess.DEVNULL)
except (subprocess.CalledProcessError, FileNotFoundError):
    parent = ""
if parent and len(lines) < len(parent.splitlines()):
    raise SystemExit("handoff log deletion detected")

agents = (root / "AGENTS.md").read_text(encoding="utf-8")
for marker in ("Verified-action rule", "Append-only handoff integrity", "Branch and security hygiene", "Branch reports are evidence, not authority", "Issue #1 is the mandatory agent board for every repository batch", "Sole owner and approval model", "Do not invent stakeholder review"):
    if marker not in agents:
        raise SystemExit(f"AGENTS.md missing control: {marker}")
workflow = (root / ".github/workflows/agent-governance-audit.yml").read_text(encoding="utf-8")
for marker in ("check_branch_hygiene.py", "github/codeql-action/init@v4", "github/codeql-action/analyze@v4"):
    if marker not in workflow:
        raise SystemExit(f"governance workflow missing control: {marker}")

routes = {
    "index.html": "https://www.carameldigitalstudio.cc/",
    "capabilities.html": "https://www.carameldigitalstudio.cc/capabilities.html",
    "pricing.html": "https://www.carameldigitalstudio.cc/pricing.html",
    "start.html": "https://www.carameldigitalstudio.cc/start.html",
    "work.html": "https://www.carameldigitalstudio.cc/work.html",
    "payment.html": "https://www.carameldigitalstudio.cc/payment.html",
    "privacy.html": "https://www.carameldigitalstudio.cc/privacy.html",
    "cookies.html": "https://www.carameldigitalstudio.cc/cookies.html",
}
for name in routes:
    if not (root / name).is_file():
        raise SystemExit(f"missing active public source: {name}")
public = "\n".join((root / n).read_text(encoding="utf-8", errors="ignore") for n in routes)
for marker in ("South Africa", "South African", "en-ZA", "Capitec", "PayFast", "Google Pay", "ZAR"):
    if marker.lower() not in public.lower():
        raise SystemExit(f"V5 South African identity marker missing: {marker}")
for marker in (r"\bWise\b", r"\bGBP\b", r"\bUSD\b", r"\bEUR\b", r"\ben-GB\b", r"\ben-US\b", r"stripe\.com", r"paypal\.me", r"\[OWNER_WISE_REFERRAL_LINK\]"):
    if re.search(marker, public, flags=re.IGNORECASE):
        raise SystemExit(f"V5 active source contains crossover or unsafe marker: {marker}")
for name in routes:
    text = (root / name).read_text(encoding="utf-8", errors="ignore")
    if 'lang="en-ZA"' not in text:
        raise SystemExit(f"V5 route missing en-ZA locale: {name}")
    if text.count("<h1") != 1:
        raise SystemExit(f"SEO control failed: {name} must contain exactly one H1")
    if not re.search(r"<title>.*?</title>", text, re.I | re.S) or not re.search(r'<meta name="description"', text, re.I):
        raise SystemExit(f"SEO control failed: {name} missing title or description")
    for marker in ("<link rel=\"canonical\"", '<meta property="og:type"', '<meta property="og:url"', '<meta property="og:title"', '<meta property="og:description"', '<meta property="og:image"', 'class="skip-link"', 'id="main-content"'):
        if marker not in text:
            raise SystemExit(f"route control failed: {name} missing {marker}")
    if 'href="privacy.html"' not in text or 'href="cookies.html"' not in text:
        raise SystemExit(f"compliance control failed: {name}")

css = (root / "styles.css").read_text(encoding="utf-8")
for token in ("#0B1424", "#F3B6C7", "#FCE78B", "#A9E59A"):
    if token not in css and token not in public:
        raise SystemExit(f"approved V5 brand token missing: {token}")
pricing = (root / "pricing.html").read_text(encoding="utf-8")
for price in ("R1,750", "R3,500", "R5,200", "R8,500", "R17,500", "R450", "R900", "R1,500"):
    if price not in pricing:
        raise SystemExit(f"South African ZAR pricing ladder missing value: {price}")
payment = (root / "payment.html").read_text(encoding="utf-8")
for marker in ("Capitec", "Google Pay", "PayFast", "owner-controlled"):
    if marker not in payment:
        raise SystemExit(f"payment route control failed: {marker}")
for marker in ("stripe.com", "paypal.me", "access_key"):
    if marker.lower() in payment.lower():
        raise SystemExit(f"payment safety control failed: {marker}")

sitemap = (root / "sitemap.xml").read_text(encoding="utf-8")
for canonical in routes.values():
    if canonical not in sitemap:
        raise SystemExit(f"sitemap missing active V5 route: {canonical}")
for archived in ("/us.html", "/eu.html"):
    if archived in sitemap:
        raise SystemExit(f"archived V5 route remains in sitemap: {archived}")
if not (root / "robots.txt").is_file():
    raise SystemExit("robots.txt missing")

print(f"agent governance passed: {len(skills)} skills, {len(routes)} active V5 routes, South African identity/payment lock passed")
