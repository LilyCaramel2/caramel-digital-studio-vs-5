---
name: cds-proof-before-proposal
description: Static-first lead conversion workflow for Caramel Digital Studio to prepare a client-specific landing page, website, app prototype or feature preview, define exact pricing and handover scope, and propose paid implementation only after client review.
---

# CDS static proof, pricing and handover before proposal

Use this skill when Caramel Digital Studio wants to show a lead the exact landing page, website, app prototype, blog section, reusable template pack or other defined digital deliverable before requesting approval and payment.

The workflow also applies when a Stage 1 website is complete and CDS is proposing a separately priced Stage 2 feature.

The workflow is:

> Build a client-specific static proof. Show the exact proposed pages, screens or templates. State the exact price and handover scope. Implement the paid deliverable only after approval and payment.

The default proof uses plain HTML, CSS, JavaScript and approved client assets. A CMS, database, framework, public deployment or persistent application begins only when the client approves a Stage 2 scope that requires it.

## Required reference

Read `references/caramel-language-protocol.md` before writing:

- Client-facing page copy.
- Proposal copy.
- Demonstration article copy.
- Pricing and scope text.
- Handover text.

Use the client’s brand kit, existing Stage 1 website, approved facts, source work, photography and supplied language as the content source.

## Definitions

Use these terms precisely:

- **Stage 1:** The contracted website scope already delivered or currently being completed.
- **Stage 1 production site:** The live website and its production branch or deployment.
- **Stage 2 feature:** A separately priced addition proposed after the Stage 1 site is visible and usable.
- **Static HTML proof:** A working set of HTML pages, CSS, JavaScript and local assets that demonstrates the proposed Stage 2 feature.
- **Preview package:** A ZIP containing the static HTML proof, assets and `START-HERE.html`.
- **Client proposal:** The short document or message that names the Stage 2 feature, pages, price, inclusions, exclusions and approval step.
- **Paid implementation:** The production work performed after explicit client approval and payment.

Never replace these terms with “the thing,” “the result,” “the idea,” “the work,” “the project,” or “the build” when the exact deliverable is known.

## Client-brief authority (non-negotiable)

Treat the client’s explicit brief, brand kit, and guidance—and the user’s latest explicit instruction—as locked and controlling. Preserve the specified palette, color roles, typography, visual treatment, domain, URL/path, links, names, content, deliverable, price, scope, ownership, and launch conditions. Never replace them or proactively suggest a conflicting alternative. An existing client domain or exact URL remains the choice; do not recommend purchasing another domain unless the user asks for options or critique.

Generic best practice, SEO advice, research, or agent preference is not grounds to override the brief. Only treat an instruction as an exception when a specific, verifiable legal, technical, security, or accessibility constraint makes it impossible or materially unsafe. Stop, explain evidence to the user, help them communicate the reality to the client, and wait for the authorized decision; never silently change course or label a subjective preference “misguided.” If instructions conflict or a fact is uncertain, preserve the stated choice and ask the user before proposing or changing it. Silence is not approval.

## Core rules

1. **Inspect Stage 1 first.** Review the current website, repository, production branch, brand kit, source work, photography, copy, offers and audience.
2. **Name the Stage 2 feature.** State the exact proposed deliverable, such as “Journal landing page and four reusable editorial templates.”
3. **Use the client’s material.** Use real project names, approved facts, relevant images and the existing visual system.
4. **Build the actual pages.** A Journal proposal contains a working Journal landing page and working Story, Case Study, Thinking and Visual Journal HTML templates. A landing-page proposal contains the working landing page. A campaign proposal contains the working campaign page.
5. **Keep the production site safe.** Use a branch, isolated worktree or isolated copy. Keep the Stage 1 production branch, deployment and handover unchanged.
6. **State Stage 1 and Stage 2 separately.** Name the work already included in Stage 1. Name the proposed Stage 2 work, price, client inputs and exclusions.
7. **Use the smallest technical proof.** Use static HTML when static HTML demonstrates the proposed page or template. Avoid CMS, database, account, paid-service and persistent-infrastructure work before approval.
8. **Present the preview to the client.** Give the client a ZIP with `START-HERE.html`, a visual PDF, or an ordinary preview URL. Do not make GitHub, pull requests, Vercel settings or source code the primary client presentation.
9. **Keep proposals outside production.** Do not merge, publish or deploy the Stage 2 feature before approval and payment.
10. **Apply the language protocol.** Use direct, calm, specific copy. Remove generic agency claims, vague hype, filler, forced contrast, slogans, unsupported claims and the protocol’s forbidden negative term.

