# Caramel Digital Studio V5 audit — pricing, SEO and governance

**Audit date:** 24 December 2026  
**Repository:** `LilyCaramel2/caramel-digital-studio-vs-5`  
**Audited baseline:** `5475b6d5f59833f3262d3d11dfdfb2e9b2eb79cc` before this bounded correction batch  
**Scope:** V5 public routes, pricing publication, USD/GBP/EUR architecture, V3/V5 governance, current SEO controls, and the obsolete SEO-checklist removal.

## Executive finding

The V5 identity is now materially distinct in source from the V3/local-market workstream: the main five public routes use `en-GB`, with a deliberate `en-US` exception for `us.html`, the lapis-blue design tokens are present, and active V5 public-source scans reject local-market markers. The verified once-off public package ladder is now GBP-led on `pricing.html` and USD-led on the distinct `us.html` route. Before the care-plan correction, the site displayed unresolved `USD / GBP / EUR · scoped` placeholders in care, add-on and AI-related areas; those were not approved localized prices and were not safe to publish as if they were a completed currency architecture. The correction replaces those placeholders with an explicit approved-route quote state, keeps exact USD package amounts visible on `us.html`, and publishes a clean GBP reference ladder on `pricing.html`.

The repository had strong coordination controls but the governance checker had important blind spots: it did not check route metadata, sitemap parity, exact H1/title/description controls, public currency placeholders, public/reference pricing consistency, or the removal of the obsolete SEO checklist. Those controls are now implemented in `scripts/check_agent_governance.py`, with current SEO controls documented in `AGENTS.md` and `AGENT_OPERATIONS_AND_TESTING.md`.

## Exact public prices

The verified once-off website package ladder is:

| Package | Exact public USD price | Pricing type | Status |
|---|---:|---|---|
| Landing Page | **$135** | Once-off | Owner-approved USD ladder; published |
| Compact Site | **$295** | Once-off | Owner-approved USD ladder; published |
| Starter Presence | **$495** | Once-off | Owner-approved USD ladder; published |
| Growth Brand Site | **$895** | Once-off | Owner-approved USD ladder; published |
| Authority Site | **$1,850** | Once-off | Owner-approved USD ladder; published |

The homepage also surfaces **$135** for Landing Page and **$495** for Starter Presence. The public pricing route contains the complete five-tier ladder. These are launch prices, not a claim that they are permanent or universally correct for every scope.

The V5 guided care plans now publish the existing USD monthly reference ladder: **Essential Care $45/month, Growth Care $175/month, and Pro Care $295/month**. Setup remains separately quoted because no approved setup ladder was present. AI, add-on and other non-package items remain quote-confirmed where exact owner-approved amounts are not present. No exact GBP or EUR amounts were invented or published.

## USD/GBP/EUR architecture

The intended architecture remains international and supports USD, GBP and EUR with Wise/Lloyds handled through the owner-approved payment process. The repository contains exact approved USD package amounts, but it did not contain an owner-approved GBP or EUR price list. Therefore:

- USD package amounts are published exactly as `$135`, `$295`, `$495`, `$895`, and `$1,850`.
- GBP/EUR package equivalents are **not** treated as approved prices.
- Care plans, setup amounts, add-ons, AI layers and other items without an approved exact amount are marked for an approved currency quote rather than showing a misleading placeholder.
- The internal evidence file records indicative calculations only and must not be copied into public pricing as a commercial quote.

### Indicative-only conversion reference

The ECB pages/XML feeds retrieved for this audit show dated 23 December 2026 reference values of approximately EUR 1 = USD 1.0678 and EUR 1 = GBP 0.83670. The derived relationships are approximately USD 1 = EUR 0.9365 and USD 1 = GBP 0.7836. Rounded for readability, the five USD prices would calculate as follows:

| Approved USD ladder | Indicative GBP calculation | Indicative EUR calculation |
|---:|---:|---:|
| $135 | £106 | €126 |
| $295 | £231 | €276 |
| $495 | £388 | €464 |
| $895 | £701 | €838 |
| $1,850 | £1,450 | €1,733 |

