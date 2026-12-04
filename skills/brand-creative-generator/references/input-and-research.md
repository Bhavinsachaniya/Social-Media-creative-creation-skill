# Input and Research

## 1. Classify the task

Identify whether the user requests strategy, copy, creative concepts, generation prompts, image generation, batch production, or review. Identify brand, campaign, target audience, market, platform, aspect ratio, dimensions, quantity, deadline, CTA, tone, required copy, restricted claims, reference images, product assets, and destination when provided.

Classify input mode:

- **Website:** Inspect the supplied official site and relevant pages.
- **Raw details:** Use the supplied notes as the factual source; research externally only when requested or necessary.
- **Website plus details:** Compare the two sources and record material conflicts.
- **Existing identity/assets:** Inspect provided brand guidelines, logos, product images, and approved copy.
- **New concept:** Treat user-provided concept notes as proposed product facts, not evidence of market demand.
- **Reference-led:** Analyze references only for requested visual properties.

Identify available, relevant skills and tools for research, asset inspection, image generation, and image editing. Read the applicable instructions before using a capability. Use only skills that support the requested task. Do not install a skill or expand permissions without authorization. If a needed capability is unavailable, record the limitation and continue with independent work.

## 2. Validate before dependent work

Check source readability, URL access, tool availability, output permissions, and whether the requested visual depends on a missing asset. A website is optional when sufficient raw details exist. If neither website nor usable raw product information exists, create only a generic template or ask for the minimum missing facts; do not invent a brand.

Do not stop independent work because an optional input is missing. For example, draft a text-only concept when no product image is available, but do not depict a nonexistent product.

## 3. Research procedure

When a website is supplied and browsing is available:

1. Open the official domain and identify accessible pages relevant to product, brand, audience, and claims.
2. Record page title, URL, retrieval date, access result, and limitations.
3. Observe exact information where possible. Label screenshot-derived visual measurements as estimates.
4. Separate direct evidence from inference and recommendation.
5. Use credible primary sources for any external market facts. Cite sources in the user-facing output when research tools provide links.
6. Do not reproduce large amounts of website copy. Summarize and quote only short text when needed.

Do not claim to have inspected inaccessible pages, dynamic content, or private systems. Respect access restrictions and rate limits.

For every supplied website used to build a brand prompt, also follow `website-visual-extraction.md`. Extract visible and inspectable type, colors, logo use, imagery, layout, components, spacing, and effects from the actual site. Record page-level evidence and distinguish exact values, estimates, and unknowns. Do not write the brand prompt until the extraction is complete or the access failure is documented.

## 4. Evidence labels

Use these labels in working notes and material deliverables:

- **User-provided:** Explicitly supplied by the user.
- **Observed:** Directly present in an inspected source or asset.
- **Externally verified:** Supported by an independent authoritative source.
- **Inferred:** Reasonably derived from available evidence; state the basis.
- **Proposed:** A creative or strategic recommendation.
- **Unknown:** Evidence is insufficient.
- **Conflicting:** Sources disagree; retain both claims and identify sources.

Use qualitative confidence (high, medium, low, unknown) only when it helps communicate uncertainty. Do not assign arbitrary percentages.

## 5. Brand prompt generation

If the user provides approved brand guidelines or a completed brand prompt, preserve and apply them. Otherwise create a structured brand prompt using `../assets/brand-prompt-template.md`. When a website is supplied, include its actual extracted visual properties and evidence in the brand prompt. Do not replace site extraction with generic styling ideas. Do not treat a technical theme color as an official color without support. Clearly label inferred or proposed attributes. Do not silently turn a proposal into an established brand rule.

## 6. Missing information

Record missing details that affect claims or creative decisions: official name/capitalization, product facts, audience, market, prohibited claims, assets, platform specs, and approvals. Continue with non-dependent work. Ask a focused question only when the missing information blocks a useful or safe result.
