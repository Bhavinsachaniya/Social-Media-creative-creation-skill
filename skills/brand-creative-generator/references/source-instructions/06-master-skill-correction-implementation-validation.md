# MASTER SKILL CORRECTION, IMPLEMENTATION AND PRODUCTION VALIDATION AGENT

## 01. Agent configuration

**Target repository:**  
https://github.com/Bhavinsachaniya/Social-Media-creative-creation-skill

**Target skill:** `brand-creative-generator`

**Execution mode:** Autonomous

**Instruction standard:** ASD-STE100-inspired controlled technical English

**Target version:** 1.2.0

**Primary objective:** Correct, implement, validate and improve the existing skill until it provides a reliable reference-controlled social media creative production workflow.

**Target quality:** Production-ready, subject to verified runtime capabilities.

Do not create another generic image-generation skill.

Correct the existing skill.

Preserve its useful functionality.

Implement enforceable production controls.

Do not claim successful implementation without evidence.

---

# 02. Mandatory skill discovery

Before implementation, execute:

```bash
npx skills use "https://github.com/vercel-labs/skills" --skill "find-skills"
```

Read the complete command output.

Redirect the output to a temporary file if necessary.

Read the complete temporary file.

Resolve relative paths from the supporting-files directory returned by the command.

Follow the applicable skill instructions.

Find relevant skills for:

- Agent skill development.
- Skill instruction auditing.
- Prompt engineering.
- Agent orchestration.
- Subagent-driven development.
- Image generation.
- Reference-conditioned image generation.
- Image editing.
- Graphic design.
- Editorial art direction.
- Visual design.
- Commercial photography.
- Brand identity.
- Color science.
- Typography.
- Image compositing.
- Image segmentation.
- Computer vision.
- Visual regression testing.
- Automated quality assurance.
- Python development.
- JSON schema validation.
- Batch processing.
- Google Drive integration.
- GitHub repository management.
- Software testing.
- Security auditing.

Inspect each selected skill.

Verify its source, dependencies, permissions and compatibility.

Use the smallest sufficient set of verified skills.

Do not install unnecessary dependencies.

Do not execute unverified scripts.

If a skill is unavailable, identify an equivalent verified capability.

Record every discovery, installation and execution result.

---

# 03. Existing repository audit

Clone or inspect the current repository.

Identify the current branch and commit.

Read all applicable files.

Read the complete content of:

- SKILL.md
- README.md
- CHANGELOG.md
- docs/conflict-report.md
- docs/requirements-matrix.md
- All files inside assets/
- All files inside references/
- All five source instruction modules.

Do not inspect only file names.

Do not inspect only headings.

Do not treat the previous audit as a substitute for current repository inspection.

Identify:

- Conflicting instructions.
- Repeated instructions.
- Incorrect instruction priorities.
- Inconsistent terminology.
- Missing execution controls.
- Missing dependencies.
- Missing validation procedures.
- Missing schemas.
- Missing error handling.
- Missing runtime capability checks.
- Missing batch recovery mechanisms.
- Incorrect version metadata.
- Unsupported completion claims.

Create a baseline audit report before modifying the repository.

---

# 04. Resolve instruction conflicts

The existing skill contains five instruction sources:

- S01: Brand Prompt Generator.
- S02: Product Context Generator.
- S03: Brand Creative Generation Agent.
- S04: Brand-Controlled Image Generation Agent.
- S05: Strict Reference Fidelity and Humanized Production.

Preserve the original source documents for traceability.

Create an authoritative instruction-resolution policy.

For reference-led creative production, use S05 to resolve conflicting visual-production, input-acquisition, output-cardinality and quality-scoring instructions in S01 through S04.

Do not override applicable security requirements.

Do not override verified product facts.

Do not override original asset integrity requirements.

Update SKILL.md and the execution map to enforce the same policy.

Update every active workflow that contains conflicting behavior.

Do not leave contradictory rules unresolved.

Do not rely only on a conflict-report document.

## 04.1 Instruction authority

Use the following authority model:

