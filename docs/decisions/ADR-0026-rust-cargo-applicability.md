---
schema: egohygiene.architecture-decision/v1
id: ADR-0026
title: Compose Rust Cargo applicability with project and native owner authority
status: proposed
date: '2026-12-13'
decision_scope: organization
visibility: public
owners: [egohygiene/hygiene]
issue: https://github.com/egohygiene/hygiene/issues/133
pull_request: null
related: [ADR-0002, ADR-0025]
supersedes: []
superseded_by: []
affected_repositories: [egohygiene/hygiene, egohygiene/empathy, egohygiene/egolint, egohygiene/realm, egohygiene/relay]
affected_contracts: [egohygiene.repository-rust-cargo/v1, egohygiene.repository-rust-cargo-policy/v1]
implementation_status: in_progress
evidence:
  - type: issue
    url: https://github.com/egohygiene/hygiene/issues/133
    description: Applicability, canonical Cargo paths, lockfile/toolchain rules and native owner handoff.
exceptions: []
approval: null
---

# ADR-0026: Compose Rust Cargo applicability with project and native owner authority

## Context

Empathy already defines language-rust and a repository-owned Cargo manifest.
EgoLint already selects bounded Cargo source for native dependency adapters;
Realm owns environment artifacts. Missing manifests, stale locks and compiler
overrides need actionable evidence without moving these authorities into Hygiene.

## Decision

Propose the observe-only alpha.1 [Cargo contract](../ecosystem/RUST_CARGO.md)
and closed intent schema. Keep project manifests, workspace layout, dependency
choices, MSRV and toolchain declarations canonical. Track locks by default,
including library development; allow only explicitly reviewed library exceptions.
Consume native owner surfaces through exact source selections. Add no Cargo
parser/resolver/report implementation in Hygiene.

## Alternatives considered and rejected

A second Cargo validator in Hygiene would fork existing EgoLint selection and
report semantics. A universal compiler, edition or license would invent project
facts. Requiring Rust artifacts in non-Rust repositories or deleting library
locks would hide applicability and weaken existing reproducibility.

## Consequences and tradeoffs

The proposal is reviewable before downstream implementation. Structural intent
checks cannot establish source truth, lock freshness, native report execution or
approval. Exact owner changes and separate human disposition remain necessary.

## Implementation and evidence links

The contract, source-bound policy, schema and synthetic acceptance fixtures define
the seam. The [native receipt](../evidence/2026-12-13-rust-cargo.json) records a
real EgoLint workspace's offline locked metadata resolution and selected compiler.
It proves neither full build nor minimum-version compatibility. Aether decision
authoring 2.1.0 and continuity 1.1.0 were read at the repository-selected
`dc8a16851f452763ef4f7fbe4bf057d4500b1921`; accepted Hygiene policy 1.2.0 governs
this proposed record. Source integration and tests supply no human acceptance.

## Replacement or exit strategy

Upgrade explicit schema/version/source pins through reviewed owner changes.
Rollback restores a prior reviewed selection while preserving all project-owned
Cargo files, historical receipts, scanner policy and native exception evidence.

## Follow-up work

Empathy composes applicability into its existing profile, EgoLint implements the
remaining diagnostics in native reports, Realm proves project-toolchain admission,
and Relay executes eligible checks. No downstream rollout or release is claimed.
