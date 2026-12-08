# Repository catalog contract

`repositories.yaml` is the canonical machine-readable registry for the Ego
Hygiene organization. It uses JSON syntax that is valid YAML 1.2, allowing the
validator to remain dependency-free while retaining the requested `.yaml`
contract path.

## Reviewed public inventory

`repositories.yaml` remains the authored catalog. `public-repositories.json`
is its derived public-only admission interface, with exact provider IDs,
observation boundary and historical aliases. The public observation and offline
adapter never include protected rows/counts or raw complete-catalog hashes.
See [the inventory/checkpoint guide](../docs/ecosystem/PUBLIC_REPOSITORY_INVENTORY.md)
for public schemas, freshness/drift commands, the proposed weekly/event policy,
the pinned Aether audit composition and consumer ownership.

The current public projection binds the explicit `2026-12-08T00:13:07Z`
30-row capture. Native projection/parity/drift and the visibility-first runtime
controls are qualified in [the dated receipt](../docs/evidence/2026-12-08-public-inventory.json).
New `deckystream` and `ethics` identity admission preserves unknown architectural
classification and exact owner source/gate references. The count describes
only that public endpoint capture; no protected inventory is implied.

Do not use the complete-catalog renderer or context tool as a public inventory
adapter. Public consumers pin the explicit public projection, schema and helper
together. Runtime/hosted acceptance remains separate from source authoring.

The contract records current repositories separately from proposed boundaries.
A proposed repository is not permission to create it. Its `create_after` gate
must be satisfied through an accepted architecture decision.

## Validate

```bash
python3 tools/catalog.py --catalog catalog/repositories.yaml validate
python3 -m unittest discover --start-directory tests --pattern "test_*.py"
```

## Generate the human view

```bash
python3 tools/catalog.py \
  --catalog catalog/repositories.yaml \
  render \
  --output docs/generated/REPOSITORIES.md

python3 tools/catalog.py \
  --catalog catalog/repositories.yaml \
  check-generated \
  --output docs/generated/REPOSITORIES.md
```

The generated view is a projection. Ownership changes must be made in the
catalog and accompanied by an architecture decision when they cross repository
boundaries.

## Dependency boundaries

`dependency-boundaries.yaml` is the canonical machine-readable register for
allowed producer-to-consumer direction, stable interface requirements,
forbidden couplings, and expiring exceptions. It is validated against this
repository catalog so boundary entries cannot silently reference an unknown
repository.

```bash
python3 tools/boundaries.py validate
python3 tools/boundaries.py \
  check-generated \
  --output docs/generated/DEPENDENCY_BOUNDARIES.md
python3 tools/boundaries.py scan \
  --repository-root . \
  --repository egohygiene/hygiene
```

See the [dependency-boundary guide](../docs/ecosystem/DEPENDENCY_BOUNDARIES.md)
for rule semantics, scanner scope, and the exception process.

## Repository Intelligence vocabulary

`repository-intelligence-vocabulary.json` is the proposed machine-readable
definition of directed graph relationships used by Repository Intelligence.
Its source/target kinds, inverse display labels, cardinality, and transitivity
rules are owned by Hygiene and validated with the complete-quest fixture.

```bash
python3 tools/intelligence.py validate \
  --snapshot fixtures/repository-intelligence/complete-quest.json \
  --vocabulary catalog/repository-intelligence-vocabulary.json
```

See the
[Repository Intelligence contract](../docs/ecosystem/REPOSITORY_INTELLIGENCE.md)
for identifier, provenance, event, privacy, extension, and compatibility rules.

## Repository presentation profile

`repository-presentation-profile.json` is the proposed semantic baseline for
repository banners, purpose/status, navigation, evidence badges, applicable
setup and policy links, and generated-region ownership. It defines type,
visibility, and lifecycle overrides without generating repository facts.

```bash
python3 tools/presentation.py validate-profile
python3 tools/presentation.py validate-evidence \
  --evidence fixtures/repository-presentation/minimal.valid.json
python3 tools/presentation.py validate-evidence \
  --evidence fixtures/repository-presentation/rich.valid.json
```

