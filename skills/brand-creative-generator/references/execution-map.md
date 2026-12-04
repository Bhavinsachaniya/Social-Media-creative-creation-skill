# Execution Map

This map routes work through the verbatim source instructions. Read each applicable source file completely. Do not treat this summary as a replacement for a source file.

## Task routing

| User request | Required sequence |
|---|---|
| Product research or reusable product context | S02 → requested context outputs → S02 validation |
| Brand strategy, brand prompt, or identity system | S02 when product evidence is needed → website visual extraction when a URL is supplied → S01 → brand prompt QA |
| Brand prompt with supplied complete factual context | S01 → brand prompt QA; use S02 only if more research/context was requested or required |
| Social post concepts, copy, or prompts without Drive asset production | S02 if research is needed → S01 for identity → S03's applicable copy and prompt rules; if the user wants the required Drive workflow, validate Drive dependencies first |
| Google Drive social creative batch | S02 → S01 → S03 → S04 for reference-based images → output/upload verification |
| Image generation from references and original product/logo assets | S02 → S01 → S03 → S04; one final output and manifest entry per eligible reference |
| Existing context or brand update | Read existing context and instructions → S02/S01 as applicable → preserve version history and record changes |

## Dependency gates

1. **Product facts:** Do not generate factual claims until the source is inspected. If none is available, mark facts unknown and restrict work to generic structure or proposed creative direction.
2. **Brand identity:** Use an approved brand prompt when supplied. Otherwise generate one from S01 and label it draft until the user or workflow approves it.
3. **Drive creative production:** Before S03/S04 asset processing, confirm the Google Drive root, required folders/templates, and at least one product information source. Report missing items and stop only dependent image operations.
4. **Reference image:** S04 reference-controlled output requires an accessible reference. Do not fabricate a reference layout.
5. **Product/logo:** Use originals when required. If absent, do not invent them. Use an allowed non-product direction only if the user's requested output remains satisfied.
6. **Generation and upload:** Use only available authorized tools. Verify output files and uploads. Otherwise report the prompt or local file result without claiming remote completion.

For a supplied brand website, website visual extraction is a required dependency of the brand prompt. If the site is inaccessible, record the failed URL and pages, use any supplied brand guidelines or assets as available evidence, and label every inferred fallback. Do not describe a proposed palette, font, or style as extracted from the site.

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
