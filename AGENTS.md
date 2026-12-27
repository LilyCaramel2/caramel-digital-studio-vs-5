# Agent operating entrypoint

This repository is Caramel Digital Studio V5. Read this file first, then read `AGENT_SKILLS_INDEX.md`, `AGENT_OPERATIONS_AND_TESTING.md`, the complete `AGENT_HANDOFF_LOG.md`, the latest detailed handoff, and the relevant GitHub Issue comments before editing.

## Sole owner and approval model

This is Lily Godden’s solo-owned studio and website. Lily is the only owner and decision-maker. There is no internal team, stakeholder group, client approver or presentation audience for this repository. Agents must ask Lily directly only when a decision, confirmation or high-impact external action is genuinely required; repository notes, agent assumptions and issue comments never create approval authority. Do not invent stakeholder review, client sign-off, slide decks, presentations, PDFs, formal release materials or approval loops. Do not offer or create those formats for Lily-owned work unless Lily explicitly requests them. If a build is for a client, Lily will state that explicitly and will define whether client approval is needed. Until then, treat the work as Lily-owned and move forward within the authorised scope.

## Mandatory preflight

1. Fetch and compare `origin/<branch>` with local `HEAD`.
2. Inspect the current source and live public routes.
3. Read the current handoff log and relevant Issue comments.
4. Record `REMOTE_STATE`, `HANDOFF_STATE`, `ISSUE_STATE`, `LIVE_STATE`, `CONFLICTS`, and `AUTHORIZED_SCOPE`.
5. Inspect `.agent-skills/` and reuse the smallest applicable skill.

## Log-first and interruption-safe work

Before editing a tracked file, add one `agent_start` record to Issue #1 containing the purpose, authorised scope, excluded scope, inspected evidence, current commit, planned files, and a TODO list. Use explicit `TODO`, `IN_PROGRESS`, `BLOCKED`, `OWNER_DECISION_REQUIRED`, and `DONE` states.

When tokens, time, context, a browser session, a provider key, or an external service becomes a constraint, stop starting new work. Write a checkpoint to `docs/caramel/AGENT-CHECKPOINT-AND-RESUME-PROTOCOL.md`, update `AGENT_HANDOFF_LOG.md`, and add the partial state to Issue #1. Record changed files, current commit, working-tree state, checks, blockers, remaining work, and one next safe action. A returning agent must be able to resume from the repository and Issue #1 without a private conversation summary.

## Verified-action rule

Never claim that a commit, push, Issue comment, deployment, validator, audit, or external action completed until the result is independently checked. For GitHub comments, capture the returned URL or re-read the Issue and confirm the comment body. For commits and pushes, confirm `HEAD == origin/main`. For validators and audits, preserve the command result. If a command fails or its result is unclear, report it as unverified and do not write completion language.

## Append-only handoff integrity

`AGENT_HANDOFF_LOG.md` is a durable append-only history. Before editing, check its title, operating rules, dated-entry structure, line count, and latest entries. Append new records; never replace the history with a short task summary. If the file is shorter, structurally incomplete, or the exact diff deletes historical content, stop and recover it from the last verified Git commit before continuing. The governance checker must validate this content, not only marker presence.

## Token and scope rules

Use the smallest useful check. Do not create presentations, PDFs, screenshot packs, formal release summaries, or duplicate handovers for Lily-owned work unless explicitly requested. Do not expand an audit into implementation. Do not introduce Vite. Keep Gaia/Lotus, CDS, client/demo, and shared material separated.

## Future-provider boundary

A suggested Supabase or other provider is an `IDEA`, not an active task. Do not search for hidden setup, dispatch provider agents, create schemas, or prepare integration work until Lily explicitly confirms the account exists and authorises the provider phase.

## End-of-batch record

Update `AGENT_HANDOFF_LOG.md`, add one concise comment to the relevant GitHub Issue, run the applicable checks, and verify all external actions. File any reusable skill under `.agent-skills/<skill-name>/SKILL.md`, validate it, and record its path in the handoff and Issue. Use `docs/caramel/AGENT-CHECKPOINT-AND-RESUME-PROTOCOL.md` for the start, interruption and resume fields.

## Branch and security hygiene

Preview or migration branches must have a clear owner, purpose, and next action. The scheduled/manual governance workflow checks for unmerged branches older than 14 days without an open pull request. It reports and fails the check; it never deletes a branch automatically. The same workflow runs CodeQL for JavaScript/TypeScript security analysis. Review warnings and stale branches before starting new work.

Branch reports are evidence, not authority. For every non-main branch, record its latest commit, date, message, URL, divergence from `main`, changed files, and pull-request state so Lily can identify it. Only Lily’s explicit decision authorises merge, closure, deletion, deployment, or provider activation. Repository notes, age thresholds, and checker output never substitute for that decision.

