# Agent operating entrypoint

This repository is Caramel Digital Studio V5. Read this file first, then read `AGENT_SKILLS_INDEX.md`, `AGENT_OPERATIONS_AND_TESTING.md`, the complete `AGENT_HANDOFF_LOG.md`, the latest detailed handoff, and the relevant GitHub Issue comments before editing.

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
