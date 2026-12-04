# Output Contract

Follow the complete output contract in the applicable verbatim source instruction. Do not omit a source-mandatory deliverable because it is not listed in this summary. Return only task-relevant deliverables unless the source instruction marks them mandatory. Use Markdown and structured JSON where the source requires them, unless the user changes the requested format.

For brand-prompt tasks, follow S01's prompt metadata, complete brand-prompt structure, platform adapters, negative prompts, consistency rules, scoring, JSON format, and required project structure. For product-context tasks, follow S02's master context, context JSON/schema, evidence registry, relevant modular files, agent contexts, compact context, validation report, and versioning. For reference-led creative using Drive or equivalent direct inputs, follow S03/S04/S05's per-reference prompts and images, quality reports, manifest, and upload verification where applicable.

## Possible deliverables

- Brief summary and source/evidence notes.
- Brand prompt and product context.
- Creative direction(s) and post-specific rationale.
- Post copy: headline, body, CTA, hashtags only when requested or useful.
- Platform-specific adaptation and dimensions.
- Reference analysis and post-specific composition brief.
- Individual compiled image-generation prompts.
- Generated image files, only when generation actually occurred.
- Output manifest and quality review.
- Assumptions, unknowns, conflicts, and blocked dependencies.

For every valid reference, create one independent final image, one reference analysis, one unique compiled prompt, one quality status, and one manifest entry. Do not create a collage, contact sheet, or mood board as the final output. Record the actual completed quantity and preserve completed work if execution stops.

## File naming

Use the exact source-defined project folder structure and file names. Use the helper manifest in `../assets/output-manifest-template.md` only when it supplements, and does not replace, a source-required manifest. Create outputs only in an authorized destination. Never write into or alter original input folders. Do not combine distinct reference outputs into a collage or contact sheet, and do not split a composite into supposed final deliverables.

## Status values

- `COMPLETED`: All requested deliverables were produced and applicable checks passed.
- `COMPLETED_WITH_LIMITATIONS`: Useful deliverables are complete, with explicit missing sources, assets, tools, or checks.
- `BLOCKED`: A critical missing input, permission, or tool prevents the requested work.

## Final report

State:

- Brand/product name and source website, if known.
- Sources and assets actually inspected.
- Deliverables actually produced, including locations.
- Image generation or editing tool used, if any.
- Validation gates passed and any failed or unverified checks.
- Assumptions, unknowns, conflicts, and missing assets.
- Final status.
