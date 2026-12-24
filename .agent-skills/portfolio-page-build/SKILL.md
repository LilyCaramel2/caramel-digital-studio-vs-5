---
name: portfolio-page-build
description: Build and review static portfolio pages with evidence-led project cards, owner-controlled image assets, responsive layouts, accessibility, rights checks, and a clean handover. Use when a portfolio or work page needs images, project records, case-study copy, asset preparation, or a later static-to-Next.js migration plan.
---

# Portfolio Page Build

Use this skill for the current static portfolio page and for future reusable portfolio workflows. Keep the present implementation in HTML, CSS, Tailwind CDN, and JavaScript. Treat a future Next.js version as a separate approved phase. This V5 portfolio is UK-facing and international. Do not include V3/local-market evidence, local addresses, local phone numbers, or V3 project framing.

## Discovery gate

Before editing, inspect the current page, shared stylesheet, navigation, design tokens, scripts, local assets, project records, live links, and the latest handoff. Confirm which projects are approved for public display. Separate confirmed evidence, owner-supplied claims, placeholders, and open items.

For Caramel Digital Studio, the current portfolio route is `work.html`. Preserve its lapis-blue V5 visual direction: `#0B1424` base, lapis-tinted glass surfaces,, white type, pink emphasis, spring yellow, grassy green, glass surfaces, editorial spacing, CTA treatment, and responsive behaviour.

## Project record

Create one source record per project before writing a card:

- project name and approved public label;
- owner-approved summary;
- service or role performed;
- deliverables visible in the page;
- approved URL or local demo route;
- image source, creator, licence, and permission status;
- alt text and image purpose;
- date or status when confirmed;
- evidence link stored in the approved C-drive or Google-backed silo;
- publication approval.

Use a small YAML, JSON, or Markdown record. Keep private client details, credentials, unpublished results, and internal notes outside the public page.

## Image workflow

1. Inventory approved local assets before searching or generating anything.
2. Prefer owner-supplied screenshots, approved logos, and original project visuals.
3. Use a found image only with a recorded source URL, creator, licence, retrieval date, and permitted use.
4. Use generated imagery only when the brief approves it and the asset record labels it as generated. Never generate a fake screenshot of a real project.
5. Copy approved assets into a repository `assets/portfolio/` folder with descriptive, stable filenames.
6. Prepare responsive derivatives in WebP or AVIF where supported, with a useful fallback.
7. Preserve aspect ratio, crop intentionally, and keep text inside screenshots readable.
8. Add width, height, `loading="lazy"`, and precise alt text. Use an empty alt value only for decorative images.
9. Keep the first portfolio image eager or high priority only when it is part of the opening viewport.
10. Review colour, contrast, compression, mobile cropping, focus order, reduced motion, and reduced transparency.

Never invent project results, clients, reviews, awards, metrics, live URLs, or permissions. Use an honest project label such as `Interface study` or `Demo build` when that is the approved description. If a live URL fails DNS or cannot be captured, show `Preview pending` and record the exact failure; do not replace it with generated project imagery.

## Portfolio card structure

Use the existing page language and visual patterns. Each card should present:

- image or visual preview;
- project name;
- concise service label;
- one specific outcome or purpose grounded in the project record;
- technology or delivery stage where useful;
- a clear, prominent action such as `View live site`, `Read the case study`, or `Explore the interface`; never make a tiny URL the only discoverable action.

Keep copy affirmative, specific, and free of inflated agency language. Apply `AGENT_LANGUAGE_PROTOCOL.md` and `CARAMEL_WRITING_AUDIT_AGENTIC.md`.

## Static QA

Run the available offline checker. Also inspect:

- all portfolio image paths and fallback paths;
- image dimensions and file size;
- links and `target` behaviour;
- heading order and landmark structure;
- keyboard focus and visible states;
- alt text and decorative-image handling;
- desktop, tablet, and narrow mobile layouts;
- reduced-motion and reduced-transparency preferences;
- source cleanliness and absence of private metadata.

Record findings in the handover. Record each screenshot URL, retrieval status, capture date, source type and permission status in a project evidence document. Leave image acquisition, generation, and publication as separate approval gates.

## Future migration boundary

When the static portfolio receives owner approval, prepare a separate Next.js component plan. At that time, verify the latest supported Next.js and Vercel release in official documentation. Keep the static source as the visual reference and preserve the project-record schema. Add no framework files during the static review batch.

## Handover

Finish every portfolio batch with a Markdown handover containing the inspected route, project records, asset sources and permissions, changed files, QA results, open owner decisions, deployment state, and exactly one next action. Update GitHub Issue #1 for each meaningful batch.
