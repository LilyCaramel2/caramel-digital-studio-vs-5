# Agent skills index

This repository contains the readable Markdown skill files agents should use for CDS V5 work. Start with the root `AGENTS.md`, then read the relevant `SKILL.md` directly from this tree. These are repository instructions, not `.skill` archives.

## Load order for every new batch

1. Read `AGENT_HANDOFF_LOG.md` and the latest detailed handoff.
2. Read the latest comments on the relevant GitHub Issue, normally Issue #1 for coordination and Issue #2 for approved pricing.
3. Fetch and compare `origin/main`, inspect the live public routes, and record the preflight state before changing a tracked file.
4. Load the smallest applicable skill below.

## Skill hierarchy

### Shared reusable workflows

- `.agent-skills/agentic-studio-build/SKILL.md` — reusable multi-agent website and connected-system workflow. Use for staged builds, migrations, provider integrations, handovers, and shared repositories.
- `.agent-skills/cds-proof-before-proposal/SKILL.md` — static proof, feature preview, maintenance audit, link/SEO/accessibility QA, approval gates, and production handoff. Use when a real page or repair must be reviewed before production work.

### Caramel Digital Studio

- `.agent-skills/caramel-digital-studio/SKILL.md` — CDS-specific visual, copy, pricing, consultation, payment-boundary, repository, and handoff rules.
- `.agent-skills/portfolio-page-build/SKILL.md` — evidence-led portfolio screenshots, project records, case-study copy, prominent live-site actions, responsive QA, and honest unavailable-preview handling.

### Gaia and Lotus OS

- `.agent-skills/lotus-os-gaia/SKILL.md` — Gaia/Lotus OS work only. Keep it separate from CDS and client work.

### Current review references

- [`docs/caramel/V3-V5-SEO-MIGRATION-CHECKLIST-AND-CONTENT-SCHEDULE.md`](https://github.com/LilyCaramel2/caramel-digital-studio-vs-5/blob/caramel/seo-migration-schedule-2026-12-04/docs/caramel/V3-V5-SEO-MIGRATION-CHECKLIST-AND-CONTENT-SCHEDULE.md) — SEO migration and content schedule currently on preview branch `caramel/seo-migration-schedule-2026-12-04`; review the branch before merge or adoption. Issue #1 should link to this document and record agent activity, not contain the document body.

## Related-skill filing rule

Every agent must inspect the existing `.agent-skills/` hierarchy before and during a task. If a relevant skill already exists, read and reuse it rather than creating a duplicate. If the task requires a related skill that is missing, or the agent develops a reusable workflow, add or update its readable Markdown `SKILL.md` in the correct hierarchy, validate it with the official skill validator, and record the skill path and reason in `AGENT_HANDOFF_LOG.md` and the relevant GitHub Issue. Do not leave skills only in a local runtime, unnamed files, loose prompts, or unlogged copies. Keep Gaia/Lotus, CDS, client/demo, and shared skills in their correct silo or repository location.

Treat merely suggested future services as `IDEA` only. Do not search for hidden configuration, create architecture, dispatch agents, or prepare implementation tasks for Supabase or another future provider until Lily explicitly confirms that the account exists and setup work is approved.

## Solo-studio operating rule

Caramel Digital Studio is Lily’s solo studio. Agents work for the owner and for named client projects only when Lily identifies them as client work. Do not generate formal agency release summaries, milestone reports, pitch decks, or client-style sign-off packets for Lily’s internal studio work unless she explicitly requests them. Record what the next agent needs in the repository handoff log, the relevant Markdown handoff, and GitHub Issue comments. Begin the next approved phase instead of preparing a ceremonial report.

## Token-conservation rule

Treat presentations, slide decks, PDFs, screenshots, visual release packs, and duplicate summaries as expensive optional outputs. Do not offer or generate them for internal CDS, Gaia, Lotus OS, or other Lily-owned work unless Lily explicitly requests that format. Prefer the smallest useful repository artefact: source changes, one concise Markdown handoff entry, one relevant Issue comment, and the next action. If visual proof is needed, run the lightest render or screenshot check that answers the question and keep the result as validation evidence rather than creating a presentation.

## End-of-batch record

Update `AGENT_HANDOFF_LOG.md` with the inspected state, exact files, validation, open decisions, exclusions, commit, and one next action. Add the same concise coordination result to the relevant GitHub Issue. Keep heavy source material in the repository or approved silo; do not create duplicate skills or loose local-only instructions.
