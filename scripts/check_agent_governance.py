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
for marker in ("Verified-action rule", "Append-only handoff integrity", "Branch and security hygiene", "Branch reports are evidence, not authority", "Issue #1 is the mandatory agent board for every repository batch", "Sole owner and approval model", "Do not invent stakeholder review"):
    if marker not in agents:
        raise SystemExit(f"AGENTS.md missing control: {marker}")

workflow = (root / ".github/workflows/agent-governance-audit.yml").read_text(encoding="utf-8")
for marker in ("check_branch_hygiene.py", "github/codeql-action/init@v4", "github/codeql-action/analyze@v4"):
    if marker not in workflow:
        raise SystemExit(f"governance workflow missing control: {marker}")

for name in ("index.html", "pricing.html", "us.html", "start.html", "styles.css", "script.js"):
    if not (root / name).is_file():
        raise SystemExit(f"missing expected public source: {name}")

# V5 identity and brand lock. Historical handoff evidence is intentionally excluded.
public_names = ("index.html", "capabilities.html", "pricing.html", "us.html", "eu.html", "start.html", "work.html", "payment.html", "privacy.html", "cookies.html", "styles.css", "script.js")
public_text = "\n".join((root / name).read_text(encoding="utf-8", errors="ignore") for name in public_names)
for marker in ("South Africa", "South African", "Cape Town", "Fish Hoek", "en-ZA", "Capitec", "Mukuru", "+27", "wa.me/277", ".co.za"):
    if marker.lower() in public_text.lower():
        raise SystemExit(f"V5 public source contains prohibited V3/local marker: {marker}")
for marker in ("str" + "ipe.com", "js." + "str" + "ipe", "checkout." + "str" + "ipe", "pay" + "pal.me", "[OWNER_WISE_REFERRAL_LINK]"):
    if marker.lower() in public_text.lower():
        raise SystemExit(f"payment safety control failed: public source contains prohibited payment implementation marker: {marker}")
locale_routes = {"index.html": "en-GB", "capabilities.html": "en-GB", "pricing.html": "en-GB", "us.html": "en-US", "eu.html": "en-GB", "start.html": "en-GB", "work.html": "en-GB", "payment.html": "en-GB", "privacy.html": "en-GB", "cookies.html": "en-GB"}
for name, locale in locale_routes.items():
    if f'lang="{locale}"' not in (root / name).read_text(encoding="utf-8"):
        raise SystemExit(f"V5 route missing {locale} locale: {name}")
css_text = (root / "styles.css").read_text(encoding="utf-8")
if "#0B1424" not in css_text or "#030508" in css_text:
    raise SystemExit("V5 lapis-blue token regression detected")
for token in ("#F3B6C7", "#FCE78B", "#A9E59A"):
    if token not in css_text and token not in public_text:
        raise SystemExit(f"V5 approved brand token missing: {token}")
retired_seo = root / "docs/caramel/V3-V5-SEO-MIGRATION-CHECKLIST-AND-CONTENT-SCHEDULE.md"
if retired_seo.exists():
    raise SystemExit("retired V3/V5 SEO checklist still exists; use current AGENTS.md SEO controls")
if "V3-V5-SEO-MIGRATION-CHECKLIST-AND-CONTENT-SCHEDULE.md" in (root / "AGENT_SKILLS_INDEX.md").read_text(encoding="utf-8"):
    raise SystemExit("skills index still links to retired SEO checklist")
active_rules = "\n".join((root / name).read_text(encoding="utf-8", errors="ignore") for name in ("AGENTS.md", "AGENT_OPERATIONS_AND_TESTING.md", "AGENT_LANGUAGE_PROTOCOL.md", ".agent-skills/caramel-digital-studio/SKILL.md", ".agent-skills/portfolio-page-build/SKILL.md"))
for marker in ("South Africa", "South African", "Cape Town", "Fish Hoek", "en-ZA", "Capitec", "Mukuru"):
    if marker.lower() in active_rules.lower():
        raise SystemExit(f"active V5 guidance contains prohibited V3/local marker: {marker}")
for marker in ("V3", "UK-facing and international", "#0B1424", "GBP-led", "USD-led", "## Current SEO controls", "unresolved placeholder"):
    if marker not in active_rules:
        raise SystemExit(f"active V5 guidance missing separation/brand control: {marker}")

# Current SEO source controls and route parity.
routes = {
    "index.html": "https://www.carameldigitalstudio.com/",
    "capabilities.html": "https://www.carameldigitalstudio.com/capabilities.html",
    "pricing.html": "https://www.carameldigitalstudio.com/pricing.html",
    "us.html": "https://www.carameldigitalstudio.com/us.html",
    "eu.html": "https://www.carameldigitalstudio.com/eu.html",
    "start.html": "https://www.carameldigitalstudio.com/start.html",
    "work.html": "https://www.carameldigitalstudio.com/work.html",
    "payment.html": "https://www.carameldigitalstudio.com/payment.html",
    "privacy.html": "https://www.carameldigitalstudio.com/privacy.html",
    "cookies.html": "https://www.carameldigitalstudio.com/cookies.html",
}
titles = set()
descriptions = set()
for name, canonical in routes.items():
    text = (root / name).read_text(encoding="utf-8", errors="ignore")
    if text.count("<h1") != 1:
        raise SystemExit(f"SEO control failed: {name} must contain exactly one H1")
    title = re.search(r"<title>(.*?)</title>", text, re.I | re.S)
    description = re.search(r'<meta\s+name="description"\s+content="([^"]+)"', text, re.I)
    if not title or not description:
        raise SystemExit(f"SEO control failed: {name} missing title or meta description")
    titles.add(title.group(1).strip())
    descriptions.add(description.group(1).strip())
    for required_meta in (
        f'<link rel="canonical" href="{canonical}">',
        '<meta property="og:type"',
        '<meta property="og:url"',
        '<meta property="og:title"',
        '<meta property="og:description"',
        '<meta property="og:image"',
    ):
        if required_meta not in text:
            raise SystemExit(f"SEO control failed: {name} missing {required_meta}")
    if "USD / GBP / EUR · scoped" in text or "USD / GBP / EUR · owner-approved route" in text or "TIEUSD" in text:
        raise SystemExit(f"public pricing placeholder or malformed currency label remains in {name}")
