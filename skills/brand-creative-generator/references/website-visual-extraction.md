# Website Visual Extraction

Use this procedure whenever a user supplies a brand or product website and requests a brand prompt, brand identity, visual direction, or website-derived creative. Treat extraction as required work. Do not skip it and fill the prompt with a generic aesthetic.

## 1. Inspect the website

1. Open the supplied official URL with an available authorized browser or research tool. Record the final URL, page title, date accessed, and access status.
2. Inspect the home page and accessible pages that show the brand identity or product, such as About, product/service, pricing, and campaign pages. Do not assume every page was reviewed.
3. Capture relevant screenshots when the tool supports it. Record the viewport and page for each screenshot. Inspect desktop and mobile views when accessible.
4. When browser inspection is available, inspect rendered styles, computed styles, CSS variables, loaded font files, and image assets. Use exact values only when observed in the rendered styles, source styles, or original assets.
5. When only screenshots are available, record visual observations and mark measurements as estimates. Do not claim CSS or computed values were extracted.

## 2. Extract the visual system

Record observed values for each applicable property:

### Typography

- Font family for headings, body text, interface labels, and display text.
- Font source or loaded font file when visible.
- Weight, size, line height, letter spacing, casing, and alignment.
- Type hierarchy and common pairing patterns.
- Fallback fonts only when the official font cannot be identified; mark the fallback as inferred and keep it separate from the observed website type.

### Color

- Primary, secondary, and accent colors.
- Background, surface, text, border, and state colors.
- Gradients and color proportions.
- Record exact hex/RGB/HSL values when inspectable. Otherwise give a clearly labeled visual estimate; do not invent exact values.
- Do not treat a browser theme color or isolated decorative color as an official brand color without corroborating use.

### Logo and graphic identity

- Logo/wordmark form, spelling, capitalization, aspect ratio, placement, clear space, and observed variants.
- Shapes, line styles, patterns, textures, borders, radii, shadows, and other repeated graphic motifs.
- Do not extract a screenshot approximation as a replacement for the original logo file.

### Layout and components

- Grid and page structure, alignment, section order, spacing rhythm, whitespace, and density.
- Header/navigation, buttons, links, cards, forms, badges, and CTA treatment.
- Borders, dividers, shadows, corner treatment, and interaction states when observable.
- Responsive changes across the views actually inspected.

### Imagery and motion

- Photography subjects, crop, camera distance, lighting, color grade, background, and composition.
- Illustration style, icon family, stroke/fill behavior, and degree of detail.
- Animation or motion behavior only when observed; otherwise mark unknown.

## 3. Keep evidence traceable

Use one record per material observation. Include the page URL, page section or element, retrieval date, and evidence type. Keep these labels distinct:

- **Exact extracted:** Read from an accessible style, computed property, design token, or original asset.
- **Observed:** Directly visible, without an exact measurable value.
- **Estimated:** Approximate value derived from a screenshot or visual rendering.
- **Inferred:** A conclusion derived from multiple observations; state the reason.
- **Proposed:** A new recommendation, not present as an observed site rule.
- **Unknown:** Not accessible or not identifiable.

Do not silently promote an estimate, inference, or proposal to an extracted brand fact. If pages disagree, record the conflict and both sources.

## 4. Put the extraction into the brand prompt

The generated brand prompt must include:

1. An **Existing Website Identity — Extracted** section with typography, colors, logo treatment, imagery, layout, components, and graphic details that were actually found.
2. A value/source/status table using `assets/brand-prompt-template.md`.
3. An **Unresolved or Inferred Details** section for inaccessible, estimated, inferred, or conflicting values.
4. A separate **Proposed Creative Direction** section for any new recommendations.
5. A prompt instruction to preserve verified existing identity unless the user asks for a rebrand or refresh.

Use exact source URLs or filenames next to the relevant observations. If the website cannot be reached, state that extraction was not completed. Continue from supplied approved assets or guidelines, and mark other identity properties unknown.

## 5. Completion check

Before delivering a website-based brand prompt, verify that each applicable visual category above is either supported by an observation or explicitly marked unknown. Confirm every exact value has an evidence source. Confirm all estimates and proposals are labeled. Report the pages inspected and any limits.
