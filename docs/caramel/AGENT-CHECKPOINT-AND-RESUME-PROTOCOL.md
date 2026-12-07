# Agent checkpoint and resume protocol

**Repository:** `LilyCaramel2/caramel-digital-studio-vs-5`

**Purpose:** Keep agent work recoverable when a session, token budget, process, browser connection, or external dependency ends before the task is complete.

## Core rule

Log the intended work before editing a tracked file. The repository and GitHub Issue #1 must contain the task plan, authorised scope, excluded scope, current state, and next safe action before implementation begins.

A task plan is coordination evidence. It does not grant permission to merge, deploy, delete, activate a provider, change payment routes, or change production settings.

## Start record

Use one `agent_start` comment in Issue #1 before implementation. Include:

```text
agent_start=YYYY-MM-DD task name
agent=<agent or instance>
repository=<owner/repository>
branch=<branch>
purpose=<plain-language purpose>
authorised_scope=<approved files and actions>
inspected=<remote commit, handover, Issues, live routes, skills and checks read>
current_commit=<full SHA>
planned_files=<files allowed to change>
excluded=<work kept outside this batch>
```

Then write the task list with explicit states:

```text
TODO:
- [ ] task

IN_PROGRESS:
- [ ] task

BLOCKED:
- [ ] task and owner or external dependency

OWNER_DECISION_REQUIRED:
- [ ] decision

DONE:
- [x] task
```

## Checkpoint before interruption

When tokens, time, context, a browser session, a provider key, or an external service becomes a constraint, stop starting new work. Write a checkpoint before the session ends.

The checkpoint must state:

```text
CHECKPOINT_UPDATE=YYYY-MM-DD task name
completed=<verified completed items>
in_progress=<item currently being worked on>
changed_files=<tracked and untracked files>
current_commit=<full SHA>
working_tree=<clean or exact status>
checks=<commands and results>
blocked=<dependency or owner decision>
remaining=<unfinished items>
next_action=<one safe action for the next agent>
```

Save valid work in the repository, commit only the intended files, push only within the authorised scope, and independently verify every result. A partial task is a useful handover when its state is explicit.

## Resume protocol

The returning or replacement agent reads, in order:

1. `AGENTS.md`.
2. `AGENT_SKILLS_INDEX.md` and the smallest applicable repository skill.
3. `AGENT_OPERATIONS_AND_TESTING.md`.
4. The complete `AGENT_HANDOFF_LOG.md`.
5. The latest detailed handoff and the latest Issue #1 comments.
6. The remote branch and current local checkout.
7. The live route or provider status relevant to the task.

The agent then writes a new `agent_start` record that names the prior checkpoint, confirms the current commit, and states the resumed scope.

## Provider and credential boundary

Provider keys remain owner-supplied, private and outside Markdown, Issues, public source and commits. Record that a key is awaited, supplied through an approved private channel, or validated without recording its value. Supabase remains an IDEA until the owner confirms the account exists and authorises the provider phase.

## End record

After validation, add one `agent_end` comment to Issue #1 and one dated entry to `AGENT_HANDOFF_LOG.md`. Include:

```text
agent_end=YYYY-MM-DD task name
changed_files=<exact files>
checks=<commands and results>
external_actions=<Issue, branch, push or provider actions>
verification=<independent verification>
remaining=<open work>
next_action=<one safe action>
final_commit=<full SHA or unverified>
open_pr=<URL or none>
```

The next agent must be able to continue from the repository and Issue #1 without relying on a private conversation summary.
