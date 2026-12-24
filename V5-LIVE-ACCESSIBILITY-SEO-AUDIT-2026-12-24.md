# Caramel Digital Studio V5 — Live Accessibility and SEO Audit

**Audit date:** 24 December 2026  
**Repository:** `LilyCaramel2/caramel-digital-studio-vs-5`  
**Audited commit:** `64bfda29880ec827af6eb913ac0938d0174af1b7`  
**Live host:** `https://www.carameldigitalstudio.com/`  
**Audit type:** Source inspection plus live HTTP/header verification. No source repairs were made in this batch.

## Executive Summary

**The new EUR, privacy and cookie routes are live, indexable and structurally consistent, but the site still needs a small accessibility and security-header repair batch before this should be treated as a finished quality pass.** All nine public HTML routes returned HTTP 200, as did `sitemap.xml` and `robots.txt`; live responses show Cloudflare in front of Vercel, Vercel deployment identifiers, HSTS, `X-Content-Type-Options`, a restrictive `Referrer-Policy`, and a `Permissions-Policy`. Source checks passed for language declarations, unique metadata, canonicals, Open Graph fields, one H1 per route, main/footer landmarks, image alt attributes, internal targets, sitemap parity and privacy/cookie disclosure. The most concrete accessibility gaps are inconsistent accessible naming of navigation landmarks on `capabilities.html`, `start.html`, `privacy.html` and `cookies.html`, no skip link on the public templates, and limited mobile-navigation semantics because the menu is injected by JavaScript after load without focus management. The live responses do not expose a Content-Security-Policy or explicit frame-ancestors/X-Frame-Options policy. Lighthouse and axe binaries were not installed in the audit environment, so this is not a claim of automated WCAG conformance or a Core Web Vitals result. No traffic, ranking, indexing or backlink conclusions can be made from this evidence.

## Evidence basis and limits

The audit used:

- The checked-out repository at commit `64bfda2`.
- All nine public routes: `/`, `/capabilities.html`, `/pricing.html`, `/us.html`, `/eu.html`, `/start.html`, `/work.html`, `/privacy.html`, and `/cookies.html`.
- Live `curl -L -D -` requests to every public route, `sitemap.xml`, and `robots.txt`.
- Source inspection of HTML, `styles.css`, `script.js`, `sitemap.xml` and `robots.txt`.
- A source-level HTML, metadata, heading, landmark, image-alt, form-label, internal-link, sitemap and privacy/cookie check.
- WCAG contrast calculations for the approved V5 foreground tokens against the lapis and slate backgrounds.

Lighthouse and axe were not available as installed local tools, and no browser accessibility-tree or screen-reader session was available. The findings below are therefore evidence-led source and live-response findings, not a formal WCAG 2.2 conformance statement. No GSC, GA4, crawl, backlink, ranking or Core Web Vitals dataset was provided.

## Live deployment status

The public deployment is serving the audited batch. Every checked URL returned HTTP 200 after redirect following:

| Route | HTTP status | Live evidence |
|---|---:|---|
| `/` | 200 | Cloudflare response with `x-vercel-id` |
| `/capabilities.html` | 200 | Cloudflare response with `x-vercel-id` |
| `/pricing.html` | 200 | Cloudflare response with `x-vercel-id` |
| `/us.html` | 200 | Cloudflare response with `x-vercel-id` |
| `/eu.html` | 200 | Cloudflare response with `x-vercel-id` |
| `/start.html` | 200 | Cloudflare response with `x-vercel-id` |
| `/work.html` | 200 | Cloudflare response with `x-vercel-id` |
| `/privacy.html` | 200 | Cloudflare response with `x-vercel-id` |
| `/cookies.html` | 200 | Cloudflare response with `x-vercel-id` |
| `/sitemap.xml` | 200 | XML served successfully |
| `/robots.txt` | 200 | Plain text served successfully |

The live response timestamps and unique Vercel IDs changed across requests, which is consistent with the current deployment serving the requested routes rather than a local-only preview. This confirms availability and deployment routing; it does not prove that every Vercel build setting is ideal.

## Live response-header review

Representative HTML responses were consistent across the nine routes:

