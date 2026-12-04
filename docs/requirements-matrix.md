# Requirements Matrix

Source identifiers: S01 = Autonomous Brand Prompt Generator System; S02 = Universal Product Context Generator; S03 = Autonomous Brand Creative Generation Agent; S04 = Autonomous Brand-Controlled Image Generation Agent; S05 = Strict Reference Fidelity and Humanized Creative Production.

| ID | Source | Requirement | Destination |
|---|---|---|---|
| BR-001 | S01 | Support new and existing brand creation, refresh, personal, corporate, digital, local, and product brands across industries without a universal aesthetic | Source instructions S01; `SKILL.md` |
| BR-002 | S01 | Discover and verify relevant skills; do not execute unreviewed scripts or claim unavailable capabilities | Source instructions S01; `SKILL.md`; `references/execution-map.md` |
| BR-003 | S01 | Use brand inputs and research to create central brand DNA and multiple distinct creative directions | Source instructions S01; `assets/brand-prompt-template.md` |
| BR-006 | S01/S02/S03 | When a website is supplied, extract its actual typography, colors, logo treatment, imagery, layout, spacing, components, and visual effects with page-level evidence; keep measured, estimated, and inferred values distinct | `references/website-visual-extraction.md`; `assets/brand-prompt-template.md` |
| BR-004 | S01 | Generate requested logo, color/accessibility, typography, grid, photography, illustration, mascot, iconography, pattern, voice, packaging, social, website, digital product, and motion prompts | Source instructions S01; `SKILL.md` |
| BR-005 | S01 | Compile reusable platform-aware prompts with negative constraints, metadata, consistency enforcement, correction, scoring, and structured JSON | Source instructions S01; `references/output-contract.md` |
| CT-001 | S02 | Accept website, raw details, documents, images, codebase, existing context, new idea, or context update input modes | Source instructions S02; `references/input-and-research.md` |
| CT-002 | S02 | Research product, business, audience, features, market, competitors, brand, visual, technical, and domain context where applicable | Source instructions S02; `references/execution-map.md` |
| CT-003 | S02 | Preserve evidence, source registry, claim classifications, assumptions, unknowns, conflicts, and source precedence | Source instructions S02; `references/input-and-research.md` |
| CT-004 | S02 | Generate master Markdown and JSON context, relevant modular contexts, downstream agent contexts, and compact context | Source instructions S02; `references/output-contract.md` |
| CT-005 | S02 | Validate factual accuracy, structure, schema, identifiers, evidence links, consistency, and score without inflating results | Source instructions S02; `references/quality-gates.md` |
| CR-001 | S03/S05 | Use supplied Drive folders or equivalent direct uploads, URLs, raw product descriptions, existing context, and brand guidelines. Do not require a complete Drive hierarchy when equivalent inputs are available | Source instructions S03/S05; `SKILL.md`; `docs/conflict-report.md` |
| CR-002 | S03 | Read complete prompt documents, inspect supplied folders/assets, and preserve originals | Source instructions S03; `references/creative-workflow.md` |
| CR-003 | S03 | Generate product context and brand prompt before reference-specific creative; create a unique compiled prompt per reference | Source instructions S03; `references/creative-workflow.md`; `references/prompt-construction.md` |
| CR-004 | S03 | Generate marketing copy from supported product context and protect against unsupported claims | Source instructions S03; `references/creative-workflow.md` |
| CR-005 | S03 | Save prompts, images, quality reports, manifests, and named outputs to the specified structure; verify uploads | Source instructions S03; `references/output-contract.md`; `assets/output-manifest-template.md` |
| IM-001 | S04 | Generate one final image per eligible reference using reference layout, brand prompt identity, product context message, original product, and original logo | Source instructions S04; `references/creative-workflow.md` |
| IM-002 | S04 | Analyze each reference; enforce layout and brand locks; select appropriate generation mode | Source instructions S04; `references/brand-and-asset-guardrails.md` |
| IM-003 | S04 | Preserve logos and products, use deterministic compositing for exact placement, and report absent assets | Source instructions S04; `references/brand-and-asset-guardrails.md` |
| IM-004 | S04 | Apply technical dimensions, eight quality gates, correction loop, scoring, naming, and manifest requirements | Source instructions S04; `references/quality-gates.md`; `references/output-contract.md` |
| RF-001 | S05 | Produce exactly one independent final image for each eligible reference; preserve one-to-one mapping; never use collage/contact sheet as final | Source instructions S05; `SKILL.md`; `references/creative-workflow.md`; `references/output-contract.md` |
| RF-002 | S05 | Inspect every actual reference, record structured measurements and visual attributes, and label estimates without fabrication | Source instructions S05; `references/creative-workflow.md`; `references/brand-and-asset-guardrails.md` |
| RF-003 | S05 | Preserve reference category and visual treatment; map reference color roles to the brand palette while retaining balance | Source instructions S05; `references/brand-and-asset-guardrails.md` |
| RF-004 | S05 | Use humanized art direction and avoid generic effects, invented interfaces, random elements, repetitive layouts, and unsupported copy | Source instructions S05; `references/brand-and-asset-guardrails.md`; `references/quality-gates.md` |
| RF-005 | S05 | Verify reference conditioning, independent output, aspect ratio, asset compositing, file access, and inspection capabilities before production | Source instructions S05; `references/creative-workflow.md`; `references/quality-gates.md` |
| RF-006 | S05 | Apply per-image acceptance tolerances and 100-point score; mandatory failures override score; report actual quantities and resume incomplete batches | Source instructions S05; `references/quality-gates.md`; `references/output-contract.md` |