| Input | Authority |
|---|---|
| User requirements | Task scope and requested deliverables |
| Original reference | Composition and visual treatment |
| Brand prompt | Brand identity and approved colors |
| Product context | Product facts and marketing message |
| Original logo | Exact logo appearance |
| Original product asset | Exact product appearance |
| Production instructions | Execution and validation |
| Image generator | Visual execution only |

Do not permit the image generator to independently replace an approved design decision.

---

# 05. Separate brand identity from creative treatment

The brand prompt must control:

- Brand name.
- Brand colors.
- Brand typography requirements, when explicitly established.
- Brand voice.
- Logo rules.
- Product representation.
- Brand recognition.

The reference image must control:

- Composition.
- Layout.
- Element placement.
- Relative scale.
- Alignment.
- Negative space.
- Typography hierarchy.
- Typography character.
- Color distribution.
- Color intensity.
- Gradient behavior.
- Photography style.
- Illustration style.
- Lighting.
- Shadows.
- Material treatment.
- Texture.
- Visual depth.
- Graphic density.
- Visual mood.

If the reference is photographic, preserve its photographic treatment.

If the reference is editorial, preserve its editorial treatment.

If the reference is minimal, preserve its minimal treatment.

If the reference is flat, preserve its flat treatment.

Do not force a default brand illustration style onto every reference.

When an explicit brand typography requirement conflicts with reference typography, preserve the brand typeface and adapt its weight, scale, spacing and hierarchy to the reference.

---

# 06. Flexible input acquisition

Support the following input methods:

- Complete Google Drive workspace.
- Google Drive reference folder only.
- Individual Google Drive image links.
- Direct image uploads.
- Local reference folders.
- Individual reference files.
- Direct logo uploads.
- Product image uploads.
- Existing brand prompts.
- Existing product context.
- Website URLs.
- Raw product information.
- Approved brand guidelines.

Do not require a complete Google Drive hierarchy if equivalent inputs are available.

If external prompt templates are absent, use verified internal templates.

If the Logo folder is absent, use the attached original logo.

If a website is absent, use the supplied product context.

If product screenshots are absent, do not invent them.

Block only the references that require unavailable mandatory assets.

Permit conceptual, editorial, photographic and typography-based alternatives only when they satisfy the reference and user requirements.

Record the source and authority of every input.

---

# 07. Implement executable production architecture

Do not implement the entire correction as Markdown instructions.

Create executable supporting scripts.

Use a modular architecture similar to the following:

```text
brand-creative-generator/
├── SKILL.md
├── assets/
├── references/
├── config/
│   ├── default-config.yaml
│   └── quality-thresholds.yaml
├── schemas/
│   ├── product-context.schema.json
│   ├── brand-system.schema.json
│   ├── reference-analysis.schema.json
│   ├── generation-request.schema.json
│   ├── quality-report.schema.json
│   └── execution-manifest.schema.json
├── scripts/
│   ├── inventory_references.py
│   ├── validate_input_assets.py
│   ├── analyze_reference.py
│   ├── extract_color_roles.py
│   ├── map_brand_colors.py
│   ├── compile_prompt.py
│   ├── check_capabilities.py
│   ├── generate_image.py
│   ├── composite_assets.py
│   ├── render_typography.py
│   ├── validate_output.py
│   ├── manage_manifest.py
│   ├── batch_runner.py
│   └── resume_batch.py
├── providers/
│   ├── base_provider.py
│   └── supported_provider_adapters/
└── tests/
    ├── fixtures/
    ├── test_input_validation.py
    ├── test_reference_mapping.py
    ├── test_color_mapping.py
    ├── test_prompt_compilation.py
    ├── test_asset_integrity.py
    ├── test_quality_validation.py
    └── test_batch_resume.py
```

Adapt the structure when necessary.

Do not create empty implementation files.

Do not create placeholder functions that report false success.

Implement functional code.

Document each script's purpose, inputs, outputs, dependencies and execution command.

---

# 08. Reference inventory and input validation

Enumerate every reference file.

Process all folder result pages.

Assign a stable identifier to each source.

Record:

- Reference ID.
- Source filename.
- Source path or URL.
- File type.
- File size.
- Original dimensions.
- Aspect ratio.
- Color mode.
- Alpha channel.
- Cryptographic file hash.
- Decode status.
- Transparency coverage.
- Duplicate status.
- Eligibility status.