| Header | Observed value | Finding |
|---|---|---|
| `server` | `cloudflare` | Cloudflare is the public edge layer. |
| `x-vercel-id` | Present, for example `gru1::...` | Vercel delivery evidence is present. |
| `x-vercel-cache` | `MISS` | The route was not served from a warm Vercel cache on the check. This is not automatically a defect for this static site. |
| `cache-control` | `public, max-age=0, must-revalidate` | Fresh validation is prioritised; this may be less cache-efficient than a deliberate immutable/static policy. |
| `strict-transport-security` | `max-age=63072000` | HSTS is present for two years. `includeSubDomains` and `preload` were not observed. |
| `x-content-type-options` | `nosniff` | Present and useful. |
| `referrer-policy` | `strict-origin-when-cross-origin` | Present and reasonable for a public marketing site. |
| `permissions-policy` | `geolocation=(), microphone=(), camera=()` | Present and restricts unused sensitive browser features. |
| `access-control-allow-origin` | `*` on HTML responses | Broad cross-origin read access is observable. Confirm this is intentional; narrow it if the deployment does not need it. |
| `content-security-policy` | Not observed | High-priority hardening gap because the site loads Tailwind, Google Fonts and Web3Forms-related resources. |
| `x-frame-options` / `frame-ancestors` | Not observed | Review clickjacking protection. Prefer CSP `frame-ancestors` where deployment control permits. |
| `cross-origin-opener-policy` | Not observed | Optional hardening item; not a launch blocker for this static public site. |

`sitemap.xml` returned `application/xml` and `robots.txt` returned `text/plain; charset=utf-8`. Both were HTTP 200. The HTML pages returned `text/html; charset=utf-8`.

## Accessibility audit

### Passed source controls

- All nine HTML routes declare `lang="en-GB"`, with the deliberate `us.html` exception using `lang="en-US"`.
- Each route contains one H1.
- Each route contains a `main` landmark and footer.
- Images inspected in the route source have an `alt` attribute; decorative logo images use an empty alt where appropriate.
- The enquiry form has explicit labels for Name, Email, Business or project name, and Message.
- The form status region uses `role="status"` and `aria-live="polite"`.
- The mobile navigation button is a native button with `aria-expanded`, `aria-controls` and an accessible label.
- `:focus-visible` styling exists in `styles.css`.
- Reduced-motion CSS exists for animation and transitions.
- Approved V5 foreground tokens have strong contrast against the primary lapis/slate backgrounds in direct-token calculations: white, pink, spring yellow and grassy green all exceed WCAG AA thresholds in those combinations.

### Findings requiring repair

| Priority | Finding | Evidence | Recommended fix |
|---|---|---|---|
| P1 | No skip link | No `skip-link` or `href="#main-content"` pattern was found in the public templates. | Add one consistent, keyboard-visible “Skip to main content” link and an `id` on each main landmark. |
| P1 | Mobile menu focus handling is incomplete | `script.js` injects the toggle and opens/closes the nav, but does not move focus into the opened menu, return focus on close, or expose a dedicated navigation label consistently. | Add focus return and focus entry behaviour, ensure Escape closes and returns focus, and add consistent `aria-label="Primary navigation"` to every primary nav. |
| P2 | Navigation landmark naming is inconsistent | `capabilities.html`, `start.html`, `privacy.html` and `cookies.html` contain `<nav>` elements without an `aria-label`; the source check passed named nav only on the other routes. | Add `aria-label="Primary navigation"` or `aria-label="Footer navigation"` consistently. Avoid duplicate identical landmark names where two navs exist on one page. |
| P2 | Current-page state is mostly visual | Some navigation links use `text-pink` without `aria-current="page"`. | Add `aria-current="page"` to the active route link; do not rely on colour alone. |
| P2 | Form error semantics are limited | Browser `required` validation exists and the success/failure status is live, but the script does not set `aria-invalid`, associate a specific error message, or focus the first invalid field after provider failure. | Add explicit error text and `aria-describedby`/`aria-invalid` handling if custom validation or provider errors are retained. |
| P3 | External font/CDN dependency affects privacy and resilience | Pages request Google Fonts and Tailwind from third parties. This is disclosed, but a provider outage or policy change affects rendering. | Consider self-hosting critical fonts and compiling Tailwind for the production build in a later performance/security batch. Do not change this without a separate approved visual-validation pass. |

### Manual checks still required

A browser-level pass is still needed for keyboard traversal, 200% zoom, mobile menu open/close, focus visibility against glass surfaces, screen-reader announcements, and reduced-motion rendering. The current report does not claim those manual tests passed.

## SEO audit

### Technical SEO passed

- All nine public routes have a title, meta description, canonical URL and Open Graph type, URL, title, description and image.
- Titles and descriptions are unique across the nine routes.
- Each route has one H1 and a declared language.
- `eu.html` is explicitly EUR-led and uses Wise-confirmed quote wording rather than an unresolved or invented currency conversion.
- `privacy.html` and `cookies.html` are indexable public pages with their own metadata and canonical URLs.
- `sitemap.xml` contains exactly the nine public routes and excludes the two robots-disallowed utility pages.
- `robots.txt` returns 200, allows public crawling, keeps the deliberate utility-page disallows and declares the sitemap.
- Internal link targets used by the nine audited HTML routes resolve to existing local files.
- Privacy and cookie links are present across all public routes.
- The enquiry form discloses Web3Forms before submission and links both notices.

### SEO limitations and issues

