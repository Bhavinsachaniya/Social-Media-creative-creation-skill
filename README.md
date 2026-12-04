# Brand Creative Generator

Version 1.2.0. This repository packages a Codex-style skill for evidence-based product context, brand strategy and prompts, and reference-controlled social creative production.

## Install

Copy `skills/brand-creative-generator/` into the target agent's skills directory. Preserve the folder name and `name` in `SKILL.md`. Install the Python dependencies with `python -m pip install -r requirements.txt` from that skill folder.

## Runtime workflow

Read `SKILL.md` and the applicable full source instructions in `references/source-instructions/`. For reference-led work, S05 defines production requirements; S06 defines their runtime implementation. The package accepts equivalent direct uploads and files without requiring a Drive folder structure.

Available scripts in `skills/brand-creative-generator/scripts/`:

- `inventory_references.py`: inspect supplied files, hash them, and classify eligible images.
- `validate_input_assets.py`, `validate_config.py`: validate inputs and runtime configuration.
- `analyze_reference.py`, `extract_color_roles.py`, `map_brand_colors.py`: record image properties and map colors without inventing semantic observations.
- `compile_prompt.py`: compile one structured prompt for a specific reference.
- `check_capabilities.py`: fail closed unless a provider capability report satisfies requirements.
- `composite_assets.py`, `render_typography.py`: deterministic exact asset and text placement.
- `batch_runner.py`: provider-neutral Python batch API. Its CLI does not load an unverified provider.
- `validate_output.py`, `manage_manifest.py`, `resume_batch.py`: QA and persistent per-reference state/resume support.

Use `python -m unittest discover -s tests -v` from the skill folder to run regression tests. JSON schemas, defaults, and thresholds are in `schemas/` and `config/`.

## Provider status

No production image provider is bundled. Production generation remains blocked until a real adapter is registered, authenticated, capability checked, and confirmed through provider receipts. The test provider is test-only. See `docs/implementation-validation-1.2.0.md` for validation evidence and limitations.

## Repository structure

```text
brand-creative-generator/
├── README.md
├── CHANGELOG.md
├── docs/
│   ├── audit-1.1.0.md
│   ├── conflict-report.md
│   ├── implementation-validation-1.2.0.md
│   └── requirements-matrix.md
├── providers/                         # provider capability status
└── skills/brand-creative-generator/
    ├── SKILL.md
    ├── requirements.txt
    ├── assets/                         # reusable templates
    ├── config/                         # defaults and calibrated thresholds
    ├── providers/                      # provider-neutral adapter contract
    ├── references/                     # workflow and original source instructions
    ├── schemas/                        # structured input and output contracts
    ├── scripts/                        # executable processing and validation
    └── tests/                          # test-only fixtures and regression checks
```
