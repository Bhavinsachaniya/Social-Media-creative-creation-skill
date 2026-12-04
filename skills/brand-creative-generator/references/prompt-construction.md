# Prompt Construction

Create one prompt per post or reference. Do not use a generic prompt for all images in a batch. Save the compiled prompt before generating when the user requests files or a manifest.

## Required prompt sections

1. **Task:** State the asset type, campaign objective, audience, and intended channel.
2. **Brand identity:** Include the approved brand prompt and identify which details are confirmed versus proposed.
3. **Factual context:** Include the relevant product facts and exact approved claims. Exclude unknown or conflicting claims.
4. **Reference analysis:** Describe the authorized composition features to use, with estimates labeled as such.
5. **Creative direction:** State the selected concept and image-generation mode.
6. **Copy:** Provide exact approved text or explicit placeholders. State which copy must be added after generation.
7. **Assets:** Specify original product/logo asset paths or filenames and how to preserve them. Never imply that unavailable files are attached.
8. **Composition:** Define subject, focal point, hierarchy, background, placement, crop, negative space, lighting, perspective, and layout.
9. **Technical output:** Give exact dimensions, aspect ratio, format, color mode, and transparency only when specified or supported.
10. **Negative constraints:** List relevant prohibited changes, unsupported claims, brand drift, text errors, and unwanted visual artifacts.
11. **Validation:** State the checks required after generation.

## Prompt rules

- Use concrete visual language and measurable placement instructions where evidence supports them.
- Do not invent exact reference measurements; label estimates.
- Keep factual claims verbatim and tied to the source context.
- Identify text that must remain exact. Prefer no embedded text if exact rendering is unreliable.
- Include the original agent guardrails that apply to the creative. Do not remove them to shorten the prompt.
- Use the same approved brand prompt across the batch and vary the post-specific concept, composition, and copy.
- Do not request imitation of a named living artist or exact copying of protected creative work.

## Suggested file name

`POST-001__compiled-image-prompt.md`, incrementing the sequence for each post.
