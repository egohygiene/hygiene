"""Validate and preview an isolated Progress registry candidate. No writes."""

import argparse
import copy
import hashlib
import json
from pathlib import Path

if __package__:
    from . import site_surfaces
else:
    import site_surfaces

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / site_surfaces.REGISTRY_PATH
CATALOG = ROOT / "catalog/progress.json"
VERSION = "1.0.0-alpha.1"
TARGET = "1.0.0-alpha.2"
RULES = {
    "first-win": ("issues", "eligible-issues", 1),
    "ten-deliveries": ("issues", "eligible-issues", 10),
    "milestone-hunter": ("roadmap", "verified-milestones", 1),
    "clean-slate": ("issues", "cleared-inventories", 1),
}


def candidate(catalog):
    """Check the extension against the exact prior shape and route constraints."""
    expected = {
        "schema": "egohygiene.progress-catalog/v1",
        "version": VERSION,
        "status": "proposed",
        "base_registry": {
            "version": site_surfaces.CONTRACT_VERSION,
            "sha256": hashlib.sha256(BASE.read_bytes()).hexdigest(),
        },
        "target_registry_version": TARGET,
        "intelligence_version": TARGET,
    }
    if {k: v for k, v in catalog.items() if k not in ("surface", "rules")} != expected:
        raise ValueError("Progress requires the exact proposed catalog and source pins")
    rules = catalog.get("rules")
    if not isinstance(rules, list) or len(rules) != len(RULES):
        raise ValueError("Incomplete Progress catalog")
    for row, (key, (coverage, counter, target)) in zip(
        rules, RULES.items(), strict=True
    ):
        if not isinstance(row, dict) or not isinstance(row.get("requirement"), str):
            raise TypeError("Missing Progress requirement")
        if (
            not row["requirement"].strip()
            or type(row.get("target")) is not int
            or row
            != {
                "id": key,
                "version": VERSION,
                "requirement": row["requirement"],
                "coverage": coverage,
                "counter": counter,
                "target": target,
            }
        ):
            raise ValueError("Unknown, duplicate or changed Progress rule")

    registry = site_surfaces.load_json(BASE)
    surface = catalog.get("surface")
    routes = {
        "organization": {
            "canonical_route": "/progress/",
            "aliases": ["/intelligence/progress/"],
        },
        "repository": {
            "canonical_route": "/intelligence/progress/",
            "aliases": ["/progress/"],
        },
    }
    if not isinstance(surface, dict) or any(
        surface.get(key) != value
        for key, value in {
            "id": "progress",
            "route_bindings": routes,
            "applicability_rule": "site-declared",
            "default_requirement": "optional",
            "dependencies": {"organization": [], "repository": ["intelligence"]},
            "renderer_contract": "relay-compatible",
            "default_owner": "repository",
        }.items()
    ):
        raise ValueError("Invalid Progress binding")
    overrides = surface.get("site_class_overrides")
    if not isinstance(overrides, dict) or any(
        v != "optional" for v in overrides.values()
    ):
        raise ValueError("Progress must remain optional")
    registry["surfaces"].append(copy.deepcopy(surface))
    registry["surfaces"].sort(key=lambda item: item["id"])
    # Reuse only v1 structural and collision checks in memory. Never serialize
    # an expanded alpha.1 registry or relax the existing version check.
    errors = site_surfaces.validate_registry(
        registry, site_surfaces._known_contracts(ROOT / "catalog/contracts.yaml")
    )
    if errors:
        raise ValueError("; ".join(errors))
    registry.update(version=TARGET, status="proposed", updated="2026-12-26")
    return registry


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preview", action="store_true")
    options = parser.parse_args()
    result = candidate(site_surfaces.load_json(CATALOG))
    if options.preview:
        print(json.dumps(result, indent=2))
    else:
        print("Valid proposed Progress catalog and candidate route bindings")
