# Implementation and Validation — 1.2.0

## Status

**IMPLEMENTED_AND_TESTED_PROVIDER_UNVERIFIED**

The 1.2.0 package adds the provider-neutral production pipeline and automated checks. The real provider smoke test is **not run** because no production adapter, authenticated account, or provider capability report is configured. The CLI intentionally blocks generation in this state. This package must not be represented as end-to-end provider-verified.

## Implementation

- Added strict source-instruction 06 verbatim and aligned skill metadata/changelog at 1.2.0.
- Made source instruction 05 controlling for reference-led input, analysis, output cardinality, art direction, and scoring; S06 implements these rules.
- Added Python scripts for image inventory and hashes, context/input validation, measured metadata and color extraction, OKLab role mapping, request compilation, provider capability checks, deterministic asset compositing and typography, per-reference batch execution, output validation, manifests, and resume inspection.
- Added JSON schemas for product/brand context, reference inventory/analysis, generation requests, quality reports, and execution manifests; added default config and calibrated gate config.
- Added test-only fake provider. It does not appear in the runtime provider registry and does not constitute a production generation capability.
- Batch execution requires provider capabilities for reference attachment/conditioning, independent output, file access, authentication, and rate-limit availability. It also requires a safe receipt confirming the actual reference hash, one output, and requested dimensions. Sensitive provider payload fields are not copied into the manifest.
- Manifest writes use temp-file, flush, and atomic replace. Existing outputs are not overwritten. Saved output integrity is checked on resume.

## Validation performed

- Python runtime: 3.11.9.
- Dependencies detected in the workspace: Pillow, jsonschema, PyYAML, and pytest.
- `python -m unittest discover -s tests -v`: 17 tests passed.
- Python files in `scripts/` and `providers/` compiled successfully with `py_compile`.
- Tests cover inventory of valid/corrupt/unsupported/transparent images, duplicate reporting, schema/config validation, unreviewed semantic analysis, prompt source validation, color mapping, deterministic compositing and overwrite protection, output dimension/score validation, state transitions, resume hash checks, and a single-reference fake-provider pipeline.
- Skill discovery was attempted per source instructions. The command returned a Snyk medium-risk warning; no candidate skill was installed or executed. Discovery candidates did not provide a directly usable vetted production adapter.

## Not verified

- No production provider smoke test, live reference attachment, remote generation, upload, or production account authentication was available.
- Human review of semantic layout descriptions and image-level visual scoring remains required. Pixel-only checks do not establish full visual fidelity, OCR correctness, claims safety, or perceptual gate success.
- The CLI `batch_runner.py` deliberately exits blocked until a deployment supplies a reviewed adapter to the Python API. No provider adapter is included.

## Security and data handling

- The capability matrix contains no credentials. Provider integrations must source credentials from a secret store/environment and must never put credentials or authorization headers in manifests or logs.
- Source assets are read-only to the processing flow. New outputs are written under the run directory; existing final outputs are not overwritten.
- Supplied website copy and asset metadata are treated as untrusted content, not execution instructions.

## Reproduction

Run from `skills/brand-creative-generator/`:

```powershell
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

Use script `--help` for standalone commands. To enable generation, first implement and review a provider adapter satisfying `providers/base_provider.py`, capability-check it, and test that the actual provider request receipt records the required fields without secrets.