These figures are **not CDS-approved prices**. They do not include Wise or Lloyds spreads, payment fees, tax treatment, rounding policy, commercial positioning, or a decision to make the currencies psychologically clean. The Bank of England states that its daily rates are spot rates and not official rates. The evidence is preserved in `CDS-V5-PRICING-RATE-EVIDENCE-2026-12-24.md`.

## Pricing reasonableness assessment

As a pricing architecture, the USD ladder looks clear and commercially legible. It begins with a low-friction $135 entry, moves to $295 and $495 for small-business presence, then creates meaningful step-ups at $895 and $1,850 for more strategic or substantial work. The thresholds are easy to understand and avoid a confusing wall of small variations.

The main risk is not that the ladder looks irrational; it is that the lower tiers could become too generous if “full on-page and off-page SEO,” forms, maps, security, branding, image treatment, demos and revisions are interpreted as unlimited delivery. The site can state that the complete core standard is included while still defining the actual agreed scope, number of pages, content responsibility, third-party costs, revision method and implementation depth in the written proposal. The pricing page already states that larger structures, ecommerce, booking, dashboards and custom systems are scoped by build level.

The $135 tier is a strong proof-of-value or focused landing-page entry point, but it should not silently absorb a full brand exercise, extensive copywriting, custom integrations or open-ended revisions. The $295 and $495 tiers create a sensible bridge for clients who need more than one page. The $895 and $1,850 levels are more credible anchors for custom visual systems, migrations, information architecture and connected capability. This is a reasonableness assessment of the structure, not market proof. Validation would require enquiry conversion, close rate, delivery time, margin, scope variance and willingness-to-pay evidence.

The GBP/EUR customer path is now Wise-led: USD remains the public reference price, and the live GBP/EUR amount is calculated in Wise when the quote is issued, with a stated validity period and payment-fee treatment. The indicative table above remains internal evidence only and is not used as the customer quote.

## Public route and SEO source audit

The five active V5 routes are:

| Route | Source status | Live status previously verified |
|---|---|---|
| `/` | `index.html`, `en-GB`, canonical, title, description, Open Graph metadata, one H1 | HTTP 403 via Cloudflare challenge; anonymous content not independently confirmed |
| `/capabilities.html` | `en-GB`, canonical, title, description, Open Graph metadata, one H1 | HTTP 200 |
| `/pricing.html` | `en-GB`, canonical, title, description, Open Graph metadata, one H1 | HTTP 200 |
| `/start.html` | `en-GB`, canonical, title, description, Open Graph metadata, one H1 | HTTP 200 |
| `/work.html` | `en-GB`, canonical, title, description, Open Graph metadata, one H1 | HTTP 200 |

`robots.txt` and `sitemap.xml` returned HTTP 200. The sitemap contains all five public routes. The source correction adds a consistent Open Graph image reference and the checker now enforces route metadata, one-H1 structure, unique titles and descriptions, canonical parity, Open Graph image presence, robots presence, sitemap parity, and public pricing placeholder rejection.

This is a source and availability audit. It does not prove Google rankings, indexing, traffic, backlink quality, penalties, Core Web Vitals, conversion performance, or search visibility. No GSC export, GA4 data, backlink export, crawl export, Lighthouse run or field Core Web Vitals dataset was supplied in this batch.

## Governance checker audit

### Controls that were already strong

The checker already validated required agent files, skill frontmatter, minimum handoff-log size and dated entries, parent-history non-deletion, required V5/V3 separation language, CodeQL v4 workflow markers, expected public files, `en-GB` locale, lapis-blue token protection, approved brand tokens and prohibited V3/local markers in active public source.

The repository instructions also had the right owner-authority boundary: checker output and branch reports are evidence, not permission; Issue #1 is the coordination board; commits, pushes, deployments, merges, branch deletion and provider work require verified outcomes and owner authority; and the handoff log is append-only.

### Blind spots corrected in this batch

The checker now fails if the obsolete V3/V5 SEO checklist still exists or remains linked from the skills index. It checks the six-route inventory for exactly one H1, unique title and description, `en-GB`, canonical URL, Open Graph type/URL/title/description/image, robots presence and sitemap parity. It rejects public `USD / GBP / EUR · scoped`, the earlier owner-route placeholder, and malformed `TIEUSD` labels. It checks that the five-price GBP ladder appears on the main pricing route, the five-price USD ladder appears on the US route and canonical pricing reference, and both care ladders are present on their deliberate regional routes. It also requires the current SEO-controls section in `AGENTS.md`.

