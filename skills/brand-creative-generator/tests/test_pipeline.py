"""Functional tests for reference inventory, validation, compositing, prompts, and resumption."""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image

SKILL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SKILL / "scripts"))
sys.path.insert(0, str(SKILL))

from analyze_reference import analyze
from batch_runner import execute_batch
from compile_prompt import compile_prompt
from composite_assets import composite
from core import load_json, sha256_file, validate_schema
from inventory_references import inventory
from manage_manifest import create_manifest, transition, verify_saved_outputs
from map_brand_colors import map_colors
from resume_batch import inspect_resume
from validate_config import validate as validate_config
from validate_input_assets import validate_inputs
from validate_output import validate as validate_output
from providers.base_provider import GenerationResult, ProviderCapabilities


class FakeProvider:
    """Test-only fake. It is not in the production provider registry."""
    def capabilities(self):
        return ProviderCapabilities("test-fake", True, True, True, ("PNG",), ("1:1",), (1024, 1024), True, True, True, True)

    def generate(self, *, reference_path, reference_id, prompt, width, height, output_path, correction_instructions=None):
        self.calls = getattr(self, "calls", []) + [(reference_id, correction_instructions)]
        Image.new("RGB", (width, height), "white").save(output_path)
        from core import sha256_file
        return GenerationResult(f"test-{len(self.calls)}", output_path, (reference_id,),
                                {"reference_id": reference_id, "reference_sha256": sha256_file(reference_path),
                                 "output_count": 1, "width": width, "height": height})


def reviewer_pass(image_path, request, context):
    scores = {"reference_layout_fidelity": 25, "reference_visual_treatment": 20,
              "brand_color_adaptation": 15, "professional_visual_quality": 15,
              "typography_and_marketing_copy": 10, "original_asset_integrity": 10,
              "technical_output_quality": 5, "total": 100}
    gates = [{"gate": name, "status": "pass", "evidence": "fixture-backed test review"}
             for name in ("reference_visual_treatment", "brand_color_adaptation", "professional_visual_quality", "unsupported_claims", "unauthorized_major_elements")]
    return {"scores": scores, "mandatory_gates": gates, "approval_status": "approved"}


class PipelineTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.refs = self.root / "refs"
        self.refs.mkdir()

    def tearDown(self):
        self.temp.cleanup()

    def write_image(self, name, size=(80, 60), color="navy", fmt="PNG"):
        path = self.refs / name
        Image.new("RGBA" if fmt == "PNG" else "RGB", size, color).save(path, format=fmt)
        return path

    def test_inventory_jpeg_and_png(self):
        self.write_image("a.png")
        self.write_image("b.jpg", fmt="JPEG")
        result = inventory(self.refs)
        self.assertEqual(result["counts"]["supplied"], 2)
        self.assertEqual(result["counts"]["excluded"], 0)
        self.assertTrue(all(row["sha256"] for row in result["references"]))

    def test_inventory_detects_fully_transparent_image(self):
        Image.new("RGBA", (20, 20), (0, 0, 0, 0)).save(self.refs / "transparent.png")
        result = inventory(self.refs)
        self.assertEqual(result["references"][0]["exclusion_reason"], "fully_transparent")

    def test_inventory_detects_corrupt_unsupported_and_empty(self):
        (self.refs / "corrupt.png").write_bytes(b"not an image")
        (self.refs / "unsupported.svg").write_text("<svg/>", encoding="utf-8")
        (self.refs / "empty.jpg").write_bytes(b"")
        result = inventory(self.refs)
        reasons = {row["filename"]: row["exclusion_reason"] for row in result["references"]}
        self.assertIn("decode_error", reasons["corrupt.png"])
        self.assertEqual(reasons["unsupported.svg"], "unsupported_file_format")
        self.assertEqual(reasons["empty.jpg"], "empty_file")

    def test_duplicate_names_and_content_are_reported_not_deduplicated(self):
        first = self.refs / "a" / "same.png"
        second = self.refs / "b" / "same.png"
        first.parent.mkdir(parents=True)
        second.parent.mkdir(parents=True)
        Image.new("RGB", (10, 10), "red").save(first)
        Image.new("RGB", (10, 10), "red").save(second)
        rows = inventory(self.refs)["references"]
        self.assertEqual(len(rows), 2)
        self.assertTrue(all(row["duplicate_content"] for row in rows))
        self.assertTrue(all(row["eligibility_status"] != "excluded" for row in rows))
        self.assertTrue(all("duplicate_filename_distinct_source_paths" in row["warnings"] for row in rows))

    def test_uniform_image_requires_review(self):
        self.write_image("blank.png", color="white")
        row = inventory(self.refs)["references"][0]
        self.assertEqual(row["eligibility_status"], "review_required")

    def test_reference_analysis_marks_semantics_unreviewed(self):
        path = self.write_image("ref.png", size=(100, 50))
        result = analyze(path, "REF-X")
        self.assertEqual(result["image"]["aspect_ratio"], 2.0)
        self.assertEqual(result["review_status"], "human_review_required")
        self.assertEqual(result["elements"], [])

    def test_raw_context_without_website_is_valid(self):
        self.write_image("ref.png")
        inv_path = self.root / "inventory.json"
        from core import atomic_write_json
        atomic_write_json(inv_path, inventory(self.refs))
        raw = self.root / "product.md"
        raw.write_text("User-supplied product context.", encoding="utf-8")
        self.assertEqual(validate_inputs(inv_path, raw_context_path=raw), [])

    def test_generation_request_requires_actual_reference(self):
        req = {"reference_id": "R1", "reference_image": "", "reference_analysis": "a.json",
               "brand_system": "brand", "product_context": "context", "approved_copy": {},
               "composition_constraints": ["lock layout"], "visual_style_constraints": ["editorial"],
               "color_mapping": [], "negative_prompt": ["no collage"], "output_width": 100,
               "output_height": 100, "output_format": "PNG", "output_count": 2}
        errors = validate_schema(req, SKILL / "schemas" / "generation-request.schema.json")
        self.assertTrue(errors)

    def test_color_mapping_preserves_source_swatch(self):
        brand = {"palette": [{"role": "primary", "hex": "#007AFF", "status": "approved"}]}
        reference = {"colors": [{"role": "background", "brand_role": "primary", "hex": "#F2F4F7"}]}
        result = map_colors(brand, reference)
        self.assertEqual(result["mappings"][0]["source_brand_hex"], "#007AFF")
        self.assertEqual(result["mappings"][0]["status"], "creative_color_variation")
        self.assertEqual(brand["palette"][0]["hex"], "#007AFF")

    def test_config_defaults_validate(self):
        import yaml
        config = yaml.safe_load((SKILL / "config" / "default-config.yaml").read_text(encoding="utf-8"))
        self.assertEqual(validate_config(config), [])
        config["generation"]["allow_collage"] = True
        self.assertTrue(validate_config(config))

    def test_asset_composite_preserves_source_and_aspect(self):
        bg = self.write_image("bg.png", size=(100, 100), color="white")
        asset = self.write_image("logo.png", size=(20, 10), color="red")
        original_hash = sha256_file(asset)
        output = self.root / "composite.png"
        receipt = composite(bg, asset, output, 10, 10, 40, 20)
        self.assertEqual(sha256_file(asset), original_hash)
        self.assertTrue(receipt["transformation"]["aspect_ratio_preserved"])
        with Image.open(output) as im:
            self.assertEqual(im.size, (100, 100))

    def test_asset_composite_rejects_distortion_and_overwrite(self):
        bg = self.write_image("bg.png", size=(100, 100))
        asset = self.write_image("logo.png", size=(20, 10))
        with self.assertRaises(ValueError):
            composite(bg, asset, self.root / "bad.png", 0, 0, 30, 30)
        out = self.root / "exists.png"
        out.write_bytes(b"exists")
        with self.assertRaises(FileExistsError):
            composite(bg, asset, out, 0, 0)

    def test_prompt_compiler_rejects_missing_reference_path(self):
        request = {"reference_id": "REF", "reference_image": "missing.png", "reference_analysis": "analysis",
                   "brand_system": "brand", "product_context": "context", "approved_copy": {},
                   "composition_constraints": ["keep position"], "visual_style_constraints": ["flat"],
                   "color_mapping": [], "negative_prompt": ["no collage"], "output_width": 80,
                   "output_height": 60, "output_format": "PNG", "output_count": 1}
        with self.assertRaises(ValueError):
            compile_prompt(request)

    def test_output_validator_rejects_wrong_dimensions_and_does_not_fake_visual_score(self):
        output = self.root / "wrong.png"
        Image.new("RGB", (20, 20), "white").save(output)
        req = {"reference_id": "REF", "output_width": 30, "output_height": 20, "output_format": "PNG",
               "approved_copy": {}, "original_assets": []}
        analysis = {"elements": []}
        report = validate_output(output, req, analysis)
        self.assertEqual(report["approval_status"], "rejected")
        self.assertEqual(report["scores"]["total"], "UNVERIFIED")

    def test_state_machine_rejects_skipping_validation(self):
        config = SKILL / "config" / "default-config.yaml"
        from core import atomic_write_json
        path = self.write_image("ref.png")
        row = {"reference_id": "R", "sha256": sha256_file(path)}
        manifest = create_manifest("RUN-X", config, [row])
        with self.assertRaises(ValueError):
            transition(manifest, "R", "APPROVED")

    def test_resume_detects_changed_source(self):
        path = self.write_image("ref.png")
        row = {"reference_id": "R", "sha256": sha256_file(path), "path": str(path), "eligibility_status": "eligible"}
        manifest = create_manifest("RUN-X", SKILL / "config" / "default-config.yaml", [row])
        Image.new("RGB", (80, 60), "orange").save(path)
        result = inspect_resume(manifest, {"references": [{**row, "sha256": sha256_file(path)}]})
        self.assertEqual(result["stale_source"], ["R"])

    def test_single_reference_batch_uses_provider_and_saves_one_image(self):
        source = self.write_image("one.png", size=(40, 30))
        with Image.open(source) as im:
            from PIL import ImageDraw
            ImageDraw.Draw(im).rectangle((10, 5, 25, 20), fill="white")
            im.save(source)
        inv = inventory(self.refs)
        ref = inv["references"][0]
        analysis = analyze(source, ref["reference_id"])
        analysis["visual_category"] = "minimal"
        analysis["review_status"] = "reviewed"
        analysis_path = self.root / "analysis.json"
        from core import atomic_write_json
        atomic_write_json(analysis_path, analysis)
        req = {"reference_id": ref["reference_id"], "reference_image": str(source.resolve()),
               "reference_analysis": str(analysis_path), "brand_system": "approved brand",
               "product_context": "verified facts", "approved_copy": {},
               "composition_constraints": ["preserve positions"], "visual_style_constraints": ["preserve minimal style"],
               "color_mapping": [], "original_assets": [], "negative_prompt": ["no collage"],
               "output_width": 40, "output_height": 30, "output_format": "PNG", "output_count": 1}
        request_dir = self.root / "requests"
        request_dir.mkdir()
        atomic_write_json(request_dir / f"{ref['reference_id']}.json", req)
        inventory_path = self.root / "inventory.json"
        atomic_write_json(inventory_path, inv)
        run = self.root / "RUN-1"
        manifest = execute_batch(inventory_path=inventory_path, request_dir=request_dir,
                                 run_dir=run, config_path=SKILL / "config" / "default-config.yaml",
                                 provider=FakeProvider(), reviewer=reviewer_pass)
        row = manifest["references"][ref["reference_id"]]
        self.assertEqual(row["state"], "SAVED", row.get("failure_message"))
        self.assertTrue(Path(row["output_path"]).is_file())
        self.assertEqual(len(list((run / "Final").glob("*.png"))), 1)
        self.assertEqual(verify_saved_outputs(manifest), [])


if __name__ == "__main__":
    unittest.main()