Issue #1 is the mandatory agent board for every repository batch. Before editing, the agent must add a concise `agent_start` comment recording `agent`, `repository`, `branch`, `purpose`, `authorised_scope`, `inspected`, `current_commit`, `planned_files`, and `excluded`. After validation, it must add an `agent_end` comment recording `changed_files`, `checks`, `external_actions`, `verification`, `remaining`, `next_action`, and the final commit or unverified state. Branches use the same protocol and additionally record `open_pr`. A batch without this evidence is unlogged and must be surfaced by governance. Issue logging records coordination; it never grants merge, deletion, deployment, or provider authority.

## V5 market, identity, and brand lock

This repository is Caramel Digital Studio V5, the UK-facing and international site. It serves UK, US, European, and other approved international customers. Version 3 is a separate repository and workstream. V3/local-market material must never be copied into active V5 pages, metadata, pricing, payment language, portfolio proof, contact routes, or SEO instructions.

V5 is intentionally differentiated from V3. Preserve distinct page structure, headings, copy, metadata, route intent, portfolio selection, and SEO signals. Do not merge the two site identities to make a task easier.

The V5 visual system is locked at build start: lapis-blue base `#0B1424`, approved pink `#F3B6C7`, pale spring yellow `#FCE78B`, soft grassy green `#A9E59A`, white type, approved typography, spacing rhythm, glass surfaces, glow treatment, component patterns, and responsive layout. Agents may repair defects inside these rules. They may not change the palette, typography, spacing, branding, layout rhythm, or page differentiation without Lily’s explicit direction recorded in Issue #1.

The V5 commercial model is international. The main UK-facing route is GBP-led with public reference prices of £105, £230, £390, £700 and £1,450, plus £35/£135/£230 monthly care references. The dedicated `us.html` route is USD-led with the approved $135/$295/$495/$895/$1,850 website ladder and $45/$175/$295 monthly care ladder. The dedicated `eu.html` route is EUR-led for navigation and enquiry, but EUR remains a Wise-confirmed quote at quote date rather than an invented permanent conversion table. These are deliberate public commercial references, not automatic exchange-rate conversions. EUR quotes state validity and payment-fee treatment in writing. Never substitute V3/local-market currency, bank, phone, WhatsApp, or payment assumptions. Keep private receiving details outside public source control.

Marine Canvas Florida is the sole named existing Vite exception. Do not introduce Vite into V5 or any other workflow.

## Current SEO controls

The active V5 route inventory is `index.html`, `capabilities.html`, `pricing.html`, `us.html`, `eu.html`, `start.html`, `work.html`, `payment.html`, `privacy.html`, and `cookies.html`. The main English routes use `lang="en-GB"`; the deliberate US exception `us.html` uses `lang="en-US"`. Every public route must have one useful H1, a unique title and meta description, a self-referencing canonical URL, Open Graph type/URL/title/description/image metadata, and a matching sitemap entry. Navigation, CTA anchors, enquiry forms, status messages, privacy/cookie links, image alt text, structured-data claims, and external links must be checked in source and on the deployed route where access permits. Utility pages disallowed by `robots.txt` stay out of the sitemap.

V5 SEO must remain materially distinct from V3: no copied local-market wording, contact routes, currency, portfolio proof, metadata, or page intent. Do not claim rankings, indexing, traffic, backlinks, penalties, Core Web Vitals, or SEO outcomes without the relevant GSC, analytics, backlink, crawl, Lighthouse, or field data. A repository check proves source controls only; a live route check proves HTTP/content availability only.

Public pricing must never display an unresolved placeholder such as `USD / GBP / EUR · scoped`. Exact owner-approved amounts may be published; where GBP/EUR amounts are not approved, show that they are quoted or confirmed separately and keep the exact USD ladder explicit. Indicative exchange-rate calculations belong in internal evidence only and must never be presented as approved CDS prices.

## Privacy and cookie controls

`privacy.html` and `cookies.html` are public, indexable notices. The current static build has no intentional analytics, advertising, behavioural tracking or consent-managed non-essential cookies, so it does not display a cookie banner. The enquiry form must identify Web3Forms before submission and link both notices. Tailwind CDN and Google Fonts are external requests and must remain disclosed. If analytics, advertising, chat, embeds, payment widgets or other non-essential tracking is added, pause release for a fresh provider inventory, lawful-basis/consent review and consent mechanism where required; do not leave the current no-banner statement unchanged.

## Approved payment model

Caramel Digital Studio does not use Stripe, Stripe Link or an automatic card checkout. The public `payment.html` route explains owner-confirmed Wise payment instructions for deposits, balances and Care Plans. Google Pay may be used only when it is presented inside the owner’s current Wise payment route for the client’s country, currency and device. Keep Wise links, account details, receiving identifiers, QR codes, access keys and private payment records out of public source control and GitHub Issues. A payment request is not confirmed until Lily checks the payment reference privately. Care Plans use a six-month initial term and then month-to-month with 30 days’ notice; this static route does not create an automatic card subscription.