1. **No search-performance evidence is available.** There is no basis here for conclusions about rankings, impressions, clicks, indexing, backlinks, traffic, penalties or Core Web Vitals.
2. **Privacy and cookie pages are indexable by design.** That is acceptable for transparent public notices, but they are low-commercial-intent pages and should not be expected to drive qualified enquiries.
3. **The site has no observed structured data evidence in this audit.** If structured data is later added, it must use only verified business information and must be validated against the visible page content.
4. **The public pages still rely on HTML filenames.** This is valid for the current static deployment; a future migration should preserve canonicals and redirects rather than silently changing route intent.
5. **Live caching is conservative.** `max-age=0, must-revalidate` is safe for freshness but may reduce cache efficiency. Any change should be tested against deployment and asset invalidation behaviour.

## New-route assessment

### EUR route

`/eu.html` is live with HTTP 200, canonical metadata, one H1, EUR-led language and a clear Wise-confirmed quote policy. It does not publish a fake permanent EUR ladder. The route links to the GBP and USD reference routes and to the enquiry path. Accessibility follow-up is the same as the shared template: skip link, named navigation, current-page state and mobile-menu focus behaviour.

### Privacy route

`/privacy.html` is live with HTTP 200, a unique title and description, canonical metadata, one H1, readable section headings and links to the cookie notice and enquiry route. It contains the required provider disclosure and avoids claiming blanket legal certification. It is currently a long single-line HTML source file, which is maintainable only with care; formatting it is not a user-facing accessibility fix and should be done only in a focused source-quality batch.

### Cookie route

`/cookies.html` is live with HTTP 200 and accurately states that no intentional non-essential analytics, advertising or behavioural tracking is active in the current build. No cookie banner is therefore claimed or added. If analytics, chat, payment widgets, embedded media or other non-essential tracking is introduced, this conclusion becomes stale and must be replaced before release.

## Final Prioritization

1. **Problem:** Keyboard users cannot bypass repeated navigation, and the injected mobile menu does not yet manage focus as a complete disclosure pattern. **Fix:** Add a skip link, consistent primary-nav labels, focus entry/return, Escape handling and route-current semantics.
2. **Problem:** The live deployment has no observed Content-Security-Policy or explicit frame-embedding restriction. **Fix:** Add a tested CSP and frame policy at the Cloudflare/Vercel layer, allowing only the currently required CDN, font and form origins.
3. **Problem:** The audit lacks browser-level Lighthouse, axe, screen-reader, zoom and Core Web Vitals evidence. **Fix:** Run the audit in a browser-capable environment and preserve the resulting evidence in the repository.
4. **Problem:** No search-performance dataset exists. **Fix:** Connect the approved GSC/analytics evidence source in a separate authorised batch before making ranking, traffic, indexing or search-growth claims.

## Issue and repository record

This audit was logged on GitHub Issue #1 with an `agent_start` record before the report was written. The completed report and validation result must be followed by the matching `agent_end` record after commit and push.

## Repair batch follow-up — 24 December 2026

The audited accessibility findings were implemented in the repository after the read-only audit. All nine public routes now include a visible-on-focus skip link targeting `#main-content`. Navigation landmarks now have explicit labels where navigation exists. The shared script now focuses the first mobile-menu link on open, returns focus to the toggle on close, and keeps the existing Escape close behaviour.

A repository-side `vercel.json` was added with a CSP, `frame-ancestors 'self'`, `X-Frame-Options: SAMEORIGIN`, `Cross-Origin-Opener-Policy: same-origin`, the existing referrer policy, content-type protection and permissions policy. The CSP deliberately permits the current Tailwind CDN, Google Fonts, Web3Forms and HTTPS images. Because the current static pages contain inline Tailwind configuration, the policy retains `unsafe-inline` for scripts/styles; a future compiled/self-hosted CSS batch can harden that further. Live header verification after deployment is required before calling the policy active.

No direct Cloudflare DNS or geo setting was changed. The controlled operator instructions are in `CLOUDFLARE-AI-DNS-INSTRUCTIONS.md`. DNS geolocation is not a substitute for truthful international SEO content, and automatic currency redirects remain deliberately excluded.

## Production repair verification — 24 December 2026

After commit `724d34571d7a7e140667729bc828ccf64e634b09` was pushed, the public deployment initially served the previous markup while Vercel propagated. A later live check confirmed the repair reached production. All nine public HTML routes now expose the skip-link/main-content markup and the following headers: `Content-Security-Policy`, `X-Frame-Options: SAMEORIGIN`, `Cross-Origin-Opener-Policy: same-origin`, `X-Content-Type-Options: nosniff`, the existing `Referrer-Policy`, and the existing `Permissions-Policy`.

This verifies that the repository-side Vercel header configuration is active through the Cloudflare/Vercel delivery path. No direct Cloudflare DNS or geolocation setting was changed. The CSP intentionally retains `unsafe-inline` because the current static pages use inline Tailwind configuration; removing it requires a separate compiled/self-hosted asset migration and visual validation.
