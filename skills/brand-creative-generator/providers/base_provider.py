"""Provider-neutral adapter contract. Implementations must verify reference attachment."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Protocol, runtime_checkable


@dataclass(frozen=True)
class ProviderCapabilities:
    provider_id: str
    reference_attachment: bool
    reference_conditioning: bool
    independent_output: bool
    supported_formats: tuple[str, ...]
    supported_aspect_ratios: tuple[str, ...]
    maximum_resolution: tuple[int, int] | None
    image_editing: bool
    output_file_access: bool
    authentication_ready: bool = False
    within_rate_limit: bool = False


@dataclass(frozen=True)
class GenerationResult:
    request_id: str
    output_path: Path
    attached_reference_ids: tuple[str, ...]
    effective_request: dict | None = None


@runtime_checkable
class ImageProvider(Protocol):
    """A trusted adapter implements these methods and never logs credentials."""

    def capabilities(self) -> ProviderCapabilities: ...

    def generate(self, *, reference_path: Path, reference_id: str, prompt: str,
                 width: int, height: int, output_path: Path,
                 correction_instructions: str | None = None) -> GenerationResult: ...
