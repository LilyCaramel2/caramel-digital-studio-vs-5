---
name: agentic-studio-build
description: Plan and deliver staged client websites and digital systems across industries, stacks, and project sizes. Use for repository handovers, static-to-application migrations, provider integrations, client voice rules, visual preservation, and agent coordination.
---

# Agentic Studio Build

Use this skill for reusable client-build workflows where several agents or project phases share one repository and delivery record.

## Coordination board contract

Use the repository’s designated coordination Issue, normally Issue #1, for agent evidence only. Before editing, post one concise `agent_start` record containing `agent`, `repository`, `branch`, `purpose`, `authorised_scope`, `inspected`, `current_commit`, `planned_files`, and `excluded`. After validation, post one `agent_end` record containing `changed_files`, `checks`, `external_actions`, `verification`, `remaining`, `next_action`, and the final commit or unverified state. For branch work also record the latest commit URL, divergence, changed files, and pull-request state.

Treat Issue comments and repository notes as coordination evidence, never as owner permission. Never infer approval to merge, close, delete, deploy, or activate a provider from an age threshold, an issue entry, or a handoff. Verify every external action independently and report unclear results as unverified.

### Append-only handoff integrity

Treat `AGENT_HANDOFF_LOG.md` as an append-only record, not a disposable task summary. Before editing it, verify the title, operating-rule paragraph, dated-entry count, line count, and latest entries. Append the new dated record; never replace the file with a shortened handoff, rewrite history, or retain only the current task. Review the exact diff and require the governance checker to pass its content-integrity assertions before commit.

If the log is unexpectedly shorter, missing its title or operating rules, missing dated history, or contains a destructive deletion, stop implementation and recover it from the last good Git commit or another verified repository source. Preserve the later verified events as appended recovery entries, record the regression and source commit, and validate again. Do not repeat a completed audit merely because a checklist was already recorded: use the existing evidence, run only the smallest missing check, and proceed to the next authorised action.

### External status and runtime-warning evidence

Classify CI evidence separately: a job or step conclusion determines pass/fail; a runtime deprecation annotation is a warning to schedule for maintenance, not a failed check. Record the affected action and runtime warning without claiming that the warning changed application behaviour. For deployments, distinguish provider deployment success, a preview URL posted by the integration, and direct HTTP/browser access. A provider success with a 404, login redirect, or untested URL is `deployment complete; preview access unverified`, not a working public preview.

Keep substantive checklists, schedules, architecture notes, and handovers as Markdown files in the repository’s documentation tree. Link to those files from the Issue; do not paste the document body into the coordination Issue. Use `docs/<area>/` when the material is reusable project documentation and add its path to the repository skill index when agents need it during preflight.

When a project contains `AGENT_LANGUAGE_PROTOCOL.md`, load it as the shared baseline for agent communication, public copy, client replies, invoices, forms, chatbots, translations, and handovers. When `CARAMEL_WRITING_AUDIT_AGENTIC.md` exists, apply its purpose, meaning, voice, language, and delivery passes. Apply client-specific voice rules after the shared baseline and keep each domain’s identity separate.

## Discovery gate

Before editing, run a coordination preflight. Fetch the remote and record the branch, local `HEAD`, `origin/<branch>`, working-tree state, and latest commits. Read the complete current handoff log, latest detailed handoff, issue board and latest comments, current source, live route, and approved brand or content references. Compare remote and local history before deciding the checkout is current. If another agent has advanced the remote or the records disagree, reconcile first, rebase or reclone, and do not force-push.

Record `REMOTE_STATE`, `HANDOFF_STATE`, `ISSUE_STATE`, `LIVE_STATE`, `CONFLICTS`, and `AUTHORIZED_SCOPE` before changing a tracked file. Treat inherited summaries as orientation only, never as a substitute for the current repository, handoff, issue, or live checks.

Before and during the task, inspect the repository skill hierarchy. Reuse an applicable skill rather than creating a duplicate. When a related skill is missing or a reusable workflow is developed, add or update the correctly filed Markdown `SKILL.md`, run the official validator, and record its path and purpose in the handoff log and relevant GitHub Issue. Never leave a useful skill only in a local runtime or as an unfiled prompt.

Read the project handover, issue board, current source, and any approved brand or content references. Separate confirmed decisions, recommendations, placeholders, and open questions.

Treat a merely suggested future provider such as Supabase as `IDEA` only. Do not search for hidden setup, dispatch provider agents, create schemas, or prepare integration tasks until the owner explicitly confirms that the account exists and the provider phase is authorised. Once activated, distinguish `PLANNED`, `IMPLEMENTED`, `PENDING`, and `UNKNOWN` evidence and reconcile existing work before creating anything new.

## Preserve the current layer

Keep the existing stack until the owner approves a migration. Extend the current implementation with native patterns. Treat a future framework as a separate phase with a written architecture handoff and a review checkpoint.

For every website, build the static HTML, CSS, Tailwind, and JavaScript version first. Complete review and owner approval before moving that approved site to Next.js. Keep application, CRM, database, hosting, project-operations, and chatbot work in the later connected-systems phase.

When a migration is on hold, keep the current layer healthy and deliver approved static improvements, QA, documentation, and handovers before resuming connected systems.

Avoid mixing framework files into a static site. Keep provider integrations proportionate to the current layer. Use placeholders for owner-supplied URLs, keys, account IDs, and schedules.

