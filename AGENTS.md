# Agent operating entrypoint

This repository is Caramel Digital Studio V5. Read this file first, then read `AGENT_SKILLS_INDEX.md`, `AGENT_OPERATIONS_AND_TESTING.md`, the complete `AGENT_HANDOFF_LOG.md`, the latest detailed handoff, and the relevant GitHub Issue comments before editing. V5 is the South African CDS site; V3 is the international CDS site.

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

This repository is Caramel Digital Studio V5, the South African CDS site. V3 is the separate international CDS site. Keep their public market language, pricing, payment routes, contact context, metadata and portfolio framing distinct. Lily may extend either site as the business develops; do not convert that flexibility into invented restrictions.

V5 uses the South African/local commercial context and ZAR pricing. The public payment direction is Capitec via Google Pay and PayFast. The exact active route, availability and any additional payment method are owner-controlled and may evolve. Keep private account identifiers, checkout credentials, payment links and receiving details out of public source control.

The V5 visual system is locked at build start: lapis-blue base `#0B1424`, approved pink `#F3B6C7`, pale spring yellow `#FCE78B`, soft grassy green `#A9E59A`, white type, approved typography, spacing rhythm, glass surfaces, glow treatment, component patterns, and responsive layout. Agents may repair defects inside these rules. They may not change the palette, typography, spacing, branding or layout rhythm without Lily’s direction.

Marine Canvas Florida is the named existing Vite exception. Do not introduce Vite into V5 or any other workflow.

## Current SEO controls

The active V5 route inventory is `index.html`, `capabilities.html`, `pricing.html`, `us.html`, `eu.html`, `start.html`, `work.html`, `payment.html`, `privacy.html`, and `cookies.html`. V5 public copy is South African/local and should use the approved local language and ZAR commercial context. Additional currency or market routes may be added when Lily directs them. Every public route must have one useful H1, a unique title and meta description, a self-referencing canonical URL, Open Graph type/URL/title/description/image metadata, and a matching sitemap entry. Navigation, CTA anchors, enquiry forms, status messages, privacy/cookie links, image alt text, structured-data claims, and external links must be checked in source and on the deployed route where access permits. Utility pages disallowed by `robots.txt` stay out of the sitemap.

V5 SEO must remain materially distinct from V3: no copied local-market wording, contact routes, currency, portfolio proof, metadata, or page intent. Do not claim rankings, indexing, traffic, backlinks, penalties, Core Web Vitals, or SEO outcomes without the relevant GSC, analytics, backlink, crawl, Lighthouse, or field data. A repository check proves source controls only; a live route check proves HTTP/content availability only.

Public pricing must never display an unresolved placeholder such as `USD / GBP / EUR · scoped`. Exact owner-approved amounts may be published; where GBP/EUR amounts are not approved, show that they are quoted or confirmed separately and keep the exact USD ladder explicit. Indicative exchange-rate calculations belong in internal evidence only and must never be presented as approved CDS prices.

## Privacy and cookie controls

`privacy.html` and `cookies.html` are public, indexable notices. The current static build has no intentional analytics, advertising, behavioural tracking or consent-managed non-essential cookies, so it does not display a cookie banner. The enquiry form must identify Web3Forms before submission and link both notices. Tailwind CDN and Google Fonts are external requests and must remain disclosed. If analytics, advertising, chat, embeds, payment widgets or other non-essential tracking is added, pause release for a fresh provider inventory, lawful-basis/consent review and consent mechanism where required; do not leave the current no-banner statement unchanged.

## Current payment model

V5 currently uses the South African payment route: Capitec via Google Pay and PayFast. The payment presentation may be extended later with additional owner-approved methods. Do not publish private Capitec details, PayFast credentials, payment links, tokens or receiving identifiers. The public page should explain the available route without collecting payment credentials.
