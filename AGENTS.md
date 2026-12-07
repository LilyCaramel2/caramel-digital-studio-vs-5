# Agent operating entrypoint

This repository is Caramel Digital Studio V5. Read this file first, then read `AGENT_SKILLS_INDEX.md`, `AGENT_OPERATIONS_AND_TESTING.md`, the complete `AGENT_HANDOFF_LOG.md`, the latest detailed handoff, and the relevant GitHub Issue comments before editing.

## Mandatory preflight

1. Fetch and compare `origin/<branch>` with local `HEAD`.
2. Inspect the current source and live public routes.
3. Read the current handoff log and relevant Issue comments.
4. Record `REMOTE_STATE`, `HANDOFF_STATE`, `ISSUE_STATE`, `LIVE_STATE`, `CONFLICTS`, and `AUTHORIZED_SCOPE`.
5. Inspect `.agent-skills/` and reuse the smallest applicable skill.

## Verified-action rule

Never claim that a commit, push, Issue comment, deployment, validator, audit, or external action completed until the result is independently checked. For GitHub comments, capture the returned URL or re-read the Issue and confirm the comment body. For commits and pushes, confirm `HEAD == origin/main`. For validators and audits, preserve the command result. If a command fails or its result is unclear, report it as unverified and do not write completion language.

## Token and scope rules

Use the smallest useful check. Do not create presentations, PDFs, screenshot packs, formal release summaries, or duplicate handovers for Lily-owned work unless explicitly requested. Do not expand an audit into implementation. Do not introduce Vite. Keep Gaia/Lotus, CDS, client/demo, and shared material separated.

## Future-provider boundary

A suggested Supabase or other provider is an `IDEA`, not an active task. Do not search for hidden setup, dispatch provider agents, create schemas, or prepare integration work until Lily explicitly confirms the account exists and authorises the provider phase.

## End-of-batch record

Update `AGENT_HANDOFF_LOG.md`, add one concise comment to the relevant GitHub Issue, run the applicable checks, and verify all external actions. File any reusable skill under `.agent-skills/<skill-name>/SKILL.md`, validate it, and record its path in the handoff and Issue.