if len(titles) != len(routes) or len(descriptions) != len(routes):
    raise SystemExit("SEO control failed: route titles and descriptions must be unique")
sitemap = (root / "sitemap.xml").read_text(encoding="utf-8", errors="ignore")
if not (root / "robots.txt").is_file():
    raise SystemExit("SEO control failed: robots.txt is missing")
for canonical in routes.values():
    if canonical not in sitemap:
        raise SystemExit(f"sitemap missing V5 route: {canonical}")

# Accessibility and deployment security source controls.
for name in routes:
    text = (root / name).read_text(encoding="utf-8", errors="ignore")
    if 'class="skip-link"' not in text or 'id="main-content"' not in text:
        raise SystemExit(f"accessibility control failed: {name} missing skip link/main target")
    for nav in re.findall(r"<nav\b[^>]*>", text, flags=re.I):
        if "aria-label=" not in nav:
            raise SystemExit(f"accessibility control failed: {name} contains unnamed nav")
script = (root / "script.js").read_text(encoding="utf-8", errors="ignore")
for marker in ("button.focus()", "nav.querySelector('a')?.focus()", "aria-label"):
    if marker not in script:
        raise SystemExit(f"accessibility control failed: script.js missing {marker}")
vercel = root / "vercel.json"
if not vercel.is_file():
    raise SystemExit("deployment security control failed: vercel.json missing")
vercel_text = vercel.read_text(encoding="utf-8", errors="ignore")
for marker in ("Content-Security-Policy", "frame-ancestors 'self'", "X-Frame-Options", "Cross-Origin-Opener-Policy"):
    if marker not in vercel_text:
        raise SystemExit(f"deployment security control failed: vercel.json missing {marker}")

# Compliance source controls: every public page exposes both notices, and the
# enquiry form identifies the external processor before submission.
for name in routes:
    text = (root / name).read_text(encoding="utf-8", errors="ignore")
    if 'href="privacy.html"' not in text or 'href="cookies.html"' not in text:
        raise SystemExit(f"compliance control failed: {name} missing privacy/cookie links")
start = (root / "start.html").read_text(encoding="utf-8", errors="ignore")
for marker in ("Web3Forms", "privacy.html", "cookies.html", "data-form-status"):
    if marker not in start:
        raise SystemExit(f"compliance control failed: start.html missing {marker}")
for name in ("privacy.html", "cookies.html"):
    text = (root / name).read_text(encoding="utf-8", errors="ignore")
    if "Last reviewed: 24 December 2026" not in text:
        raise SystemExit(f"compliance control failed: {name} missing review date")
cookie_text = (root / "cookies.html").read_text(encoding="utf-8", errors="ignore")
for marker in ("does not intentionally set non-essential analytics", "no cookie-consent banner"):
    if marker not in cookie_text:
        raise SystemExit(f"cookie control failed: missing truthful current-state marker {marker}")
eu = (root / "eu.html").read_text(encoding="utf-8", errors="ignore")
for marker in ("EUR-led", "Wise-confirmed", "Request a EUR quote"):
    if marker not in eu:
        raise SystemExit(f"EUR route control failed: missing {marker}")
payment = (root / "payment.html").read_text(encoding="utf-8", errors="ignore")
for marker in ("Wise", "Google Pay", "owner-confirmed", "automatic card subscription", "payment.html", "start.html"):
    if marker not in payment:
        raise SystemExit(f"payment route control failed: missing {marker}")
if "data-enquiry-form" in payment or "access_key" in payment:
    raise SystemExit("payment route control failed: payment.html must not collect payment credentials")

# Public package ladders must match their deliberate regional routes.
pricing = (root / "pricing.html").read_text(encoding="utf-8", errors="ignore")
us_pricing = (root / "us.html").read_text(encoding="utf-8", errors="ignore")
reference = (root / "CDS-V5-PRICING-AND-TERMS.md").read_text(encoding="utf-8", errors="ignore")
for price in ("£105", "£230", "£390", "£700", "£1,450"):
    if pricing.count(price) < 1:
        raise SystemExit(f"GBP public pricing ladder mismatch or missing value: {price}")
for price in ("$135", "$295", "$495", "$895", "$1,850"):
    if us_pricing.count(price) < 1 or reference.count(price) < 1:
        raise SystemExit(f"USD pricing ladder mismatch or missing value: {price}")
for price in ("£35", "£135", "£230"):
    if pricing.count(price) < 1:
        raise SystemExit(f"GBP care ladder mismatch or missing value: {price}")
for price in ("$45", "$175", "$295"):
    if us_pricing.count(price) < 1 or reference.count(price) < 1:
        raise SystemExit(f"USD care ladder mismatch or missing value: {price}")

print(f"agent governance passed: {len(skills)} skills, {len(required)} required agent files; V5 identity and brand lock passed")