See the
[repository presentation guide](../docs/ecosystem/REPOSITORY_PRESENTATION.md)
for applicability, badge-state derivation, evidence, composition, ownership,
and rollout boundaries.

## Public-site surface registry

`public-site-surface-registry.json` is the proposed versioned catalog for
stable public-surface identities, organization and repository route profiles,
aliases, applicability, ownership, dependencies, source artifacts, renderer
expectations, and truthful delivery states. A separate declaration schema lets
each site resolve every registered surface without treating registration as a
publication claim.

```bash
python3 tools/site_surfaces.py validate-registry
python3 tools/site_surfaces.py validate-fixtures
```

The [public-site surface contract](../docs/ecosystem/PUBLIC_SITE_SURFACES.md),
[registry schema](../schemas/public-site-surface-registry.v1.schema.json),
[declaration schema](../schemas/public-site-surface-declaration.v1.schema.json),
and [compatibility fixtures](../fixtures/public-site-surfaces) define the
proposed alpha contract tracked by [ADR-0013](../docs/decisions/ADR-0013-public-site-surface-route-registry.md).

## Repository continuity policy

`repository-continuity-policy.json` composes an immutable Aether continuity
revision into Hygiene-owned applicability, exact required files, source
precedence, information safety, observe/ratchet/enforce rollout, exceptions,
and v1-to-v2 migration. Its upstream artifact paths and SHA-256 digests are
provenance records, not copied protocol implementations.

```bash
python3 tools/continuity.py validate-profile
python3 tools/continuity.py validate-repository --repository .
```

The profile explicitly records all 29 repositories observed by issue #45. The
older repository architecture catalog remains a visible reconciliation input;
its stale count does not reduce the continuity scope. See the
[repository continuity guide](../docs/ecosystem/REPOSITORY_CONTINUITY.md) for
lifecycle truth, privacy, rollout, exception, downstream, and rollback rules.

## Agent-Ready Web profile

`agent-ready-web-profile.json` is the proposed versioned policy and catalog for
human-first websites that expose explicit machine-readable surfaces. It keeps
readability, capability, efficiency, and commerce independent; defines stable
site classes, requirement strengths, maturity, compatibility, extensions, and
ownership; and requires primary references plus registration evidence.

Checkpoint 4 integrates the merged checkpoint catalog as proposed alpha.4.
The profile preserves four independent concerns while adding schema-enforced
cross-layer authority denials, deterministic applicability and requirement
resolution, stable diagnostics and levels, narrow non-passing exemptions,
version- and revision-bound site evidence, explicit upgrade behavior, and
precise consumer handoffs. The separate
`agent-ready-web-conformance.v1.schema.json` describes whole-profile evidence;
five explicitly synthetic fixtures cover every site class. Proposed alpha.5 adds
the optional JournalList `trust-txt` discovery mechanism without changing
existing mechanism meanings or consumer pins. The profile remains
proposed, so its pins support review and compatibility testing but do not claim
release, production eligibility, adoption, publication, monitoring, or
enforcement.

```bash
python3 tools/agent_ready_web.py validate-profile
python3 tools/agent_ready_web.py validate-fixtures
```

See the
[Agent-Ready Web profile guide](../docs/ecosystem/AGENT_READY_WEB.md) for the
catalog matrix, applicability and absence behavior, representation-integrity
rules, capability guards, non-executable commerce boundaries, compatibility
model, conformance resolution and evidence, ownership split, Holon #7 handoff,
and checkpoint exclusions.

## Diagnosis capability

`repository-diagnosis-policy.json` defines proposed observe-only applicability
and composes the immutable Aether record contract without copying its schema.
The [capability guide](../docs/ecosystem/REPOSITORY_DIAGNOSIS.md) links the
declaration schema, bounded reference check and executable synthetic privacy/
freshness examples. No policy activation or repository health is implied.

## Claim provenance

`claim-provenance-policy.json` defines proposed observe-only evidence states and
wording for quantitative, support and compatibility claims. The
[claim guide](../docs/ecosystem/CLAIM_PROVENANCE.md) links the schema, pure
qualification/projection reference, six synthetic pilots and report-only
migration. Existing raw evidence remains with its canonical owner.
