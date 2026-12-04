# Quality Gates

Review every applicable gate before delivery. A critical failure blocks approval of that item.

## Gate A — Brief and reference

- The output serves the stated objective, platform, audience, format, and reference requirements.
- Each eligible reference has its own independently generated final image and one-to-one manifest mapping.
- The actual reference image was passed to the generator. A tool that cannot accept the reference cannot produce a result labeled strict reference-controlled.
- The output preserves the reference's composition and visual category; it does not replace it with a generic template.
- Reference adaptations preserve only authorized features and do not copy another brand identity.
- Separate outputs map to the correct references and requested variants.

When measurable, require exact aspect ratio and output dimensions, major element position deviation no greater than 3% of the applicable canvas dimension, major element size deviation no greater than 5%, and 100% accuracy for required text. Do not invent measurement results; mark unmeasured properties unverified.

## Gate B — Brand

- The approved brand prompt is applied consistently.
- Name, spelling, capitalization, voice, colors, and typography match confirmed sources.
- Inferred or proposed identity elements are labeled.

## Gate C — Product and claims

- Product appearance matches supplied original assets where applicable.
- No feature, result, offer, price, testimonial, or endorsement is invented.
- Copy does not overstate evidence or alter approved language.

## Gate D — Logo and typography

- The supplied logo is used without unauthorized alteration.
- Text is legible, correctly spelled, and has clear hierarchy.
- Unreliable generated text is replaced in a deterministic post-production step or reported.

## Gate E — Visual quality

- Composition has a clear focal point and readable negative space.
- Lighting, perspective, shadows, scale, and background integration are plausible.
- No visible generation artifacts, unwanted objects, clipping, or malformed details remain.
- Design uses intentional alignment, optical spacing, meaningful negative space, a clear focal point, controlled contrast, and purposeful decoration. Do not add generic glossy 3D objects, random floating elements, excessive gradients/glow/neon/bokeh, unnecessary glassmorphism, fake interfaces, or unnecessary phone mockups unless the approved reference explicitly requires that treatment.

## Gate F — Technical quality

- Dimensions, ratio, file type, and transparency match the requested specification.
- The file opens and is not corrupted when inspection tools are available.
- A prompt-only result is not represented as a generated image.

## Gate G — Delivery mapping

- Each output has a stable name and maps to its post/reference.
- Saved location and generation status are recorded.
- Missing assets, blocked items, and tool limitations are explicit.

## Correction and scoring

Correct fixable defects and recheck affected gates. Use the retry limits in the applicable source instruction and user configuration. Do not repeatedly regenerate without a specific correction. If a required source asset is missing or an exact logo/product is corrupted, mark that output blocked until the asset or deterministic compositing capability is available.

For reference-led social creative, score each image using S05's rubric and report evidence for each score:

- Reference layout fidelity: 25
- Reference visual treatment: 20
- Brand color adaptation: 15
- Professional visual quality: 15
- Typography and copy: 10
- Product and logo integrity: 10
- Technical output: 5

Target score: 95 or higher. A failed mandatory gate overrides the numeric score. Do not approve an image only because its total score is high. Do not inflate scores or claim measurement beyond actual inspection. For non-reference tasks, follow the scoring rubric in the applicable source instruction.
