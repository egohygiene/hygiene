"""Runtime qualification of the existing public admission and drift boundary."""
from __future__ import annotations

import copy
from datetime import timedelta
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import public_inventory as public


class PublicInventoryTests(unittest.TestCase):
    def setUp(self):
        self.catalog = public.read(ROOT / "catalog/repositories.yaml")
        self.discovery = public.read(ROOT / "catalog/public-repository-observation.json")
        self.as_of = self.discovery["observed_at"]

    def compare(self, catalog=None, discovery=None, as_of=None):
        return public.compare(catalog or self.catalog, discovery or self.discovery,
                              as_of or self.as_of, 604800)

    def test_current_public_projection_is_exact_and_native_discovery_matches(self):
        value = public.project(self.catalog)
        self.assertEqual((ROOT / "catalog/public-repositories.json").read_bytes(), public.encoded(value))
        self.assertEqual("current", self.compare()["status"])
        expected = {r["repository_id"]: r["full_name"] for r in self.discovery["repositories"]}
        self.assertEqual(expected, {r["repository_id"]: r["full_name"] for r in value["repositories"]})
        for name in ("deckystream", "ethics"):
            row = next(r for r in value["repositories"] if r["name"] == name)
            self.assertEqual({"unknown"}, {row["role"][key] for key in ("plane", "lifecycle", "maturity")})
            self.assertEqual("source-declared", row["next_gate"]["state"])

    def test_hidden_malformed_rows_do_not_change_projection_or_drift(self):
        catalog = copy.deepcopy(self.catalog)
        discovery = copy.deepcopy(self.discovery)
        hidden = {"visibility": "private", "full_name": object(), "aliases": [object()],
                  "role_evidence": object(), "public_observation": object()}
        catalog["repositories"].append(hidden)
        discovery["repositories"].append(copy.deepcopy(hidden))
        self.assertEqual(public.encoded(public.project(self.catalog)), public.encoded(public.project(catalog)))
        self.assertEqual(self.compare(), self.compare(catalog, discovery))

    def test_ambiguous_visibility_rows_are_not_admitted(self):
        ambiguous = json.loads('{"visibility":"public","visibility":"private","full_name":"hidden/fixture"}',
                               object_pairs_hook=public.pairs)
        self.catalog["repositories"].append(ambiguous)
        before = (ROOT / "catalog/public-repositories.json").read_bytes()
        self.assertEqual(before, public.encoded(public.project(self.catalog)))

    def test_duplicate_keys_in_selected_public_row_fail_closed(self):
        row = self.catalog["repositories"][0]
        row.duplicate_keys.add("name")
        with self.assertRaisesRegex(ValueError, "PUBLIC_INVENTORY_INVALID"):
            public.project(self.catalog)

    def test_partial_discovery_cannot_establish_absence(self):
        self.discovery["source"]["completeness"] = "partial"
        self.discovery["repositories"] = []
        result = self.compare()
        self.assertEqual("incomplete", result["status"])
        self.assertEqual([], result["missing_public"])
        self.assertEqual("not-authorized", result["publication"])

    def test_stale_boundary_is_explicit_and_future_observations_refuse(self):
        stamp = public.instant(self.as_of)
        boundary = (stamp + timedelta(seconds=604800)).strftime("%Y-%m-%dT%H:%M:%SZ")
        stale = (stamp + timedelta(seconds=604801)).strftime("%Y-%m-%dT%H:%M:%SZ")
        self.assertEqual("current", self.compare(as_of=boundary)["status"])
        self.assertEqual("stale", self.compare(as_of=stale)["status"])
        with self.assertRaisesRegex(ValueError, "PUBLIC_INVENTORY_INVALID"):
            self.compare(as_of=(stamp - timedelta(seconds=1)).strftime("%Y-%m-%dT%H:%M:%SZ"))

    def test_complete_missing_identity_is_drift_without_inventing_a_cause(self):
        absent = self.discovery["repositories"].pop()
        result = self.compare()
        self.assertEqual("drift", result["status"])
        self.assertEqual([absent["full_name"]], result["missing_public"])
        self.assertNotIn("reason", result)

    def test_provider_id_detects_rename_and_metadata_change_without_rewriting(self):
        original = copy.deepcopy(self.discovery["repositories"][0])
        row = self.discovery["repositories"][0]
        row.update(full_name="egohygiene/renamed-public-fixture", archived=not original["archived"], default_branch="next")
        result = self.compare()
        self.assertEqual("drift", result["status"])
        self.assertEqual([{"repository_id": original["repository_id"], "from": original["full_name"],
                          "to": row["full_name"]}], result["renamed_public"])
        self.assertEqual([{"repository": row["full_name"], "fields": ["archived", "default_branch"]}], result["changed_public"])
        self.assertEqual([], result["missing_public"])
        self.assertEqual([], result["extra_public"])

    def test_unadmitted_gate_source_becomes_unknown_before_private_text_is_examined(self):
        row = next(r for r in self.catalog["repositories"] if r["visibility"] == "public")
        row["next_gate"] = {"state": "source-declared", "description": object(), "source_observed_at": object(),
                            "source_url": "https://github.com/synthetic-hidden/fixture/blob/" + "a" * 40 + "/secret.md"}
        selected = next(r for r in public.project(self.catalog)["repositories"] if r["name"] == row["name"])
        self.assertEqual({"state": "unknown", "description": None, "source_url": None,
                          "source_observed_at": None}, selected["next_gate"])

    def test_declared_website_alias_is_preserved_and_not_guessed(self):
        row = next(r for r in public.project(self.catalog)["repositories"] if r["name"] == "egohygiene.io")
        self.assertEqual(["website"], row["aliases"])
        candidate = copy.deepcopy(self.catalog)
        next(r for r in candidate["repositories"] if r["visibility"] == "public" and r["name"] != "egohygiene.io")["aliases"] = ["website"]
        with self.assertRaisesRegex(ValueError, "PUBLIC_INVENTORY_INVALID"):
            public.project(candidate)

    def test_native_cli_reproduces_across_names_and_preserves_canonical_input(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            content = (ROOT / "catalog/repositories.yaml").read_bytes()
            outputs = []
            for name in ("first", "differently-named"):
                directory = root / name
                directory.mkdir()
                source = directory / "catalog.json"
                source.write_bytes(content)
                output = directory / "public.json"
                result = subprocess.run([sys.executable, "-I", str(ROOT / "tools/public_inventory.py"),
                    "--catalog", str(source), "project", "--output", str(output)], capture_output=True, timeout=10)
                self.assertEqual(0, result.returncode, result.stderr)
                outputs.append(output.read_bytes())
                refused = subprocess.run([sys.executable, "-I", str(ROOT / "tools/public_inventory.py"),
                    "--catalog", str(source), "project", "--output", str(source)], capture_output=True, timeout=10)
                self.assertEqual(2, refused.returncode)
                self.assertEqual(content, source.read_bytes())
            self.assertEqual(outputs[0], outputs[1])
            self.assertEqual((ROOT / "catalog/public-repositories.json").read_bytes(), outputs[0])

    def test_native_cli_retains_bounded_diagnostic_for_rejected_capture(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "invalid.json"
            path.write_text('{"schema":"secret-fixture-marker","schema":false}')
            result = subprocess.run([sys.executable, "-I", str(ROOT / "tools/public_inventory.py"),
                "check", "--discovery", str(path), "--as-of", self.as_of], cwd=ROOT, capture_output=True, timeout=10)
            self.assertEqual(2, result.returncode)
            self.assertEqual(b"", result.stdout)
            self.assertEqual(b"Public catalog: input, projection or freshness request denied\n", result.stderr)


if __name__ == "__main__":
    unittest.main()
