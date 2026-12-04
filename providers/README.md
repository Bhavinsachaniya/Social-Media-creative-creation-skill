# Provider adapter contract

No production provider is bundled or assumed. Add an adapter only after verifying its source, license, dependencies, permissions, data handling, and runtime compatibility. Implement `ImageProvider` from `base_provider.py`.

An adapter must:

- Accept the actual reference image as a separate input.
- Report reference conditioning, independent output, dimensions, format, editing, and output access capabilities.
- Return the provider request ID and IDs of references actually attached.
- Save exactly one independent image to the requested output path.
- Never log credentials or report success without a verified output file.

The host must compare `GenerationResult.attached_reference_ids` with the requested reference before advancing the manifest. Tests use a fake provider only as a test fixture; it is never registered for production.
