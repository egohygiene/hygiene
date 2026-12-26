# Ecosystem architecture decisions

This directory contains organization decisions that materially change
cross-repository ownership, dependency direction, platform policy, or the shape
of the Ego Hygiene ecosystem. Product and tool repositories retain their own
local ADRs.

## Accepted ADR foundation

- [Organization ADR policy](POLICY.md)
- [Normative ADR reference template](ADR-TEMPLATE.md)
- [Onboarding and migration](MIGRATION.md)
- [Acceptance and validation plan](VALIDATION.md)
- [ADR-0002 ratification evidence](RATIFICATION.md)
- [Hygiene #47 inventory and migration checkpoint](../adr-workflow/2026-10-10-hygiene-inventory.md)
- [Continuous decision capture and pinned authoring guidance](../adr-workflow/CAPTURE.md)
- [Source-backfill checkpoint and remaining gates](../adr-workflow/2026-10-18-source-backfill.md)
- [ADR front matter schema](../../schemas/architecture-decision.v1.schema.json)
- [Repository policy-reference schema](../../schemas/architecture-decision-policy-reference.v1.schema.json)
- [Compatibility fixtures](../../fixtures/architecture-decisions)
- [Organization contract index](../../catalog/contracts.yaml)

ADR-0002 and policy v1.2.0 are accepted through explicit maintainer approval.
Hygiene provides the canonical contracts and reference checks; reusable agent
promotion, fleet adoption, CI orchestration, generation, and publication remain
owned downstream and are not implemented by this directory.

## Decision index

| ID | Decision | Status | Date |
| --- | --- | --- | --- |
| [ADR-0001](ADR-0001-holistic-architecture-v0.1.md) | Adopt the holistic ecosystem architecture v0.1 | Accepted | 2026-08-18 |
| [ADR-0002](ADR-0002-organization-adr-and-delivery-history.md) | Establish an organization ADR and delivery-history contract | Accepted | 2026-08-20 |
| [ADR-0003](ADR-0003-route-filament-infrastructure-contracts.md) | Route reusable infrastructure contracts to Filament | Proposed | 2026-08-21 |
| [ADR-0004](ADR-0004-register-sanctuary-incubation-boundary.md) | Register Sanctuary as the bounded incubation owner | Proposed | 2026-08-21 |
| [ADR-0005](ADR-0005-unify-repository-intelligence-projection.md) | Unify repository intelligence as a provenance-aware graph projection | Proposed | 2026-08-25 |
| [ADR-0006](ADR-0006-repository-presentation-profile.md) | Define an evidence-backed repository presentation profile | Proposed | 2026-08-30 |
| [ADR-0007](ADR-0007-repository-release-baseline.md) | Define an inheritable repository release-convention baseline | Proposed | 2026-08-31 |
| [ADR-0008](ADR-0008-repository-continuity-policy.md) | Require repository-owned continuity checkpoints through a versioned context successor | Proposed | 2026-09-08 |
| [ADR-0009](ADR-0009-agent-ready-web-profile-foundation.md) | Define the Agent-Ready Web profile foundation | Proposed | 2026-09-14 |
| [ADR-0010](ADR-0010-agent-ready-web-discovery-representations.md) | Specify Agent-Ready Web discovery and representations | Proposed | 2026-09-14 |
| [ADR-0011](ADR-0011-agent-ready-web-guarded-capability-commerce.md) | Guard Agent-Ready Web capability and commerce publication | Proposed | 2026-09-14 |
| [ADR-0012](ADR-0012-agent-ready-web-integration-conformance.md) | Integrate Agent-Ready Web conformance without collapsing authority | Proposed | 2026-09-14 |
| [ADR-0013](ADR-0013-public-site-surface-route-registry.md) | Define the canonical public-site surface and route registry | Proposed | 2026-09-21 |
| [ADR-0014](ADR-0014-json-compatible-catalogs-and-reference-tools.md) | Keep Hygiene catalogs JSON-compatible with dependency-free reference tools | Proposed | 2026-08-19 |
| [ADR-0015](ADR-0015-compose-pinned-release-validation.md) | Compose pinned owner validation for local release declarations | Proposed | 2026-11-03 |
| [ADR-0016](ADR-0016-public-repository-catalog-and-checkpoints.md) | Keep public repository admission separate from architecture and checkpoint execution | Proposed | 2026-11-09 |
| [ADR-0017](ADR-0017-architecture-coherence-governance.md) | Separate architecture-coherence governance from assessment and conformance | Proposed | 2026-11-09 |
| [ADR-0018](ADR-0018-prospective-change-history-policy.md) | Define prospective change-history semantics separately from release authority and historical normalization | Proposed | 2026-11-12 |
| [ADR-0019](ADR-0019-repository-documentation-locations.md) | Compose canonical documentation locations with existing presentation and continuity | Proposed | 2026-11-12 |
| [ADR-0020](ADR-0020-organization-intelligence-export-hosting.md) | Separate organization Intelligence export composition from its Pages publisher | Proposed | 2026-11-13 |
| [ADR-0021](ADR-0021-repository-diagnosis-applicability.md) | Compose repository diagnosis applicability without taking record ownership | Proposed | 2026-11-14 |
| [ADR-0022](ADR-0022-evidence-backed-claim-provenance.md) | Qualify quantitative and compatibility claims through referenced provenance | Proposed | 2026-11-14 |
| [ADR-0023](ADR-0023-organization-roadmap-composition.md) | Compose organization strategy by stable repository roadmap references | Proposed | 2026-11-14 |
| [ADR-0024](ADR-0024-people-first-editorial-evidence.md) | Separate content metadata evidence from editorial judgment | Proposed | 2026-11-15 |
| [ADR-0025](ADR-0025-portable-consumer-foundation.md) | Separate portable consumer intent from distribution locks and native state | Proposed | 2026-12-06 |
| [ADR-0026](ADR-0026-rust-cargo-applicability.md) | Compose Rust Cargo applicability with project and native owner authority | Proposed | 2026-12-13 |
| [ADR-0027](ADR-0027-progress.md) | Separate durable repository achievements from live progress | Proposed | 2026-12-26 |

ADR-0001's historical Accepted label describes the five-plane decision. Its
original body and four-digit identity preserve that record.
[#47](https://github.com/egohygiene/hygiene/issues/47) tracks the missing
structured metadata, durable approval evidence and source admission. The
[architecture authority map](../ecosystem/ARCHITECTURE.md#authority-and-evidence)
connects later topology changes to their proposed records and observed local
implementations.

Rejected, deprecated, accepted, and superseded decisions remain discoverable.
A replacement links the record it supersedes, and the old record links back
after the replacement is accepted.
