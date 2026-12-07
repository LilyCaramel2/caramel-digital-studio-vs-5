# Caramel Digital Studio agent operations and testing

**Repository:** `LilyCaramel2/caramel-digital-studio-vs-5`

**Active layer:** static HTML, CSS, Tailwind CDN, and JavaScript.

**Coordination board:** [GitHub Issue #1](https://github.com/LilyCaramel2/caramel-digital-studio-vs-5/issues/1).

**Agent entrypoint:** `AGENTS.md`. Read it first, then use `AGENT_SKILLS_INDEX.md` to load the smallest applicable skill from `.agent-skills/` directly in the repository. These Markdown files are the agent-readable source of truth; do not assume a local `.skill` package is available. This is Lily’s solo-owned studio: do not invent stakeholder/client approval loops or offer presentations, PDFs or slide decks for Lily-owned work unless Lily explicitly requests them.

**Skill filing rule:** Every agent must inspect the existing `.agent-skills/` hierarchy before and during the task. Reuse an applicable skill instead of duplicating it. If a related skill is missing or a reusable workflow is developed, add or update the correctly filed Markdown `SKILL.md`, run the official validator, and record its path and purpose in `AGENT_HANDOFF_LOG.md` and the relevant GitHub Issue. Do not leave skills only in a local runtime, loose prompts, unnamed files, or unlogged copies.

**Future-provider boundary:** A suggested Supabase or other provider is an `IDEA`, not an active task. Do not search the repository for hidden setup, dispatch provider agents, create schemas, or write integration plans until Lily explicitly confirms the account exists and authorises that work.

**Verified-action rule:** Never claim a commit, push, Issue comment, deployment, validator, or audit completed until the result is independently checked. Capture the returned Issue-comment URL or reread the Issue, confirm `HEAD == origin/main` after pushes, and preserve validator or audit output. Treat failed or unclear commands as unverified.

**Branch and security hygiene:** The scheduled/manual governance workflow checks unmerged branches older than 14 days without an open pull request and runs CodeQL for JavaScript/TypeScript. It reports stale branches and never deletes them automatically. Each preview branch needs an owner, purpose, and next action before it is left for review.

Branch reports are evidence, not permission. The report must show the latest commit URL, date, message, ahead/behind counts, changed files, and open pull requests so Lily can recognise the work. Only Lily decides whether a branch is merged, closed, deleted, deployed, or retained.

Issue #1 is the mandatory agent board for every repository batch. Before editing, post one `agent_start` comment with `agent`, `repository`, `branch`, `purpose`, `authorised_scope`, `inspected`, `current_commit`, `planned_files`, and `excluded`. After validation, post one `agent_end` comment with `changed_files`, `checks`, `external_actions`, `verification`, `remaining`, `next_action`, and the final commit or unverified state. Branch batches additionally record `open_pr`. The governance job checks that the current main commit is represented in a structured end record. This records coordination; it does not grant merge, deletion, deployment, or provider authority.

## Portfolio evidence boundary

For the UK-facing and international `work.html` portfolio, store factual captures in `assets/portfolio/` and record URLs, status, titles, visible evidence and permission status in `PORTFOLIO_VISUAL_EVIDENCE.md`. Keep `PORTFOLIO_CASE_STUDIES.md` separate from public HTML copy until each description is owner-approved. A DNS or access failure is a `Preview pending` state, not permission to fabricate a screenshot. Do not reuse V3/local-market projects as UK or international proof; use approved demos, interface studies, or separate approved UK/international builds.

## Where important work lives

Repository Markdown files are the durable handovers for future agents. Use clear dated names for substantial decisions, checklists, simulations, payment instructions, and next-agent tasks. Keep the working source in the repository and record each meaningful batch in Issue #1.

The agent handoff log is `AGENT_HANDOFF_LOG.md`. The reusable handoff structure is `AGENT_HANDOFF_TEMPLATE.md`. The deterministic checker is `scripts/check_caramel_repo.py`. The automated workflow is `.github/workflows/caramel-static-checks.yml`.

Payment documentation is split by purpose. Use `payment.html` for the public, quote-first Wise/Google Pay explanation and the repository payment handovers for the private owner-controlled route. Keep all receiving identifiers, bank details, payment links and private instructions outside public source and GitHub Issues. Read `WISE_AUTOMATED_PAYMENT_CONFIRMATION_NEXT_AGENT_TASK_2026-11-24.md` only when Lily authorises Wise automation.

## Start of every agent batch

Before opening an editor or changing a tracked file, complete the coordination preflight: fetch `origin/main`, compare local `HEAD` with `origin/main`, read the complete `AGENT_HANDOFF_LOG.md`, read the latest detailed handoff, inspect the relevant GitHub Issue comments, inspect the live public routes, and record the current scope. Inherited summaries are orientation only and never replace these checks.

Post the `agent_start` record and complete the task TODO list in Issue #1 before editing. Use the durable fields and checkpoint template in `docs/caramel/AGENT-CHECKPOINT-AND-RESUME-PROTOCOL.md`. Record planned files, excluded work, owner decisions, and provider dependencies before implementation.

Then read `AGENT_SKILLS_INDEX.md` and the smallest applicable `.agent-skills/*/SKILL.md`. Run:

```bash
python3 scripts/check_caramel_repo.py --json
```

Record `REMOTE_STATE`, `HANDOFF_STATE`, `ISSUE_STATE`, `LIVE_STATE`, `CONFLICTS`, and `AUTHORIZED_SCOPE`, plus the current branch, commit, working-tree state, intended scope, and expected files before editing.

## End of every agent batch

Run the checker again. Review `git diff --check`. Record the changed files, checks, open decisions, and exact next action in `AGENT_HANDOFF_LOG.md`. Add a concise progress comment to the relevant Issue. For Lily’s internal studio work, use a concise repository handoff and issue comment, not a formal agency release summary or milestone report unless Lily explicitly asks for one. Commit only the intended files, push when authorised, then verify:

```bash
git status --short --branch
git rev-parse HEAD origin/main
python3 scripts/check_caramel_repo.py --json
```

The expected release state is a clean working tree with local `HEAD` equal to `origin/main`.

## Token conservation and output format

This is Lily’s solo studio, not a generic agency. For internal CDS, Gaia, Lotus OS, and other Lily-owned work, do not generate or offer slide decks, PDFs, screenshots packs, formal release summaries, milestone reports, or client-style sign-off documents unless Lily explicitly asks for that format. Use the smallest useful repository record: source changes, a concise handoff-log entry, a relevant Issue comment, validation evidence, and the next action. Begin the next approved phase instead of drafting ceremonial reporting.

## Offline checker scope

The checker uses Python’s standard library and local Git commands. It checks tracked text files for the retired payment-provider reference, confirms required agent files exist, checks the current branch, checks the upstream branch, verifies local and remote commit alignment, and reports uncommitted changes.

The checker does not send payments, contact clients, open Google Calendar, access Wise or Lloyds, or verify live Web3Forms delivery. Those require owner-controlled testing and belong in the booking-flow controls.

## Current SEO control set

For each of the ten public V5 routes, verify locale, unique title, meta description, one H1, canonical, Open Graph type/URL/title/description/image, sitemap parity, robots behaviour, internal links, CTA targets, form labels/status, image alt text, skip link, main target, named navigation landmarks, structured-data claims and external-link status. The main pricing route is GBP-led; `us.html` is USD-led; `eu.html` is EUR-led but Wise-confirmed at quote date; `payment.html` is the public quote-first Wise/Google Pay route. Confirm that public pricing has explicit amounts or a clearly stated quote/confirmation state; unresolved currency placeholders are a failure. Verify `privacy.html` and `cookies.html` are linked from every public footer, the enquiry form names Web3Forms before submission, and the cookie notice truthfully matches the current absence or presence of non-essential tracking. Parse sitemap XML, confirm its URLs are public and its disallowed utility pages are absent, and confirm `robots.txt` declares the same sitemap. Verify `vercel.json` contains the tested CSP, frame policy, referrer policy, content-type policy and permissions policy. Run the repository checker for source evidence and record live HTTP/content checks separately. Do not infer rankings, traffic, indexing, backlinks, penalties or Core Web Vitals without the relevant external dataset.

## Automated workflow

`.github/workflows/caramel-static-checks.yml` runs the checker on every push and pull request. It uses a read-only repository permission and installs no project dependencies.

## Interruption and resume protocol

If an agent stalls, stop the current process rather than waiting indefinitely. Inspect the terminal and repository state. Keep any completed file changes if they are valid. Run the checker and `git status` before resuming. Continue from the latest handoff-log entry and Issue #1 comment. Never assume that a stalled process completed a commit or push.

If a task ends early or the available token or session budget becomes limited, stop starting new work and record the partial result before the session ends. Add a `CHECKPOINT_UPDATE` to `AGENT_HANDOFF_LOG.md`, update Issue #1, record the current commit, changed files, checks completed, blockers, open decisions, and one next action. A later agent should be able to resume from the repository and Issue #1 alone.

## Payment safety boundary

The approved public payment direction is Wise, with Google Pay available only where the owner’s current Wise route presents it. Do not suggest or implement Stripe, Stripe Link, PayPal, a generic card checkout, bank-transfer instructions or another default provider. Ask for country, currency and quote reference, then Lily sends only the selected Wise route’s private instructions.

Wise options can include an owner-approved payment link, request, account route, approved email or Wisetag search, QR, or Google Pay where enabled in the owner’s account. Never invent or publish a Wise referral URL. Keep payment details, receiving identifiers, referral URLs, access keys, and private records outside public source and Issue #1. The static site does not claim automated recurring billing or automated payment confirmation.