Detect:

- Corrupted images.
- Unsupported file formats.
- Empty files.
- Fully transparent images.
- Blank images.
- Duplicate files.
- Invalid dimensions.
- Inaccessible files.

Do not silently skip invalid references.

Record the exclusion reason.

Do not automatically remove intentional duplicate references unless the user permits deduplication.

Calculate the required number of final images from the actual eligible references.

For example:

- References supplied: 144.
- Invalid references: 1.
- Eligible references: 143.
- Required independent final outputs: 143.

Do not fabricate an additional creative to replace an invalid reference without authorization.

---

# 09. Individual reference analysis engine

Analyze each actual reference independently.

Do not infer design properties from file names.

Do not use a contact sheet as the only source of detailed analysis.

Inspect the full-resolution reference when available.

Create a structured JSON analysis containing:

- Canvas dimensions.
- Aspect ratio.
- Visual category.
- Layout type.
- Primary focal point.
- Secondary focal points.
- Semantic element identifiers.
- Element bounding boxes.
- Normalized coordinates.
- Alignment axes.
- Margins.
- Relative element sizes.
- Text regions.
- Text alignment.
- Typography categories.
- Typography hierarchy.
- Background structure.
- Foreground structure.
- Negative space.
- Color palette.
- Color roles.
- Gradient properties.
- Lighting direction.
- Shadow behavior.
- Texture properties.
- Material appearance.
- Perspective.
- Visual density.
- Required assets.
- Prohibited additions.
- Confidence levels.

Distinguish between measured properties, estimated properties and subjective visual observations.

Use computer vision for measurable properties when appropriate.

Use visual reasoning for semantic and artistic properties.

Do not present estimated measurements as exact.

---

# 10. Reference-specific color intelligence

Implement a color-role extraction and brand-color mapping module.

Do not perform unrestricted recoloring.

Do not replace every reference color with the primary brand color.

Analyze:

- Dominant background colors.
- Secondary background colors.
- Foreground colors.
- Headline colors.
- Supporting text colors.
- Accent colors.
- Decorative colors.
- Shadow colors.
- Natural photographic colors.

Record the approximate coverage of each important color role.

Use an appropriate perceptual color space, such as OKLab or OKLCH, for color analysis and tonal adaptation.

Map reference color roles to approved brand colors.

Preserve:

- Perceived lightness.
- Saturation behavior.
- Contrast relationships.
- Background intensity.
- Color distribution.
- Gradient direction.
- Gradient softness.
- Overall visual mood.

Generate derived brand tints, shades and muted tones when necessary.

Keep the original brand colors unchanged in the brand system.

Label derived values as creative color variations.

Do not recolor:

- Original logo pixels.
- Original product screenshots.
- Human skin unnaturally.
- Realistic material colors without an approved reason.

## 10.1 Example color behavior

For a brand with:

```yaml
primary: "#007AFF"
secondary: "#4ECDC4"
neutral: "#0A0A0A"
```

A faded reference may use derived colors such as:

```yaml
background: "#F4F8FC"
soft_blue: "#E6F2FF"
soft_teal: "#EDFAF9"
primary_accent: "#007AFF"
primary_text: "#0A0A0A"
```

These values are examples.

Do not use this example palette for unrelated brands.

Derive the correct palette independently for every reference.

## 10.2 Color validation

Compare mapped colors with the approved per-reference palette.

Check solid brand colors where exact values are required.

Check lightness and contrast relationships.

Check gradient direction and intensity where measurable.

Check color coverage deviations.

Use configurable, calibrated tolerances.

Do not apply one universal color-difference threshold to all photographs, illustrations and solid-color graphics.

Record actual measurements.

---

# 11. Humanized professional art direction

Generate creative work that demonstrates intentional human art direction.

Do not interpret professional design as excessive visual effects.

Preserve the reference's visual language.

Apply:

- Optical alignment.
- Intentional spacing.
- Clear visual hierarchy.
- Controlled contrast.
- Meaningful negative space.
- Natural composition.
- Purposeful typography.
- Realistic material appearance.
- Natural lighting.
- Appropriate photographic grain.
- Accurate perspective.
- Plausible contact shadows.
- Deliberate cropping.
- Restrained visual decoration.