For Lily-owned internal work, conserve output and tokens: do not offer or generate slide decks, PDFs, screenshot packs, formal release summaries, milestone reports, or client-style sign-off documents unless Lily explicitly requests that format. Prefer the smallest useful repository record and validation evidence. Client-facing deliverables may use the client’s brand and requested format; internal CDS updates use Lily’s brand only when a visual document is actually requested.

Inspect the repository’s existing skill hierarchy before and during the task. Reuse an applicable skill instead of duplicating it. If a related reusable workflow is missing or developed during the task, add or update the correctly filed Markdown `SKILL.md`, run the official validator, and record its path and purpose in the handoff log and relevant GitHub Issue. Do not leave useful skills only in a local runtime or as loose prompts.

## Workflow

### 1. Define the Stage 2 offer

Write an internal scope record with these fields:

- `stage_1_deliverable`: exact website scope already delivered.
- `stage_1_production_reference`: repository, branch, deployment and current commit.
- `stage_2_feature_name`: exact proposed feature.
- `stage_2_pages`: exact HTML pages included in the preview.
- `stage_2_client_value`: specific client use supported by the feature.
- `stage_2_price`: one-off price or approved pricing basis.
- `stage_2_inclusions`: exact paid implementation tasks.
- `stage_2_exclusions`: work outside the offer.
- `client_inputs`: copy, images, accounts, URLs or approvals supplied by the client.
- `approval_gate`: explicit approval and payment before production implementation.

Example:

> Stage 2 feature: Journal landing page plus Story, Case Study, Thinking and Visual Journal templates. One-off price: R1,500. Production implementation follows client approval and payment.

### 2. Inspect Stage 1

Record the Stage 1 production reference before editing:

- Repository path and remote.
- Production branch.
- Current production commit.
- Live domain.
- Existing page list.
- Existing styles and assets.
- Existing forms and integrations.
- Existing handover documents.

Confirm the proposed Stage 2 feature is absent from the Stage 1 production handover or mark the exact boundary where it remains a proposal.

### 3. Create an isolated static HTML proof

Create a branch or isolated worktree from the Stage 1 production commit. Build the exact pages named in `stage_2_pages`.

For a Journal feature, include:

- `blog.html` — Journal landing page.
- `blog-story.html` — Story template.
- `blog-case-study.html` — Case Study template.
- `blog-thinking.html` — Thinking template.
- `blog-journal.html` — Visual Journal template.
- Shared `styles.css`.
- Shared navigation and local assets.
- Responsive layout rules.
- Private preview metadata.
- A clear Stage 2 proposal label.

For another feature, replace the Journal page list with the exact page list for that feature.

### 4. Write specific demonstration content

Replace generic cards, lorem ipsum, instructions and placeholder titles with client-specific demonstrations.

For the Journal example:

- **Story:** name the approved project and show its context, turning point, detail, image and closing point.
- **Case Study:** state the approved brief, creative direction, route through the work and public result.
- **Thinking:** state the subject, context, point of view and useful action.
- **Visual Journal:** use approved images, image sequence, captions and short observations.

Label demonstration content as a proposal preview. Keep private proposal pages out of search indexing until the client approves publication.

### 5. Run the proof QA pass

Verify:

- Each named HTML page exists.
- Every navigation link opens the intended HTML page.
- Images load from the preview package.
- Alt text describes each image.
- Desktop layout works.
- Narrow mobile layout works.
- Typography, colour, spacing and navigation match the Stage 1 visual system.
- Demonstration copy uses approved facts.
- Proposal pages contain no production credentials or private secrets.
- Proposal pages contain no active production form handling unless the proof requires it.
- Metadata identifies the pages as a private proposal preview.
- Copy passes the Caramel Digital language protocol.
- No generic placeholder language remains.

### 6. Package the exact pages for client review

When the client needs to click through the actual pages, create this package:

```text
dean-journal-preview/
├── START-HERE.html
├── blog.html
├── blog-story.html
├── blog-case-study.html
├── blog-thinking.html
├── blog-journal.html
├── styles.css
├── script.js
└── assets/
```

