#!/usr/bin/env python3
"""Check the existing proposed documentation contract and synthetic examples.

This is a source check, not filesystem acquisition or policy activation. The
documentation reference retains its existing advisory-only JSON interface.
"""
from __future__ import annotations

import argparse
from pathlib import Path
import sys

from jsonschema import Draft202012Validator, FormatChecker
from jsonschema.exceptions import SchemaError, ValidationError

import documentation_layout as layout

ROOT = Path(__file__).resolve().parents[1]


def schema(name):
    value = layout.parse((ROOT / f"schemas/repository-documentation-{name}.v1.schema.json").read_bytes())
    Draft202012Validator.check_schema(value)
    return Draft202012Validator(value, format_checker=FormatChecker())


def validate_profile():
    selected = layout.profile()
    schema("profile").validate(selected)
    # Resolve the actual existing owners, verifying both profile and helper
    # digests. A matching declaration alone cannot establish compatible bytes.
    for name in ("presentation", "continuity"):
        layout.composed(selected, name)
    return len(selected["categories"])


def validate_examples():
    value = layout.parse((ROOT / "fixtures/repository-documentation/examples.json").read_bytes())
    layout.require(value["schema"] == "egohygiene.repository-documentation-examples/v1")
    layout.require(type(value["cases"]) is list and bool(value["cases"]))
    inventory, assessment = schema("inventory"), schema("assessment")
    identities = set()
    for case in value["cases"]:
        layout.require(case["id"] not in identities)
        identities.add(case["id"])
        # Protected examples intentionally contain opaque, inadmissible payloads.
        # Preserve the reference's pre-inspection denial, never schema-walk them.
        if case["input"].get("visibility") == "public":
            inventory.validate(case["input"])
        result = layout.assess(case["input"])
        assessment.validate(result)
        layout.require(result["state"] == case["expected_state"])
        layout.require(sorted(row["code"] for row in result["diagnostics"]) == sorted(case["expected_codes"]))
        layout.require(result["continuity_assessment"] == case["expected_continuity_assessment"])
        layout.require(result["publication"] == "local-review-only")
    return len(identities)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("validate-profile", "validate-fixtures"))
    args = parser.parse_args()
    try:
        count = validate_profile()
        if args.command == "validate-fixtures":
            count = validate_examples()
    except (OSError, ValueError, TypeError, KeyError, UnicodeError, RecursionError,
            SchemaError, ValidationError):
        # Source diagnostics must not echo a protected fixture's payload.
        print("Documentation contract check failed; source content withheld", file=sys.stderr)
        return 1
    print(f"Documentation {args.command}: {count} checked; proposed source only")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