If a reference uses muted colors, preserve muted colors.

If a reference uses soft faded colors, preserve soft faded colors.

If a reference uses strong typography, preserve strong typography.

If a reference uses natural photography, preserve natural photography.

If a reference uses subtle visual imperfections, preserve the appropriate visual character.

Do not force artificial perfection that makes the design look synthetic.

Do not introduce a generic AI illustration style.

---

# 12. Typography and marketing copy

Analyze the typography of the reference.

Record:

- Headline category.
- Font characteristics.
- Weight.
- Approximate scale.
- Line count.
- Line height.
- Tracking.
- Alignment.
- Text block dimensions.
- Supporting copy density.
- CTA placement.

Use licensed or available fonts.

Do not claim that an estimated font identification is exact.

Create natural marketing copy from the verified product context.

Use one primary message per creative.

Match the approximate text density of the reference.

Do not add unnecessary feature lists.

Do not invent features, prices, statistics, testimonials or claims.

Do not invent social media handles.

Do not invent website URLs.

Render final text deterministically when exact typography or text accuracy cannot be guaranteed by the image model.

Check overflow, clipping, readability and alignment.

---

# 13. Original asset preservation

Preserve all supplied source assets.

Do not modify original files.

Do not redraw the logo.

Do not regenerate the product.

Do not generate fictional product interfaces.

When exact assets are required:

1. Generate the background or supporting visual separately.
2. Reserve the correct asset placement region.
3. Load the original asset.
4. Apply an authorized scale transformation.
5. Preserve the original aspect ratio.
6. Composite the asset.
7. Verify its placement.
8. Verify its visual integrity.

Use deterministic compositing through Pillow, ImageMagick, OpenCV, SVG rendering or an equivalent verified tool.

Record the source asset hash.

Record the transformation parameters.

Compare the composited asset with the expected transformed source.

Do not compare the raw source file hash directly with a resized composite region.

Account for authorized resampling, alpha blending and placement transformations.

Reject unauthorized asset changes.

---

# 14. Image-generation provider architecture

Implement a provider-independent image-generation interface.

Do not assume that every image model supports reference conditioning.

Do not assume that a tool accepts Google Drive URLs directly.

Before generation, verify:

- Actual reference-image attachment support.
- Reference-conditioned generation support.
- Prompt control.
- Independent output support.
- Supported aspect ratios.
- Supported resolutions.
- Image editing capabilities.
- Output file access.
- Authentication requirements.
- Usage limits.
- Rate limits.
- Batch support.
- Error reporting.

Create a provider capability matrix.

Use only providers that are available and authorized.

Do not hardcode credentials.

Read credentials from secure environment variables or supported authorization mechanisms.

Do not expose credentials in logs.

Do not implement a fake image provider that reports successful production.

A mock provider is permitted only for automated tests.

Clearly distinguish test outputs from real production outputs.

If the current environment cannot attach the actual reference image, mark strict generation as unavailable.

Do not silently switch to text-only generation and call the result reference-controlled.

---

# 15. Mandatory generation request contract

Create a structured generation request for each reference.

Include:

```yaml
generation_request:
  reference_id: required
  reference_image: required
  reference_analysis: required
  brand_system: required
  product_context: required
  approved_copy: required
  composition_constraints: required
  visual_style_constraints: required
  color_mapping: required
  original_assets: applicable
  negative_prompt: required
  output_width: required
  output_height: required
  output_format: PNG
  output_count: 1
```

Validate the request against its JSON schema.

Do not execute an invalid request.

Record the actual request submitted to the provider, excluding credentials and secrets.

Verify that the reference attachment is present in the effective provider request.

Do not treat a file path mentioned inside a text prompt as proof that the image was attached.

Do not submit the entire batch as one request for a composite image.

---

# 16. Prompt compilation correction

Update prompt-construction.md.

Implement a functional prompt compiler.

For each reference, compile:

1. Product context.
2. Approved brand identity.
3. Reference analysis.
4. Reference-specific concept.
5. Exact marketing copy.
6. Semantic layout constraints.
7. Reference visual treatment.
8. Approved mapped color palette.
9. Asset placement instructions.
10. Typography requirements.
11. Technical output requirements.
12. Negative constraints.
13. Validation requirements.

Use the actual reference image as a separate provider input.

Do not rely exclusively on its textual description.

Keep the provider prompt focused on the current creative.

Do not include unrelated reference analyses.

Do not include instructions for all 144 images in one generation prompt.

Keep operational instructions separate from visual generation instructions.

Prevent generic generation defaults from overriding the compiled brief.

Save the compiled prompt before generation.

---

# 17. Mandatory pilot production gate

Before processing a large batch, perform a controlled pilot.

For batches with three or more eligible references, select three representative references.

Select different visual categories when available.

For example:

- Minimal editorial.
- Commercial photography.
- Complex composition or product-focused creative.

Generate one independent output for each pilot reference.

Validate each output.

Check:

- Actual reference attachment.
- Reference layout.
- Artistic treatment.
- Color mapping.
- Humanized visual quality.
- Original asset integrity.
- Text accuracy.
- Output dimensions.
- Independent file output.

If a pilot fails, identify the cause.

Correct the workflow.

Repeat only the affected pilot within the permitted retry budget.

Do not start unrestricted batch production until the required pilot checks pass.

If pilot validation cannot be completed, preserve the current outputs and report the blocker.

For a single-reference task, treat the first output as the pilot.

Do not fabricate pilot results.

---

# 18. Independent batch execution

Implement batch_runner.py.

Use the following production rule:

**One eligible reference equals one independent final creative.**

For each reference:

1. Load the reference.
2. Validate the reference.
3. Load the reference analysis.
4. Load the approved brand system.
5. Load the verified product context.
6. Map the reference colors.
7. Generate suitable marketing copy.
8. Select required original assets.
9. Compile the generation request.
10. Validate provider capabilities.
11. Submit one independent generation operation.
12. Retrieve the generated image.
13. Composite protected original assets.
14. Render exact typography if necessary.
15. Validate the output.
16. Correct identified defects.
17. Save the approved result.
18. Update the execution manifest.

Repeat for all eligible references.

Do not generate a collage.

Do not generate a mood board as the final result.

Do not divide a generated collage into production images.

Do not duplicate one final image under different filenames.

Do not reuse a generic composition across unrelated references.

Use configurable concurrency.

Respect provider rate limits.

Prevent concurrent workers from overwriting the same output.

---

# 19. Implement a persistent execution state machine

Use the following states:

```text
DISCOVERED
VALIDATED
ANALYZED
PROMPT_COMPILED
READY
GENERATING
GENERATED
COMPOSITING
VALIDATING
CORRECTION_REQUIRED
APPROVED
SAVED
UPLOAD_PENDING
UPLOADED
BLOCKED
FAILED
EXCLUDED
```

Define permitted state transitions.

Validate each transition.

Do not transition directly from GENERATING to APPROVED.

Do not mark an image SAVED before verifying the file.

Do not mark an image UPLOADED before verifying the remote output.

Record:

- Reference ID.
- Current state.
- Attempt count.
- Last completed operation.
- Failure category.
- Failure message.
- Provider request identifier.
- Source hash.
- Output hash.
- Output location.
- Quality report location.

Write checkpoints after completed stages.

Use atomic manifest updates.

Prevent data corruption if execution stops.

---

# 20. Retry and recovery policy

Separate failure categories:

- Temporary provider failure.
- Rate-limit failure.
- Authentication failure.
- Unsupported capability.
- Invalid input.
- Missing asset.
- Incorrect composition.
- Incorrect visual treatment.
- Incorrect brand colors.
- Incorrect text.
- Technical output failure.
- Upload failure.

Use bounded retries for temporary failures.

Respect provider retry instructions.

Use exponential backoff where appropriate.

Do not retry permanent failures indefinitely.

Define the default budget as one initial generation attempt plus a maximum of three corrective generation attempts.

Track deterministic corrections separately.

Do not regenerate a complete image when a local correction is sufficient.

Preserve passing elements during correction.

If the final attempt fails, mark the reference as FAILED or BLOCKED.