`START-HERE.html` must contain:

- Client and feature name.
- “Private Stage 2 proposal preview.”
- Link to the feature landing page.
- Link to every promised template.
- Exact one-off price.
- Statement that the Stage 1 production site remains unchanged.
- Instruction to open the file locally.

Use a PDF only as an additional scope and pricing document. A PDF screenshot cannot replace the actual HTML preview when the client needs to inspect reusable templates.

### 7. Write the client offer

Use this structure:

1. **Stage 1 status:** name the website already delivered or being handed over.
2. **Stage 2 feature:** name the exact proposed feature.
3. **Preview contents:** list every HTML page or reusable template.
4. **Client freedom:** state which copy, images, subjects and creative decisions the client controls.
5. **Price:** state the exact one-off price.
6. **Included work:** list implementation and handover tasks.
7. **Excluded work:** list ongoing writing, publishing, social management, paid advertising, CMS work or other excluded services.
8. **Approval gate:** state that production implementation follows approval and payment.
9. **Existing Stage 1 inclusions:** state any Stage 1 work that remains included, such as adding three social-profile links after the client sends the URLs.

Keep technical terms out of the client message unless the client asks for the implementation details.

### 8. Preserve the Stage 1 boundary

Before sending the preview:

- Confirm the Stage 1 production branch is unchanged.
- Confirm the Stage 1 live deployment is unchanged.
- Confirm the Stage 1 handover excludes the proposed Stage 2 feature.
- Confirm the Stage 2 branch is separate.
- Confirm no public deployment was created unless explicitly approved.
- Confirm the ZIP contains no credentials, tokens or private configuration.

### 9. Implement Stage 2 after approval and payment

After explicit approval and payment:

1. Confirm the final Stage 2 page list and content responsibility.
2. Replace demonstration content with approved production content.
3. Add only the integrations included in the agreed scope.
4. Run the production QA pass.
5. Deploy through the established Stage 1 production workflow.
6. Record the delivered Stage 2 feature in the updated handover.

## Upsell architecture

Use Stage 1 to establish the client’s current website and introduce credible future options. Mention future capabilities as a structured roadmap, then propose only the capability connected to an expressed client interest or a clear business need.

### Seed future options during Stage 1

Record future options in the internal project notes or next-stage proposal. Examples include:

- Blog or Journal publishing.
- Reusable blog template pack.
- Content and keyword planning.
- Media library.
- HubSpot pipeline or CRM connection.
- Next.js migration when scale or maintenance requires it.
- Additional landing pages.
- Campaign pages.
- App or portal prototype.
- Analytics, reporting or conversion improvements.

Describe each option by its user, function, scope and decision required. Avoid presenting a future option as an included Stage 1 deliverable.

### Convert expressed interest into a specific offer

When a client expresses interest in blogging, publishing, lead capture or another future capability:

1. Name the exact proposed deliverable.
2. Build the relevant static HTML proof or template pack.
3. Show the actual page, screen, template or workflow preview.
4. State the one-off price and included work.
5. State the client’s responsibilities.
6. State the ongoing service options separately.
7. Request approval and payment before production implementation.

A client who wants to write their own blog posts should receive a self-publishing template-pack offer. A client who wants CDS to plan, write and optimise blog content should receive a separate managed-content offer.

## Blog and SEO offer boundary

Always separate these two offers:

### Self-publishing blog template pack

The template-pack offer may include:

- Blog or Journal landing page.
- Reusable Story, Case Study, Thinking and Visual Journal templates.
- Responsive HTML and CSS.
- Image and caption structure.
- Basic metadata fields.
- Publishing instructions or handover.

The client chooses topics, writes content, selects images and publishes each article. CDS can provide a separate review or editing service when priced separately.

### CDS-managed blog content and SEO service

The managed service may include:

- A content and keyword planner prepared months in advance.
- Search-intent mapping for planned articles.
- Keyword allocation across article topics.
- Duplicate-topic and keyword-cannibalisation checks.
- Article outlines and approved content production.
- Internal links between related articles and service pages.
- FAQ sections based on the article subject and search intent.
- Metadata, headings and on-page SEO structure.
- Off-page SEO actions included in the approved scope.
- Publishing schedule and performance review.

