# Quality Gates

Review every applicable gate before delivery. A critical failure blocks approval of that item.

## Gate A — Brief and reference

- The output serves the stated objective, platform, audience, format, and reference requirements.
- Reference adaptations preserve only authorized features and do not copy another brand identity.
- Separate outputs map to the correct references and requested variants.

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

If a numeric score is requested, use this rubric and report evidence for each score:

- Brand compliance: 20
- Product and claim accuracy: 20
- Reference/layout compliance: 15
- Copy and text accuracy: 15
- Composition and visual quality: 15
- Technical quality: 10
- Output mapping: 5

Do not inflate scores or claim measurement beyond actual inspection.
