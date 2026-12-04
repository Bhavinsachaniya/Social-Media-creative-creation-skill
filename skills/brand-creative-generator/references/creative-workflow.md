# Creative Workflow

## Stage 1 — Brief and scope

Summarize the task, audience, market, campaign objective, channel, format, quantity, CTA, copy requirements, restrictions, references, supplied assets, and destination. Mark unknown fields. Respect user-specified output dimensions.

## Stage 2 — Source and asset review

Read all applicable source instructions and inputs. Accept Drive folders, individual Drive files, direct uploads, image URLs, raw product details, existing context, and approved guidelines. Do not require a complete Drive hierarchy when equivalent inputs are available. Inspect relevant official website pages and every reference image itself. Do not modify original inputs. Separate factual context from visual references. Record inaccessible or damaged inputs.

## Stage 3 — Brand and product context

Prepare one approved working brand prompt and one factual product context. Include only supportable facts. Record proposed visual direction separately. If multiple creative directions are requested, keep the brand identity stable across them.

## Stage 4 — Concept selection

Select a generation mode for each post:

1. **Product-based:** Original product is the focal point; requires a suitable product asset.
2. **Typography-based:** Approved copy and brand typography lead; use when exact claims and text matter.
3. **Lifestyle:** A contextual scene leads; do not imply unverified use or outcomes.
4. **Graphic:** Abstract shapes or illustration communicate the approved message.
5. **Reference edit:** Adapt an authorized reference composition while protecting brand and product identity.

Give a brief reason for the selection. Use another mode if an input requirement is unavailable.

## Stage 5 — Copy and composition

Write copy for the requested channel and audience. Use supplied product terminology and claims. Keep one primary message per post. Create a concise headline, optional supporting line, and CTA when useful. Mark any placeholder visibly. For generated imagery, avoid long or critical text unless the image tool can reproduce it accurately; add exact copy in a deterministic editing/compositing step where possible.

For each reference, create a distinct composition brief. Record its source ID and filename, dimensions, aspect ratio, focal point, element bounds/relative positions, alignment, margins, text hierarchy, color roles, saturation, contrast, gradient, lighting, texture, constraints, asset requirements, replacement elements, preserved elements, and omitted elements. Identify estimates as estimates. Do not fabricate measurements or reuse one generic image prompt for a batch.

## Stage 6 — Prompt compilation

Use `references/prompt-construction.md`. Save prompts before image generation when file output is requested. Keep brand identity, factual content, reference analysis, asset requirements, copy, technical specifications, and negative constraints explicit.

## Stage 7 — Generate or hand off

Before production, verify that the image tool accepts the actual reference image, produces individual outputs, supports the required ratio and output access, and allows original asset compositing and quality inspection as needed. If the tool cannot receive the actual reference, do not call its result strict reference-controlled generation. Reject a tool that ignores the reference or prompt constraints.

For each eligible reference, run an independent generation operation and produce one final image. Do not generate a collage, contact sheet, or mood board as the final output, and do not split a collage into individual deliverables. If the tool cannot preserve exact product/logo details, generate the composition with reserved space and deterministically composite the original assets when available. If no suitable image tool exists, provide the prompt, state no image was generated, and do not continue a batch with an unsuitable tool.

## Stage 8 — Review and correction

Apply all relevant gates in `quality-gates.md`. Compare each output to its own reference. Correct defects using source-defined bounded retries. Recheck after each correction. Do not make silent edits to source assets.

## Stage 9 — Save and report

Use explicit, stable filenames and separate files for each valid reference. Save compiled prompts, reference analyses, and quality reports separately from final images. Record reference ID, source filename, output filename, dimensions, generation status, quality status, and failure reason in the manifest. Preserve completed outputs and resume at the first incomplete reference. Report the actual completed quantity accurately.