State the planning period, article count, review rounds, publishing responsibility, link-building activity and reporting period in the paid scope.

### SEO claims rule

Never promise search rankings, traffic volume, lead volume or a specific publication date for search visibility. State the work performed and the factors that remain outside CDS control, such as competition, search-engine changes, domain authority, technical performance and client approval timing.

Use wording such as:

> The service prepares and publishes search-informed content with keyword planning, internal links, FAQ sections and the agreed off-page SEO actions. Search position and traffic remain performance outcomes rather than guaranteed deliverables.

Do not describe a client-written template-pack article as SEO-managed content. A reusable template provides structure. The managed SEO service provides planning, content, optimisation, internal linking, FAQs and approved off-page work.

## Currency and payment boundary

Keep display currency, pricing policy and payment settlement separate. When a proposal serves clients in multiple currencies, state the approved regional prices and use a live public converter link for informational comparison when useful. Label the link as an informational conversion route. Do not hard-code a live exchange rate as a permanent application rate.

Do not describe Wise, a bank, Google Pay or another provider as connected payment processing unless the integration has been implemented, configured and tested. Keep receiving instructions, fees, account availability and settlement currency in the approved payment section rather than implying that a converter link completes payment. Keep private account details, credentials and receiving information out of source control.

## Blog template-pack reference

Read `references/blog-template-pack-pricing-handover.md` when the offer includes a blog or Journal template pack, self-publishing setup or publishing handover. The reference defines the line-item pricing structure, payment and support fields, setup scope, ownership boundary, test publication and acceptance checklist.

## Decision rules

### Use a static HTML proof

Use static HTML, CSS, JavaScript and local assets when the client needs to evaluate page structure, art direction, copy, navigation, image treatment or reusable templates.

### Scope a larger implementation

Scope a CMS, database, account system or integration after the client approves the static HTML proof and the feature requires managed content, user accounts, stored records, workflows or external services.

When a future provider such as Supabase is merely mentioned, treat it as `IDEA` only. Do not search for hidden setup or prepare provider work until the owner explicitly confirms that the account exists and the provider phase is authorised. Only after activation should agents distinguish `PLANNED`, `IMPLEMENTED`, `PENDING`, and `UNKNOWN` evidence.

### Stop for approval

Pause before:

- Public deployment.
- Production merge.
- DNS change.
- Paid service or recurring subscription.
- CMS or database creation.
- Use of client material without permission.
- Client-facing claims outside the approved facts.

## Reusable client message

> I have prepared a working static HTML preview of the proposed [exact Stage 2 feature].
>
> Open `START-HERE.html` and click through the [exact landing page name] and [exact template names].
>
> The one-off price for [exact Stage 2 feature] is [price]. The price includes [exact inclusions].
>
> The Stage 1 production website remains unchanged while you review the preview.
>
> Production implementation begins after approval and payment.

## Final checklist

- [ ] Stage 1 production reference recorded.
- [ ] Stage 2 feature named precisely.
- [ ] Exact HTML page list recorded.
- [ ] Actual landing page built.
- [ ] Every promised reusable template built.
- [ ] Client-specific demonstration content used.
- [ ] Shared styles, navigation and local assets included.
- [ ] Desktop and mobile QA completed.
- [ ] Private preview metadata applied.
- [ ] No credentials or production secrets included.
- [ ] ZIP contains `START-HERE.html`.
- [ ] Client can open the actual pages without GitHub or Vercel knowledge.
- [ ] Price stated.
- [ ] Inclusions stated.
- [ ] Exclusions stated.
- [ ] Client inputs stated.
- [ ] Approval and payment gate stated.
- [ ] Stage 1 production files remain unchanged.
### Preview verification rule

Treat a green deployment or preview-integration check as provider evidence only. Verify the exact URL posted by the integration with a direct request or authenticated browser check. Record `accessible`, `auth-gated`, `404`, or `unverified`; never describe a deployment as a usable preview when access has not been tested.

## Review-only PR comment pattern

When a proof or preview is under review, state the exact file scope, approval gate, deployment evidence, direct access result, and remaining owner decision. Separate a provider’s successful deployment from a usable preview. Use `preview access unverified/auth-gated` for login redirects, 404 responses, or untested access, and label a comment `DRAFT` until posted and reread.
