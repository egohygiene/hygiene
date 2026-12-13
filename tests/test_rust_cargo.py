"""Intent compatibility only; Cargo and native owners retain source validation."""

import copy
import json
from pathlib import Path
import unittest

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "fixtures/rust-cargo"


class RustCargoIntentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        schema = json.loads((ROOT / "schemas/repository-rust-cargo.v1.schema.json").read_text())
        Draft202012Validator.check_schema(schema)
        cls.validator = Draft202012Validator(schema, format_checker=FormatChecker())
        cls.application = json.loads((FIXTURES / "application.valid.json").read_text())

    def test_compatible_intent_examples(self):
        for path in FIXTURES.glob("*.valid.json"):
            with self.subTest(path=path.name):
                self.assertEqual(list(self.validator.iter_errors(json.loads(path.read_text()))), [])

    def test_policy_retains_observe_boundary_and_exact_owner_selections(self):
        schema = json.loads((ROOT / "schemas/repository-rust-cargo-policy.v1.schema.json").read_text())
        Draft202012Validator.check_schema(schema)
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        policy = json.loads((ROOT / "catalog/repository-rust-cargo-policy.json").read_text())
        self.assertEqual(list(validator.iter_errors(policy)), [])
        for key, value in (("status", "active"), ("approval", {}), ("enforcement", "required")):
            altered = copy.deepcopy(policy)
            altered[key] = value
            self.assertTrue(list(validator.iter_errors(altered)))

    def test_prohibited_application_lock_exception(self):
        source = json.loads((FIXTURES / "library-exception.valid.json").read_text())
        source["workspaces"][0]["kind"] = "application"
        self.assertTrue(list(self.validator.iter_errors(source)))

    def test_unsafe_paths_and_unpinned_policy_are_refused(self):
        for value in ("../Cargo.toml", "/Cargo.toml", ".git/Cargo.toml", "a/../Cargo.toml"):
            source = copy.deepcopy(self.application)
            source["workspaces"][0]["manifest"] = value
            self.assertTrue(list(self.validator.iter_errors(source)), value)
        source = copy.deepcopy(self.application)
        source["workspaces"][0]["toolchain"]["path"] = "../rust-toolchain.toml"
        self.assertTrue(list(self.validator.iter_errors(source)))
        source = copy.deepcopy(self.application)
        source["policy_selection"]["revision"] = "main"
        self.assertTrue(list(self.validator.iter_errors(source)))

    def test_unknown_contract_versions_and_missing_toolchain_are_refused(self):
        for field in ("schema", "version"):
            source = copy.deepcopy(self.application)
            source[field] = "future-unsupported"
            self.assertTrue(list(self.validator.iter_errors(source)))
        source = copy.deepcopy(self.application)
        source["workspaces"][0]["toolchain"]["path"] = None
        self.assertTrue(list(self.validator.iter_errors(source)))

    def test_not_applicable_never_carries_a_required_workspace(self):
        source = copy.deepcopy(self.application)
        source["applicability"]["state"] = "not-applicable"
        self.assertTrue(list(self.validator.iter_errors(source)))

    def test_unreviewed_library_exception_cannot_pass(self):
        source = json.loads((FIXTURES / "library-exception.valid.json").read_text())
        source["workspaces"][0]["exception"] = None
        self.assertTrue(list(self.validator.iter_errors(source)))


if __name__ == "__main__":
    unittest.main()
