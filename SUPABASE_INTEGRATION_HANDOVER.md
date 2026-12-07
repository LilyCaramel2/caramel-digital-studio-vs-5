# Supabase integration handover

## Current status: IDEA ONLY

Lily has not opened a Supabase account. No Supabase integration has started. Do not dispatch Supabase agents, search for hidden Supabase setup, create schemas, create migrations, configure authentication, add storage, add environment variables, or prepare implementation tasks until Lily explicitly confirms that the account exists and authorises the provider phase.

Older repository documents mention Supabase as a possible future application-data layer. Those references are suggestions only and are not implementation evidence.

## Future cryptography note — not an active task

Cloudflare documents support for post-quantum **hybrid key agreement** on TLS 1.3 connections using `X25519MLKEM768`, while noting that a connection is only post-quantum protected when the client also supports the hybrid agreement. Cloudflare also documents support for hybrid key agreement between its edge and compatible origins, plus more limited post-quantum signature support on origin-facing features. This does **not** mean that every request, origin, certificate signature, application secret, database record, or Supabase connection is automatically post-quantum secure. The actual negotiated algorithm and the Cloudflare-to-origin path must be checked. [Cloudflare PQC overview](https://developers.cloudflare.com/ssl/post-quantum-cryptography/) [Cloudflare PQC to origin](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-to-origin/)

NIST FIPS 203 standardises ML-KEM as a key-encapsulation mechanism with parameter sets ML-KEM-512, ML-KEM-768, and ML-KEM-1024. This repository does not select an algorithm or claim compliance. Any future choice must be made against the actual providers, libraries, protocols, client compatibility, and data-retention period. [NIST FIPS 203](https://csrc.nist.gov/pubs/fips/203/final)

When the provider phase is explicitly activated, evaluate envelope encryption rather than putting long-lived plaintext keys in the application or database: generate a per-record or per-write data-encryption key where appropriate, encrypt the data locally, wrap that key with a centrally protected key-encryption key, and store only the ciphertext, wrapped key, key identifier, and required metadata. The key-encryption key must remain in the selected KMS or secret-management system. Define cryptoperiods, rotation, incident rotation, access separation, audit logging, backup/recovery, and re-wrapping before implementation. These are planning principles, not a present Supabase schema or migration. [NIST SP 800-57 Part 1](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final) [Google Cloud envelope encryption guidance](https://docs.cloud.google.com/kms/docs/envelope-encryption) [OWASP Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)

Cloudflare's current visibility tooling can expose negotiated visitor and origin key-exchange groups in analytics and logs. If this is revisited, verify actual negotiated connections and document the limits instead of inferring protection from DNS or proxying alone. [Cloudflare PQ visibility](https://blog.cloudflare.com/post-quantum-visibility/)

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