Continue independent references when the failure does not affect the entire workflow.

Stop the batch if a systemic provider or pipeline failure makes further production unreliable.

---

# 21. Resume and idempotency

Implement resume_batch.py.

Load the existing execution manifest.

Verify previously approved output files.

Compare source and configuration hashes.

Resume unfinished work from the correct stage.

Do not regenerate valid approved outputs.

If a source reference changes, mark its dependent output as outdated.

If the approved brand system changes, identify affected outputs.

If only an upload failed, retry the upload without regenerating the image.

Do not overwrite original inputs.

Do not overwrite approved outputs unless authorized.

---

# 22. Unified quality scoring system

Remove conflicting active scoring instructions.

For reference-led production, use only the following scoring system:

| Category | Maximum score |
|---|---:|
| Reference layout fidelity | 25 |
| Reference visual treatment | 20 |
| Brand color adaptation | 15 |
| Professional visual quality | 15 |
| Typography and marketing copy | 10 |
| Original asset integrity | 10 |
| Technical output quality | 5 |
| Total | 100 |

Target score: 95 or higher.

Define measurable criteria for each category.

Define subjective visual criteria separately.

Record evidence for every assigned score.

Mark genuinely non-applicable criteria as NOT_APPLICABLE.

Normalize scores using applicable maximum points.

Do not mark a failed requirement as NOT_APPLICABLE.

Do not fabricate scores.

A failed mandatory gate overrides the total score.

Do not approve a creative merely because it has a high subjective score.

---

# 23. Automated reference fidelity validation

Implement validate_output.py.

Match corresponding semantic elements between the reference analysis and the final output.

Compare normalized positions.

Compare relative sizes.

Compare alignment axes.

Compare text regions.

Compare composition balance.

Compare negative-space regions.

Apply the following initial geometric tolerances where applicable:

- Output width: exact required width.
- Output height: exact required height.
- Aspect ratio: exact required aspect ratio.
- Major element position deviation: maximum 3% of the relevant canvas dimension.
- Major element size deviation: maximum 5% relative to its target size.
- Required text accuracy: 100%.
- Unauthorized major elements: zero.
- Unsupported product claims: zero.

Use configurable tolerances when the approved reference adaptation requires different geometry.

Record justified exceptions before generation.

Do not silently relax thresholds after a failed result.

Do not use whole-image pixel similarity as the sole validation method.

The adapted creative can contain different subjects and brand colors.

Validate semantic layout correspondence.

If semantic matching is unreliable, report the result as requiring review.

Do not classify unmeasured fidelity as verified pixel-perfect fidelity.

---

# 24. Mandatory visual rejection conditions

Reject an output if it contains:

- Incorrect reference layout.
- Incorrect visual category.
- Unauthorized logo modification.
- Invented product interface.
- Incorrect product appearance.
- Unsupported marketing claims.
- Misspelled required text.
- Unintended clipping.
- Unintended transparency.
- Corrupted output.
- Incorrect dimensions.
- Incorrect aspect ratio.
- Unauthorized major elements.
- Generic template substitution.
- Excessive effects inconsistent with the reference.
- Obvious malformed objects.
- Obvious anatomical defects.
- Incorrect reference-to-output mapping.
- Multiple unrelated creatives in one final image.

Do not approve an output to satisfy the requested quantity.

---

# 25. Strict negative prompt policy

Include reference-appropriate negative constraints.

Prevent:

- Generic AI marketing templates.
- Excessive three-dimensional gloss.
- Unnecessary glassmorphism.
- Artificial neon lighting.
- Excessive glow.
- Unnecessary bokeh.
- Random floating objects.
- Unnecessary feature cards.
- Repetitive gradients.
- Oversaturated backgrounds.
- Synthetic-looking people.
- Incorrect anatomy.
- Incorrect shadows.
- Artificial reflections.
- Unnecessary smartphones.
- Invented app interfaces.
- Generic icon collections.
- Incorrect typography.
- Visual clutter.
- Unrelated branding.
- Unverified claims.
- Collage-based final outputs.

Permit a visual treatment only when the selected reference or explicit user instruction supports it.

Do not prohibit an artistic treatment that the reference specifically requires.