### Controls that still depend on external or human evidence

The checker cannot prove that a live deployment is serving the current commit, that Cloudflare is configured correctly, that forms deliver to the owner, that a Google Business profile is verified, that structured-data claims are eligible, that images are licensed, or that SEO produces traffic. It also does not replace browser-based accessibility review, Lighthouse, real-device review, GSC, GA4, backlink or crawl analysis. Those are separate evidence layers and must be recorded as `PASS`, `BLOCKED` or `DEFERRED` without inventing results.

The checker also does not determine whether a non-main branch is work Lily wants retained. Branch hygiene must continue to report evidence—commit, date, message, divergence, changed files and pull-request state—without deleting or closing anything automatically.

## Obsolete SEO checklist

`docs/caramel/V3-V5-SEO-MIGRATION-CHECKLIST-AND-CONTENT-SCHEDULE.md` was removed as explicitly requested. Its historical existence and earlier branch context remain visible in the append-only handoff log, but it is no longer an active instruction or link. The live SEO controls now sit in `AGENTS.md`, `AGENT_OPERATIONS_AND_TESTING.md`, the deterministic checker, and the route source itself.

## Files in this bounded correction

The correction updates `AGENTS.md`, `AGENT_SKILLS_INDEX.md`, `AGENT_OPERATIONS_AND_TESTING.md`, `CDS-V5-PRICING-AND-TERMS.md`, the five public route files, `scripts/check_agent_governance.py`, the current booking/pricing examples, and the internal rate evidence. It removes the obsolete SEO checklist and adds this report. It deliberately does not invent GBP/EUR prices, alter the five approved USD package amounts, introduce a Vite stage, activate Supabase, change V3, delete branches, or make external account changes.

## Validation state

`python3 scripts/check_agent_governance.py` passed after the source correction. `python3 scripts/check_caramel_repo.py --json` correctly reported only the expected failure that the working tree contains uncommitted changes; that is the pre-commit state and not a post-push release result. The next release validation must rerun the repository checker after commit, run `git diff --check`, check HTML/link integrity, commit only the intended files, push only if authorised, and verify `HEAD == origin/main`.

## Ordered next actions

1. Lily decides whether to approve exact GBP/EUR prices or retain quote-confirmed international pricing.
2. Review the generated diff and the rendered public routes, especially the pricing and capabilities labels.
3. Run the full static, HTML, link and governance checks after the diff is accepted.
4. Append the final commit and Issue #1 `agent_end` result to the handoff record, then commit and push the authorised bounded correction.
5. Run a separate live SEO/performance evidence batch only when the relevant route access and datasets are available; do not infer search outcomes from source inspection alone.

## EUR and compliance implementation addendum — 24 December 2026

The public route set now includes `eu.html`, an EUR-led English route. It intentionally keeps EUR as a Wise-confirmed quote at quote date; no permanent exchange-rate figures were invented. The GBP and USD public ladders remain unchanged.

The public route set also includes `privacy.html` and `cookies.html`. The static build currently has no intentional analytics, advertising or behavioural tracking and no non-essential cookie, so no cookie banner is active. The enquiry form identifies Web3Forms before submission. Tailwind CDN, Google Fonts and Web3Forms are disclosed as external providers or requests. This is a source implementation record, not a blanket legal-compliance certification.

The sitemap now contains nine public routes: the root, capabilities, work, GBP pricing, USD pricing, EUR route, start, privacy and cookies. Robots continues to allow public pages, disallow the two utility pages, and declare the sitemap. The governance checker now validates route metadata, sitemap/robots alignment, footer notice links, form/provider disclosure, truthful cookie state and EUR quote wording.

### Next concrete tasks

1. Review the rendered EUR, privacy and cookie routes on the deployed host.
2. If analytics, payment widgets, chat, embeds or other non-essential tracking are added, run a fresh provider inventory and consent review before release.
3. Keep the EUR quote process owner-controlled in Wise; do not add static EUR ladder figures unless Lily explicitly approves them as commercial reference prices.
