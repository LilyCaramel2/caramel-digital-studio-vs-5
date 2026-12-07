# Supabase integration handover

## Current status: IDEA ONLY

Lily has not opened a Supabase account. No Supabase integration has started. Do not dispatch Supabase agents, search for hidden Supabase setup, create schemas, create migrations, configure authentication, add storage, add environment variables, or prepare implementation tasks until Lily explicitly confirms that the account exists and authorises the provider phase.

Older repository documents mention Supabase as a possible future application-data layer. Those references are suggestions only and are not implementation evidence.

## Activation gate

Supabase becomes an active workstream only when Lily explicitly confirms both:

1. The Supabase account or project exists.
2. The Supabase setup or integration phase is authorised.

Until then, the current static CDS site remains the active layer and the existing static-to-Next.js workflow remains unchanged.

## First task after activation

After activation, the first agent should record:

- Repository and branch.
- Silo ownership: A, B, or C.
- Supabase project owner and environment.
- Development, preview, and production separation.
- Approved feature requiring Supabase.
- Required records and fields.
- Authentication and roles, if any.
- Row-level security requirements.
- Storage and retention requirements.
- Server-side route and validation boundary.
- Vercel or Render environment ownership.
- Backup, deletion, privacy, access, and testing requirements.

The agent must inspect only the newly supplied or explicitly identified Supabase materials, reuse existing approved work, keep secrets outside GitHub, and record the decision in the handoff log and relevant Issue.

## Prohibited before activation

- No account creation.
- No database or schema creation.
- No migrations.
- No Supabase client package.
- No authentication or storage setup.
- No API routes or server actions.
- No environment variables or secret placeholders presented as configured.
- No agent dispatch for Supabase.

## Completion evidence after activation

A future Supabase batch is complete only when the agent has independently verified the approved project, environment, schema or configuration, security rules, tests, deployment target, handoff entry, and GitHub Issue comment. A plan or architecture document alone is not evidence of implementation.
