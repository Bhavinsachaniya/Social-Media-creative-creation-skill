# Creative Workflow

## Stage 1 — Brief and scope

Summarize the task, audience, market, campaign objective, channel, format, quantity, CTA, copy requirements, restrictions, references, supplied assets, and destination. Mark unknown fields. Respect user-specified output dimensions.

## Stage 2 — Source and asset review

Read all accessible supplied instructions and inputs. Inspect relevant official website pages and assets. Do not modify original input folders. Separate factual context from visual references. Record inaccessible or damaged inputs.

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

For each reference, create a distinct composition brief. Do not reuse one generic image prompt for a batch.

## Stage 6 — Prompt compilation

Use `references/prompt-construction.md`. Save prompts before image generation when file output is requested. Keep brand identity, factual content, reference analysis, asset requirements, copy, technical specifications, and negative constraints explicit.

## Stage 7 — Generate or hand off

If image generation is requested and available, generate the visual. If the tool cannot preserve exact product/logo details, generate a suitable background or composition and place the original asset with deterministic compositing when available. If no image tool exists, provide the complete prompt and state that no image was generated.

## Stage 8 — Review and correction

Apply all relevant gates in `quality-gates.md`. Correct defects using bounded retries. Recheck after each correction. Do not make silent edits to source assets.

## Stage 9 — Save and report

Use explicit, stable filenames and a separate output folder when authorized. Record each item and status in the manifest. Report complete, partial, or blocked work accurately.
