# Brand Creative Generator

This package contains an installable skill for product context research, brand prompt generation, social media creative production, and reference-controlled image generation.

## Install

Copy `skills/brand-creative-generator/` into the target agent's skills directory. Keep the folder name and the `name` value in `SKILL.md` unchanged.

## Run

Use the skill when asked to research a product, define a brand identity, generate reusable brand prompts, create social media creative, or produce images from brand assets and references. The agent must read the complete source instruction files applicable to the task. `references/execution-map.md` defines the sequence.

The five source instruction files in `skills/brand-creative-generator/references/source-instructions/` are preserved verbatim from the supplied files. They are authoritative task instructions. The orchestration and other references explain how to apply them together.

## Folder structure

```text
brand-creative-generator/
├── README.md
├── CHANGELOG.md
├── docs/
│   ├── conflict-report.md
│   └── requirements-matrix.md
└── skills/
    └── brand-creative-generator/
        ├── SKILL.md
        ├── assets/
        │   ├── brand-prompt-template.md
        │   ├── post-brief-template.md
        │   └── output-manifest-template.md
        └── references/
            ├── execution-map.md
            ├── website-visual-extraction.md
            ├── input-and-research.md
            ├── brand-and-asset-guardrails.md
            ├── creative-workflow.md
            ├── prompt-construction.md
            ├── quality-gates.md
            ├── output-contract.md
            └── source-instructions/
                ├── 01-brand-prompt-generator-system.md
                ├── 02-universal-product-context-generator.md
                ├── 03-brand-creative-generation-agent.md
                ├── 04-brand-controlled-image-generation-agent.md
                └── 05-strict-reference-fidelity-humanized-production.md
```

## Tool limitations

The skill does not assume access to Google Drive, a browser, image-generation tools, image-editing software, or a social platform API. It requires the agent to use applicable available and authorized capabilities, report unavailable ones, and never claim an operation succeeded without verification.
