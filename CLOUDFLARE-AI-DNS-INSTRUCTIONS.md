# Cloudflare AI instructions — Caramel Digital Studio V5

Use this as the controlled instruction set for Cloudflare AI or a Cloudflare operator. This site is Lily Godden’s solo-owned Caramel Digital Studio V5 site. Do not invent records, IP addresses, locations, offices, service areas, business registrations or geolocation claims. Inspect the current zone first and show a proposed diff before changing anything.

## Operating boundary

- Domain: `carameldigitalstudio.com`.
- Public origin: Vercel. Preserve the existing Vercel deployment and custom-domain routing.
- Cloudflare is the DNS and edge layer; Vercel remains the deployment layer.
- Do not change nameservers, delete records, activate a new product, change billing, or alter the production zone without Lily’s direct instruction.
- Do not create a Cloudflare Worker, redirect, page rule, Transform Rule, cache rule, email route or geo rule unless its exact effect is shown first.
- Do not claim that DNS settings improve SEO rankings by themselves. Geolocation SEO must reflect real approved markets and truthful page content.

## Payment boundary

- Cloudflare DNS, proxying, WAF and edge rules do not process CDS payments and must not be used to create a payment flow.
- `payment.html` is a public explanation and request path only. It does not expose Wise receiving details, a referral URL, payment credentials or a checkout token.
- Wise is the primary approved CDS payment route for deposits, balances and Care Plans. Google Pay may be available only inside the owner’s current Wise route where Wise presents it for the client’s country, currency and device.
- Stripe, Stripe Link, PayPal and generic automatic card-checkout substitutions are not approved or usable CDS payment routes. Do not add redirects, scripts, Workers, widgets or edge rules for them.
- Do not claim automated recurring billing or automated payment confirmation. Care Plan payment instructions remain owner-confirmed until an explicitly authorised Wise integration exists.

## First inspect and report

1. List current DNS records, proxy status, TTL, CAA records, DNSSEC status, SSL/TLS mode, redirect rules, cache rules, WAF rules, bot settings, rate limits, Workers, Access policies and custom response headers.
2. Identify the authoritative `A`, `AAAA`, or `CNAME` records for the apex and `www`. Do not guess a Vercel IP.
3. Confirm which hostname is canonical. Preserve HTTPS and redirect the non-canonical hostname to the canonical hostname without redirect chains.
4. Test the current public routes, sitemap and robots file before changing the zone.
5. Return a before/after proposal with rollback instructions. Do not apply changes while any record ownership or origin target is uncertain.

## DNS and TLS target state

- Keep the apex and `www` records pointed to the existing Vercel custom-domain target.
- Use Cloudflare proxying only where it is already compatible with the Vercel custom domain. Do not add duplicate origin records.
- Remove obsolete, duplicate, dangling or unverified records only after Lily confirms them.
- Keep DNSSEC enabled if the registrar and current zone support it; report status and DS-record requirements rather than changing registrar settings blindly.
- Use SSL/TLS mode `Full (strict)` only when the Vercel custom domain has a valid origin certificate. Never downgrade to Flexible.
- Enable Always Use HTTPS only if it does not conflict with Vercel redirects.
- Preserve HSTS only when HTTPS is stable across every public hostname; do not add `includeSubDomains` or preload without checking every subdomain.
- Add CAA records only after inventorying any certificate authority currently used by the zone and Vercel. Do not lock the zone to an unverified CA.

## Geolocation and international SEO

- Do not use Cloudflare IP geolocation to redirect visitors automatically between GBP, USD and EUR pages. Automatic redirects can harm accessibility, crawling and user choice.
- Keep the deliberate routes visible: `pricing.html` is GBP-led, `us.html` is USD-led and `eu.html` is EUR-led with Wise-confirmed quotes.
- Do not create `hreflang` tags, country subdomains or geo redirects until language/market variants are genuinely approved and have matching content.
- Do not claim a UK office, US office, European office, local service area or country-specific registration unless Lily provides verified evidence.
- Use Cloudflare geolocation only for security, rate limiting, logging or an explicitly approved operational rule. It is not proof of customer location and must not rewrite public pricing silently.
- For search visibility, prioritise truthful page language, canonical URLs, internal linking, sitemap hygiene, structured data matching visible content and approved market copy. DNS alone does not create local SEO relevance.

## Security and response headers

The repository now contains `vercel.json` with the first CSP and security-header layer. Do not replace it with a conflicting Cloudflare rule. If Cloudflare adds headers, test the final public response and keep one documented source of truth.

Required behaviours to preserve:

- `Content-Security-Policy` must allow only the current required resources: self, Tailwind CDN, Google Fonts, Web3Forms and HTTPS images as defined in the repository policy.
- Preserve `frame-ancestors 'self'`, `X-Frame-Options: SAMEORIGIN`, `Referrer-Policy: strict-origin-when-cross-origin`, `X-Content-Type-Options: nosniff`, and the current restrictive `Permissions-Policy`.
- Do not add analytics, advertising, chat, payment widgets or other non-essential tracking without a provider inventory, privacy update and consent review. The current Wise/Google Pay route is owner-directed outside the public page; no payment widget is installed.
- Do not add a Cloudflare challenge to public HTML routes without checking accessibility and search-crawler impact.

## Caching and delivery

- Keep HTML cache behaviour conservative until deployment headers are verified.
- Cache immutable versioned assets more aggressively only if filenames or query versions change on every update.
- Do not cache form submissions, provider responses or private records.
- Do not transform HTML, inject scripts, minify or rewrite page content without a visual, accessibility and CSP check.

## Required verification after any approved change

Run and record:

```text
curl -I https://www.carameldigitalstudio.com/
curl -I https://www.carameldigitalstudio.com/eu.html
curl -I https://www.carameldigitalstudio.com/privacy.html
curl -I https://www.carameldigitalstudio.com/sitemap.xml
curl -I https://www.carameldigitalstudio.com/robots.txt
```

Then verify: HTTP status, final URL, CSP, HSTS, frame protection, content type, cache-control, Vercel delivery evidence, sitemap declaration, canonical URLs and form-provider availability. Record the exact changed records/rules, timestamp, operator, rollback action and Issue #1 comment. If any result is unclear, leave the change unapplied and ask Lily.