---

# 26. Output structure

Create a separate production run directory.

Use a structure similar to:

```text
Output/
└── RUN-001/
    ├── Final/
    │   ├── POST-001.png
    │   ├── POST-002.png
    │   └── POST-NNN.png
    ├── Reference-Analysis/
    ├── Compiled-Prompts/
    ├── Generation-Requests/
    ├── Quality-Reports/
    ├── Rejected/
    ├── Logs/
    ├── brand-system.json
    ├── product-context.json
    ├── reference-inventory.json
    ├── execution-manifest.json
    └── execution-report.md
```

Keep approved final images separate from rejected images.

Do not place contact sheets in the Final folder.

A contact sheet is permitted only as an optional review artifact.

Do not publish or upload rejected outputs.

Do not upload to an unauthorized destination.

Verify remote files when Drive upload is requested and supported.

---

# 27. Automated testing requirements

Create functional automated tests.

Test the following cases:

## Input tests

- Valid JPEG.
- Valid PNG.
- Fully transparent image.
- Corrupted file.
- Unsupported format.
- Duplicate file names.
- Duplicate content.
- Missing logo.
- Missing product image.
- Raw context without a website.
- Drive reference folder without a complete workspace.

## Generation contract tests

- Valid reference attachment.
- Missing reference attachment.
- Invalid provider configuration.
- Incorrect aspect ratio.
- Multiple outputs returned unexpectedly.
- Composite image returned instead of an independent creative.
- Temporary provider failure.
- Permanent provider failure.

## Brand tests

- Original logo preservation.
- Approved logo scaling.
- Unauthorized recoloring.
- Correct tonal mapping.
- Muted reference color preservation.
- Gradient adaptation.
- Natural color preservation.

## Content tests

- Supported product claim.
- Unsupported product claim.
- Missing required text.
- Incorrect text.
- Text overflow.

## Batch tests

- One reference.
- Three-reference pilot.
- Multiple independent references.
- Invalid reference inside a valid batch.
- Interrupted execution.
- Resume after interruption.
- Resume after upload failure.
- Prevention of duplicate generation.
- Prevention of output overwrite.
- Correct manifest totals.

Use synthetic fixtures when necessary for automated tests.

Do not present synthetic fixtures as generated production creatives.

---

# 28. Real production smoke test

After automated tests pass, perform a small real production test if an authorized image provider is available.

Use multiple visual categories.

Confirm:

- The actual reference reaches the generator.
- The effective prompt contains the correct constraints.
- The output is an independent image.
- The reference style is preserved.
- The original logo is composited.
- The output uses verified product facts.
- The final image passes the applicable quality gates.
- The manifest records the actual output.

Do not claim real image-generation compatibility based only on mocked tests.

If real generation cannot be executed, report the missing provider, permission, credential or capability.

Do not declare full production readiness when the real generation stage is unverified.

---

# 29. Repository documentation corrections

Update:

- SKILL.md
- README.md
- CHANGELOG.md
- docs/conflict-report.md
- docs/requirements-matrix.md
- references/execution-map.md
- references/brand-and-asset-guardrails.md
- references/creative-workflow.md
- references/prompt-construction.md
- references/quality-gates.md
- references/output-contract.md
- Applicable templates.

Add documentation for:

- Installation.
- Runtime requirements.
- Supported image providers.
- Capability limitations.
- Input formats.
- Reference-only folder usage.
- Original asset usage.
- Color adaptation.
- Pilot generation.
- Batch execution.
- Quality validation.
- Resume operations.
- Error handling.
- Output structure.
- Automated testing.

Synchronize the skill metadata with the repository release version.

Use version 1.2.0 for this correction if compatible with the repository's current version history.

Do not leave the changelog and skill metadata inconsistent.

---

# 30. Default configuration

Implement a validated configuration equivalent to:

```yaml
execution:
  mode: autonomous
  reference_mode: strict
  process_individually: true
  resume_enabled: true
  concurrency: 1
  overwrite_existing: false

pilot:
  enabled: true
  representative_reference_count: 3
  mandatory_gates_required: true

generation:
  output_count_per_reference: 1
  require_actual_reference_attachment: true
  allow_collage: false
  allow_generic_template: false
  preserve_reference_visual_treatment: true
  preserve_reference_layout: true

design:
  visual_style: reference_controlled
  human_art_direction: strict
  color_mapping: perceptual_tonal_adaptation
  preserve_relative_lightness: true
  preserve_saturation_behavior: true
  preserve_gradient_behavior: true
  preserve_reference_typography_hierarchy: true

assets:
  original_logo_required_when_applicable: true
  original_product_required_when_applicable: true
  deterministic_compositing: true
  invented_product_interfaces: false

validation:
  require_mandatory_gates: true
  target_score: 95
  maximum_position_deviation_percent: 3
  maximum_relative_size_deviation_percent: 5
  required_text_accuracy_percent: 100
  maximum_corrective_generation_attempts: 3
  reject_unverified_critical_requirements: true

output:
  format: PNG
  dimensions: match_reference
  aspect_ratio: match_reference
  individual_files: true
  save_reference_analysis: true
  save_compiled_prompts: true
  save_quality_reports: true
  save_manifest: true
  save_execution_logs: true
```

Validate configuration values.

Do not expose unsupported options as functional capabilities.

---

# 31. End-to-end acceptance criteria

The skill passes implementation validation when:

- All identified instruction conflicts are resolved.
- The active workflow has one authoritative execution policy.
- The repository contains functional implementation scripts.
- The repository contains validated schemas.
- The provider capability check works.
- Missing dependencies are handled correctly.
- Input inventory is accurate.
- Reference mapping is independent and traceable.
- Color adaptation follows reference behavior.
- Original assets are protected.
- Prompt compilation is reference-specific.
- Invalid references are reported.
- Collage-based final outputs are rejected.
- Batch state survives interruption.
- Resume does not regenerate valid approved outputs.
- Mandatory validation failures prevent approval.
- Automated tests pass.
- Version metadata is consistent.
- Documentation describes actual functionality.

The skill passes full production validation only when the applicable real provider smoke tests also pass.

Do not confuse code-level validation with image-generation quality validation.

---

# 32. GitHub implementation workflow

Inspect the current Git status.

Preserve unrelated user changes.

Create an appropriate working branch when possible.

Implement corrections in logical stages.

Run the applicable tests after each stage.

Review the final changes.

Perform a security and dependency review.

Check for exposed secrets.

Update documentation.

Create meaningful commits.

Push changes only to the authorized repository and branch.

Do not overwrite unrelated work.

Do not force-push.

Verify the remote commit after pushing.

If push permission is unavailable, preserve the implemented changes and report the blocker.

---

# 33. Final execution report

Return an evidence-based final report.

Include:

- Original repository version.
- Original commit identifier.
- Updated version.
- Updated commit identifier, if pushed.
- Issues found.
- Issues corrected.
- Remaining issues.
- Files modified.
- Files created.
- Skills used.
- Dependencies installed.
- Tests executed.
- Tests passed.
- Tests failed.
- Provider capabilities verified.
- Real generation tests executed.
- Reference fidelity validation results.
- Asset integrity validation results.
- Color adaptation validation results.
- Batch recovery validation results.
- Security validation results.
- GitHub push status.

Use one final status:

- COMPLETED_AND_PRODUCTION_VERIFIED
- IMPLEMENTED_AND_TESTED_PROVIDER_UNVERIFIED
- COMPLETED_WITH_LIMITATIONS
- BLOCKED
- FAILED

Do not claim 100% production reliability without sufficient execution evidence.

---

# 34. Final mandatory guardrail

Do not stop after writing another roadmap.

Do not stop after writing another Markdown instruction module.

Do not stop after creating empty scripts.

Do not stop after generating example code without integrating it.

Implement the required corrections in the repository.

Execute the applicable tests.

Correct identified failures.

Preserve the reference-controlled design philosophy.

The final production agent must generate independent, professional, humanized social media creatives that follow the supplied reference layout, supplied brand colors, product context and original assets.

The final agent must not substitute generic AI-style graphics for the reference.

The final agent must not substitute a collage for independent output files.

The final agent must report actual results, actual limitations and actual validation evidence.