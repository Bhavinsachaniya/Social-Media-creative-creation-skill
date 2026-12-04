# Brand and Asset Guardrails

## Input authority

Use each input for its intended purpose:

| Input | Authority |
|---|---|
| User brief | Task, audience, deliverable, constraints, approval status |
| Approved brand guidelines or brand prompt | Visual identity and voice |
| Product context and official site | Factual product and business claims |
| Product image | Product appearance and packaging |
| Logo file | Exact logo artwork and proportions |
| Reference image | Authorized layout or style features only |
| Agent instructions | Execution sequence and quality rules |

When sources conflict, preserve the conflict. Follow the user's latest explicit direction for the requested deliverable unless it asks for an unsupported factual claim or violates an asset-protection rule. Report the conflict.

## Reference analysis

Analyze each reference independently. Record:

- Canvas ratio and apparent platform format.
- Main subject and focal point.
- Layout zones, alignment, hierarchy, whitespace, and text placement.
- Typography role, approximate scale, weight, and alignment.
- Color relationships and background treatment.
- Image style, crop, lighting, depth, and decorative elements.
- CTA and copy density, if present.
- Elements the user asked to preserve or change.

Treat pixel estimates as approximations. Do not infer hidden layer structure. Do not copy another brand's name, logo, unique trade dress, or protected artwork. Adapt only the visual properties the user requests.

For strict fidelity, also record actual image dimensions/aspect ratio, element bounding boxes or relative positions, alignment axes, margins, spacing, color roles, saturation/contrast, gradient behavior, lighting, shadows, texture, perspective, finish, and visual density. Inspect the reference pixels, not only its filename. Label any estimated measurement and do not fabricate exact values.

For reference-led creative, the reference is the primary authority for composition and visual treatment; the supplied brand identity controls brand representation and the product context controls marketing content. Do not replace the reference's visual category or properties with generic brand styling. Preserve the reference's flat/photographic/illustrative treatment, background type, typographic hierarchy, whitespace, color balance, and mood unless the user specifically authorizes a change.

## Reference color mapping

Extract the reference's background, dominant, secondary, accent, text, and supporting color roles. Map those roles to the supplied brand palette while preserving perceived brightness, saturation, contrast, and balance. Use tints, shades, desaturated tones, low opacity, neutrals, or soft gradients only as appropriate to the reference. Do not force the primary brand color into every background or use every brand color in every post. Record the exact colors used in each creative.

## Humanized art direction

Use intentional alignment, optical spacing, hierarchy, negative space, balance, contrast, focal point, realistic materials and lighting, appropriate shadows, deliberate cropping, and natural poses/anatomy. Add texture or grain only when supported by the reference. Preserve editorial imperfections when they serve the reference. Do not add visual complexity or effects just to appear premium or fill empty space. Do not add unrequested visual elements.

## Product integrity

- Use original product images when the post requires a product depiction.
- Match the product angle and use case to the reference. Do not force a mismatched asset.
- Preserve silhouette, proportions, components, materials, color, packaging, labels, and readable text.
- Do not generate a substitute product or a fictitious variant.
- When an exact product image must appear, use image editing/compositing when available. Do not rely on generative redraw for exact packaging or product geometry.
- If the needed angle or asset is absent, report the gap and select another supported concept only if it remains useful.

## Logo integrity

- Use the supplied original logo file when available and requested.
- Preserve spelling, capitalization, aspect ratio, proportions, clear space, and supplied color treatment.
- Do not redraw, approximate, distort, crop, add effects, or recolor the logo without explicit approved artwork or user authorization.
- If no logo is supplied, omit it or use a clearly labeled text placeholder. Do not fabricate a logo and call it official.

## Brand style lock

Apply the approved brand prompt consistently across the batch. Preserve confirmed colors, typography, voice, and image style. Keep proposed directions separate from confirmed identity. Regenerate the brand prompt only when authoritative inputs change; do not vary brand identity per reference.

## Asset handling

Inspect original files without modifying them. Save new work to a distinct authorized output location. Do not process previous generated outputs as source references in the same batch. Track asset names and usage in the output manifest.
