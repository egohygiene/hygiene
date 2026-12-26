import copy
import unittest

from tools import progress


class ProgressProposal(unittest.TestCase):
    def setUp(self):
        self.catalog = progress.site_surfaces.load_json(progress.CATALOG)

    def test_opt_in_candidate_does_not_relabel_existing_registry(self):
        base = progress.site_surfaces.load_json(progress.BASE)
        result = progress.candidate(self.catalog)
        self.assertEqual(len(result["surfaces"]), 37)
        self.assertEqual(
            [s for s in result["surfaces"] if s["id"] != "progress"], base["surfaces"]
        )
        self.assertEqual(result["version"], "1.0.0-alpha.2")
        self.assertTrue(progress.site_surfaces.validate_registry(result))
        self.assertEqual(progress.site_surfaces.validate_registry(base), [])
        self.assertEqual(base, progress.site_surfaces.load_json(progress.BASE))

    def test_pins_scope_routes_and_rules_are_closed(self):
        for path, value in [
            (["base_registry", "sha256"], "0" * 64),
            (["status"], "active"),
            (["surface", "route_bindings", "repository", "aliases"], ["/"]),
            (["surface", "site_class_overrides", "application"], "required"),
            (["surface", "dependencies", "repository"], []),
            (["rules", 0, "target"], True),
            (["rules", 1, "id"], "first-win"),
            (["rules", 2, "coverage"], "issues"),
            (["rules", 3, "counter"], "eligible-issues"),
            (["intelligence_version"], "1.0.0-alpha.1"),
        ]:
            with self.subTest(path=path):
                candidate = copy.deepcopy(self.catalog)
                obj = candidate
                for key in path[:-1]:
                    obj = obj[key]
                obj[path[-1]] = value
                with self.assertRaises(ValueError):
                    progress.candidate(candidate)
