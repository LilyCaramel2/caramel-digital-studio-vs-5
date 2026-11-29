# Supabase integration prerequisites

## Purpose

This script summarises the final Caramel Digital Studio repository handover and the prerequisites for a future Supabase-connected build. It is a speaking script only. It is not a slide deck, implementation plan, or approval to create a database.

## 1. Current repository state

The repository is a healthy static HTML, CSS, Tailwind CDN, and JavaScript build. The latest coordination commit is `75b1ffc`. All four repository skills pass validation, the deterministic repository checker passes, the working tree is clean, and local `main` matches `origin/main`.

The current site remains the visual and content reference. No Supabase integration, schema, migration, client, environment file, API route, authentication flow, storage bucket, or database configuration is implemented in this repository.

## 2. What the Supabase search found

The repository contains planning references to Supabase in older handover and architecture documents. The main reference is `NEXT_JS_CONNECTED_SYSTEMS_HANDOFF_2026-11-18.md`, which describes Supabase as a future application data layer for PostgreSQL, authentication, row-level security, storage, realtime features, Edge Functions, dashboards, portals, bookings, and operational records.

Those references are architectural notes, not working configuration. No implementation should be inferred from them.

## 3. Approval and sequencing gate

The approved workflow remains static proof first, review second, and connected systems later. Supabase work begins only after Lily identifies the existing source material, confirms the target repository and silo, approves the application phase, and reviews a bounded implementation proposal.

Supabase is currently only an idea. No agent should search for hidden Supabase work, dispatch Supabase tasks, or prepare integration architecture. That work begins only after Lily explicitly confirms that she has opened the account and authorises the setup phase.

## 4. Minimum prerequisites

Before implementation, confirm:

- the named repository and branch;
- the Silo A, B, or C ownership boundary;
- the approved Next.js application phase;
- the Supabase project owner and project environment;
- development, preview, and production separation;
- the data entities and fields required by the approved feature;
- authentication and user roles, if needed;
- row-level security policies;
- storage and retention requirements;
- server-side route and validation boundaries;
- Vercel and any Render environment ownership;
- backup, deletion, privacy, and access procedures;
- test data and acceptance checks.

Secrets, service-role keys, tokens, and private project identifiers remain outside GitHub and handover files.

## 5. Staged connection path

The existing handover proposes this order: preserve the static visual reference; move approved pages to Next.js; establish enquiry and consultation routes; connect CRM workflows; then design Supabase application data; then add workers, operations, measurement, and intelligence as separately approved stages.

Supabase is therefore a later application-data phase, not a reason to alter the current static site.

## 6. Open coordination state

GitHub Issue #1 remains open for agent coordination. GitHub Issue #2 remains open for the approved pricing and bounded client scope: Essential Care R499, Growth Care R699, Pro Care R999, with the approved setup fees and payment terms recorded there. Neither issue authorises Supabase implementation.

There is no Supabase next action at this stage. The next concrete action is whatever Lily explicitly authorises for the current static CDS work. Supabase becomes an active task only after Lily confirms that the account exists and asks agents to begin setup.
