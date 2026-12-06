---
schema: egohygiene.architecture-decision/v1
id: ADR-0025
title: Separate portable consumer intent from distribution locks and native state
status: proposed
date: '2026-12-06'
decision_scope: organization
visibility: public
owners:
  - egohygiene/hygiene
issue: https://github.com/egohygiene/hygiene/issues/42
pull_request: https://github.com/egohygiene/hygiene/pull/130
related:
  - ADR-0001
  - ADR-0002
  - ADR-0016
supersedes: []
superseded_by: []
affected_repositories:
  - egohygiene/hygiene
  - egohygiene/holon
  - egohygiene/empathy
  - egohygiene/realm
  - egohygiene/aether
  - egohygiene/relay
  - egohygiene/egolint
  - egohygiene/pace
  - egohygiene/observatory
  - egohygiene/identity
  - egohygiene/mindgarden
  - egohygiene/filament
affected_contracts:
  - egohygiene.organization-consumer/v1
  - egohygiene.foundation-distribution/v1
  - egohygiene.organization-resolved-state/v1
implementation_status: in_progress
evidence:
  - type: issue
    url: https://github.com/egohygiene/hygiene/issues/42
    description: Defines the portable organization intent, compatibility lock and native-state seam.
exceptions: []
approval: null
---

# ADR-0025: Separate portable consumer intent from distribution locks and native state

## Context

The platform's producer coordinates and Ego Hygiene's organization identity are
different concerns. Existing generic Holon and Empathy repository manifests do
not define a portable organization intent envelope. Source qualification and a
published complete foundation also have different evidence; several current
producers have no observed GitHub release. Public consumer proof cannot include
private Incompris catalogs or configuration. The user also requested a personal
User binding alongside Organization consumers.

## Decision

Propose three closed v1alpha1 contracts: consumer-owned intent, immutable
distribution compatibility lock and generated local overview referencing native
owner evidence. Semantic capability identity stays independent of producer
coordinates. Explicit repository selections, bounded typed overlays, exact
version/digest bindings, separate lifecycle states and offline exports form the
portable seam. Keep native closure, applicability, lint, materialization,
recovery, evidence authenticity and publication with their existing owners.

## Alternatives considered and rejected

- Hard-coding Ego producer/consumer names in one manifest would prevent independent
  consumer identity and provider movement.
- A new central resolver/ownership engine would duplicate Holon, Empathy, Realm
  and Pace and weaken established preserve/recovery boundaries.
- Treating source contracts as a released distribution would hide acquisition,
  native qualification and adoption gaps.
- Public private-consumer fixtures would expose instance data; use synthetic
  public proof and local private validation instead.

## Consequences and tradeoffs

Consumers can review/export exact intent and lock without a hosted service.
Additional explicit bindings prevent stale or foreign evidence reuse. The
reference validator proves declared relationships, not native report contents,
actual artifact acquisition or authentic approval. Adapters and released
producer bundles remain necessary for operational adoption. Existing native
versions and required-file floors remain unchanged.

## Implementation and evidence links

The [contract](../ecosystem/PORTABLE_FOUNDATION.md), three schemas, offline
reference, adversarial checks and public source-bound examples implement the
definition seam. The [qualification](../evidence/2026-12-06-portable-foundation.json)
records executed checks and remaining gates. The selected Aether decision skill
2.1.0 and continuity skill were read at immutable revision
`dc8a16851f452763ef4f7fbe4bf057d4500b1921`; accepted local policy1.2.0 governs
authoring. This proposal retains null approval; implementation or merge does
not supply human ratification.

## Replacement or exit strategy

Preserve prior profile/lock pairs and native reports/ownership/recovery references.
Version breaking changes and qualify migrations through each native owner.
Rollback restores a reviewed prior pair with exact digests, checks later edits,
and retains authored facts and historical evidence. Consumers can leave by
exporting their intent/state and retaining their own catalogs and payloads.

## Follow-up work

[#43](https://github.com/egohygiene/hygiene/issues/43) owns broader real-consumer
integration. Human ratification, complete published distribution, owner adapters
and actual adoption remain distinct. No provider settings, credentials, release,
deployment or fleet mutation is performed by this contract.