Prefer local open-source models and deterministic tools. Use free tiers where they meet the task. Require explicit owner approval before paid APIs or unnecessary hosted processing. Protect source, prompts, client records, and intellectual property. Conserve tokens with bounded batches, concise Markdown handovers, local references, cached research, and file-based transfer.

Use Google Workspace as the default low-cost coordination and file layer when client Gmail or free Workspace access is available. Use Gemini or Gemma where approved. Keep PDFs, media, research, and handovers in the owner-approved C-drive silo or approved Google-backed storage. Let Linear, Render, Supabase, GitHub Issues, and similar systems reference those files through controlled links. Record ownership, access, privacy, retention, and link status.

When model routing or Render work is proposed, read `MODEL_ROUTING_AND_RENDER_INTEGRATION_HANDOVER.md`. Separate local model execution, Google Workspace permissions, public web-service ingress, webhook products, private services, and background workers. Keep credentials and payment authorisation in their approved control boundaries.

When `CARAMEL_OPERATING_SYSTEM_MODEL_ROUTING_SUMMARY_2026-11-25.md` exists, use its verified, pending, and future labels. Require runtime configuration, endpoint configuration, security controls, and test evidence before calling a route ready.

At migration time, verify the latest stable Next.js release and official Vercel guidance. Select the supported release that fits the project; keep the framework version as a dated decision rather than treating an older minor version as permanent.

## Stage the work

1. **Baseline:** inspect and record the current source, live behaviour, visual system, content, and risks.
2. **Review build:** make the smallest useful change with reversible source edits.
3. **Validation:** run content, link, accessibility, responsive, form, and visual checks.
4. **Owner review:** record decisions and open items before merge or publication.
5. **Connected systems:** introduce CRM, database, hosting services, project operations, and automation through an explicit architecture phase.
6. **Handover:** leave a concise Markdown record and one clear next action.

## Provider integration pattern

For each integration, record the provider, account owner, purpose, data fields, URL or key status, privacy considerations, test method, fallback path, and phase. Keep secrets out of source. Keep forms and booking journeys usable before provider automation is complete.

For a static Web3Forms integration, inspect the existing form marker, hidden access-key field, JavaScript submission handler, status element, success state, error state, and direct-contact fallback before adding a second form. Reuse the established field names and provider route. Keep any active browser-side provider key confined to the approved project source and keep review drafts on placeholders.

For a manual payment route, document the payment method, owner receipt check, confirmation sequence, private-data boundary, client email templates, and full booking-flow test. Test enquiry, payment instruction, payment confirmation, calendar invitation, meeting link, reminder, rescheduling, and cancellation as separate states.

Let the client choose from the owner-approved payment menu. Record country, preferred method, selected route, amount, receipt reference, and confirmation state. Keep optional referral links as owner-supplied placeholders until the owner provides the final URL. Keep launch-phase payment decisions separate from future provider discovery.

When a repository has an operations guide and named payment handovers, read the operations guide first and follow its file map. Preserve the distinction between client-facing instructions, private templates, simulations, test checklists, and future automation tasks.

## Language and audience

Choose the audience and language variant before writing. Use UK English for UK and South African audiences. Use US English for US audiences. Use plain, specific, affirmative sentences.

Describe the offer, function, value, requirements, and next step. Avoid generic AI or agency language, inflated claims, invented evidence, negative comparisons, exclusion-led copy, and long em dashes. Avoid `not`, `real`, `actual`, and `human` unless a precise technical or role-specific context requires them. Use roles such as agent, developer, orchestrator, owner, user, and person. Describe AI as a tool that extends capability.

## Visual preservation

Treat approved colour tokens, typography, layout, spacing, component patterns, interaction states, and content as locked. Add new material through existing design tokens and components. Check desktop, mobile, focus, loading, error, reduced-motion, and reduced-transparency states where relevant.

## Handover format

Use a Markdown handover containing:

- task and owner outcome;
- repository, branch, environment, and checkpoint;
- source and issue references inspected;
- confirmed decisions and assumptions;
- completed files and changes;
- validation results;
- open decisions and required owner inputs;
- deployment state;
- one next action;
- commit and issue references.

Create the handover at task start with the baseline state and intended scope. Keep adding findings, decisions, changed files, checks, and open items during the task. Finish with one clear continuation action so a later agent can resume after a context limit, token interruption, or handoff.

The first handover entry must state the remote commit comparison, latest Issue comments read, live routes checked, conflicts found, and the exact authorized scope. This prevents one agent from building on another agent’s unreviewed work.

Use GitHub Issues as the coordination board. Write one concise start and end record per meaningful batch. Use Markdown handovers and checklists for substantive documentation, then link them from the Issue. For Lily-owned internal work, do not offer or generate presentations, PDFs, screenshots packs, formal release summaries, milestone reports, or client-style sign-off documents unless Lily explicitly requests the format. Use presentations only when the owner explicitly requests a client pitch or presentation.

## Delivery gate

Before merge or publication, confirm that the intended layer remains intact, locked decisions remain preserved, new copy follows the audience rules, links and forms work, accessibility checks pass or have recorded findings, credentials remain protected, and owner approval is recorded.

Always leave the completed handover and coordination update, including for review builds and partial implementation batches.

## Review-only PR comment pattern

When drafting a review-only PR comment, state the changed-file scope, checklist status, unresolved blockers, exact provider/deployment evidence, direct access result, owner decision required, and what the action does not authorise. Use `deployment complete; preview access unverified/auth-gated` for a login redirect, 404, or untested preview. Label the text `DRAFT` unless it has actually been posted and reread.
