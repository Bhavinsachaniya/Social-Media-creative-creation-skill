# Execution Map

This map routes work through the verbatim source instructions. Read each applicable source file completely. Do not treat this summary as a replacement for a source file. S05 adds strict one-reference-to-one-image production requirements and accepts equivalent direct inputs without requiring the full Drive hierarchy.

For reference-led work, S05 is the controlling source for input acquisition, image analysis, output cardinality, visual treatment, and acceptance scoring across S01-S04. S06 supplies the implementation controls, schemas, provider contract, persistent state, and validation workflow. Keep source-instruction files verbatim.

## Task routing

| User request | Required sequence |
|---|---|
| Product research or reusable product context | S02 → requested context outputs → S02 validation |
| Brand strategy, brand prompt, or identity system | S02 when product evidence is needed → website visual extraction when a URL is supplied → S01 → brand prompt QA |
| Brand prompt with supplied complete factual context | S01 → brand prompt QA; use S02 only if more research/context was requested or required |
| Social post concepts, copy, or prompts without image generation | S02 if research is needed → S01 for identity → S03/S05 copy and reference-specific creative rules |
| Reference-led social creative from Drive or equivalent direct inputs | S02 → S01 → inspect each reference → S03/S04/S05 → per-reference image generation/compositing → quality reports and manifest |
| Image generation from references and original product/logo assets | S02 → S01 → S03/S04/S05; one independent final image, analysis, prompt, and manifest entry per eligible reference |
| Existing context or brand update | Read existing context and instructions → S02/S01 as applicable → preserve version history and record changes |

## Dependency gates

1. **Product facts:** Do not generate factual claims until the source is inspected. If none is available, mark facts unknown and restrict work to generic structure or proposed creative direction.
2. **Brand identity:** Use an approved brand prompt when supplied. Otherwise generate one from S01 and label it draft until the user or workflow approves it.
3. **Input path:** Use the supplied Drive workspace when available. Otherwise accept directly supplied reference images, image URLs, logos, product images, and context. Do not require a full Drive hierarchy when equivalent inputs are available.
4. **Reference image:** S04/S05 reference-controlled output requires an accessible actual reference. Inspect it; do not infer its layout from the filename. Attach the actual reference to generation. If the tool cannot take that image as input, do not claim strict reference fidelity or continue the batch with that unsuitable tool.
5. **Per-reference output:** Produce one independent final image for every eligible reference. Do not use a collage, contact sheet, or mood board as the final output. Do not reuse one design template across different references.
6. **Product/logo:** Use exact originals when the creative requires them. If absent, do not invent them. Block only references that depend on the missing mandatory asset; use another S05-supported mode for other references where it satisfies the brief.
7. **Generation and upload:** Use only available authorized tools. Verify individual output files and uploads. Otherwise report the prompt or local file result without claiming remote completion.

For a supplied brand website, website visual extraction is a required dependency of the brand prompt. If the site is inaccessible, record the failed URL and pages, use any supplied brand guidelines or assets as available evidence, and label every inferred fallback. Do not describe a proposed palette, font, or style as extracted from the site.

For every S05 creative, save reference analysis, compiled prompt, final image, quality report, and manifest status separately. Preserve completed outputs when a batch stops. Resume from the first incomplete reference and do not regenerate approved outputs without cause.

## Specialist roles

S01 and S03 describe multiple specialist agents. When agent delegation is supported and useful, assign independent research or review tasks without sharing mutable output files. Otherwise perform each specialist responsibility as a distinct sequential stage: research, strategy, audience, creative direction, identity, color, typography, visual assets, voice, design system, prompt engineering, and QA. Do not claim separate agents were used when they were not.

## Source precedence

- User's explicit task requirements govern the requested scope and deliverables.
- User-supplied approved brand guidelines govern identity.
- Supplied original logo and product assets govern exact appearance.
- Directly observed official product behavior governs existing product facts.
- Current authoritative business documents govern policies.
- External sources support market claims; cite them and retain limitations.
- Generated recommendations remain proposed until approved.

Preserve conflicting evidence. Do not silently resolve a material conflict.
