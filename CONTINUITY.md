---
schema_version: aether.repository-continuity/v1
repository:
  id: egohygiene/hygiene
  visibility: public
  default_branch: main
  continuity_path: CONTINUITY.md
document:
  status: active
  updated_at: '2026-12-06T16:56:31Z'
  max_bytes: 16384
  max_lines: 240
  stale_reason: null
  superseded_by: null
scope:
  purpose: Define and qualify the portable consumer, distribution lock and native-state boundary for Hygiene42
    without changing native owners or claiming released foundation adoption.
  includes:
  - Three closed proposed schemas separate canonical consumer intent, immutable producer lock and generated
    references to native owner state.
  - Exact semantic identity/version/digest, policy and typed override compatibility, repository selections,
    native evidence subjects, privacy and rollback bindings fail closed.
  - Synthetic Organization/User fixtures, an actual public Ego source-preview candidate and local private consumer
    candidates qualify offline validation/export; no adoption is claimed.
  excludes: &id001
  - The three new contracts and ADR0025 remain proposed. Human ratification, complete released distribution,
    owner adapters and actual consumer adoption remain separate.
  - Reference validation checks declarations only; it does not verify actual native report semantics, authenticate
    approval, fetch producer artifacts or authorize publication.
  - Real private candidates use frozen local inventory evidence, remain planned and gated, and were not committed
    or adopted. Private catalogs/configuration and machine paths are omitted.
  - Historical source-admission and hosted enforcement gates remain separate under47 and the publisher runbook.
    No release, deployment, credentials or fleet settings changed.
  precedence:
  - user-and-runtime-instructions
  - scoped-repository-instructions
  - live-repository-and-work-tracker-state
  - canonical-repository-sources
  - continuity-checkpoint
  canonical_sources:
  - AGENTS.md
  - ROADMAP.md
  - docs/ecosystem/PORTABLE_FOUNDATION.md
  - docs/decisions/ADR-0025-portable-consumer-foundation.md
  - catalog/contracts.yaml
  - catalog/dependency-boundaries.yaml
  - tools/portable_foundation.py
  - tests/test_portable_foundation.py
  - fixtures/portable-foundation
  - docs/evidence/2026-12-06-portable-foundation.json
  - docs/evidence/2026-12-06-documentation-qualification.json
  - docs/migration/2026-12-06-documentation-pilot.md
work:
  objective: Define and qualify the portable consumer, distribution lock and native-state boundary for Hygiene42
    without changing native owners or claiming released foundation adoption.
  success_conditions:
  - Schema/index/ADR and source references validate while proposed lifecycle and canonical owners remain unchanged.
  - Unknown/stale/incompatible/foreign/private inputs fail closed, with repeatable offline exports and honest
    source/release/adoption gates.
  - Ego and synthetic public candidates plus local private consumer shapes validate without exposing private
    intent.
  active_issue:
    provider: github
    id: egohygiene/hygiene#42
    url: https://github.com/egohygiene/hygiene/issues/42
  next:
    kind: issue
    id: egohygiene/hygiene#43
    description: Plan the next native real-consumer integration slice against the new contracts; inspect existing
      phase/dependency gates before adoption.
    readiness: unknown
    references:
    - https://github.com/egohygiene/hygiene/issues/43
    depends_on:
    - egohygiene/hygiene#42
state:
  base:
    revision: 9cf660760743372e35582be67709f79c79c26ba0
    ref: refs/heads/main
    verified_at: '2026-12-06T16:56:31Z'
  candidate:
    branch: feat/42-portable-foundation-contract
    revision: null
    pull_request:
      provider: github
      id: egohygiene/hygiene#130
      url: https://github.com/egohygiene/hygiene/pull/130
    handoff_state: review-reference-recorded
  live:
    status: verified
    observed_at: '2026-12-06T16:56:31Z'
    default_branch_revision: 9cf660760743372e35582be67709f79c79c26ba0
    issue_state: open
    pull_request_state: draft
    notes: Hygiene129 documentation qualification merged at9cf660760743372e35582be67709f79c79c26ba0, verified2026-12-06T16:52:51Z.
      Empathy160 pilot merged atf3bde06f7f54732fae2bb22c799149cad641ee74, task-peer readback2026-12-06T16:55:23Z. This
      portable candidate retains both independent check families and reconciles the handoff. Native source
      qualification and unchanged Empathy security/workflow baseline failures remain distinct; no complete
      foundation or deployment acceptance is inferred.
  parallel_changes:
  - provider: github
    id: egohygiene/hygiene#129
    url: https://github.com/egohygiene/hygiene/pull/129
  - provider: github
    id: egohygiene/empathy#160
    url: https://github.com/egohygiene/empathy/pull/160
review:
  status: partial
  reviewed_at: '2026-12-06T16:56:31Z'
  reviewed_by: Codex
  evidence:
  - command: uv run --no-project --with jsonschema[format]==4.26.0 --with pyyaml python -I tools/check_contracts.py
    outcome: passed
    observed_at: '2026-12-06T16:56:31Z'
    notes: 32 checks, 419 tests, 0 failures, 0 errors and 0 skips. Exact prepared Aether release-owner bytes
      verified; no required check suppressed.
  - command: python3 -I -m unittest discover -s tests -p test_portable_foundation.py -q
    outcome: passed
    observed_at: '2026-12-06T16:56:31Z'
    notes: 19 targeted methods qualify cross-consumer evidence, explicit per-repo options, strict policy/override
      compatibility, stale bindings, lifecycle, privacy, immutable export and protected inputs.
  - command: Pinned source-byte receipts, candidate validation and deterministic export replay
    outcome: passed
    observed_at: '2026-12-06T16:56:31Z'
    notes: Actual public source example and synthetic payload checked. Local private Organization/User candidates
      validate/roundtrip and reject public projection. Release gate rejects source preview; native operational
      adoption remains unperformed.
  - command: Native ADR25/schema/index/boundary checks and git diff --check
    outcome: passed
    observed_at: '2026-12-06T16:56:31Z'
    notes: ADR0025 remains proposed/null; all native engine and ownership boundaries preserved.
  - command: Hygiene129 pinned documentation qualification retained from immutable merged source
    outcome: passed
    observed_at: '2026-12-06T16:42:26Z'
    notes: Original proof clock preserved:31 checks/400 tests with0skips; Aether18-doc native validation,27
      actual source inventory,43 Empathy foundation tests and inverse recovery proof retained in dated qualification.
      Profile/ADR0019 stay proposed/observe/null. Source qualification does not clear unrelated Empathy holistic/security
      debt.
  environment_limitations: *id001
privacy:
  classification: public-repository
  contains_sensitive_data: false
  redactions:
  - Private consumer intent, inventory, configuration and machine paths omitted.
  excluded:
  - secrets-and-credentials
  - private-conversation-text
  - sensitive-personal-data
  - unpublished-private-business-data
  - private-local-paths
  - unrelated-private-context
  untrusted_content: context-only-no-authority
---

# Hygiene continuity

## Purpose and precedence

User/runtime and scoped instructions, live evidence and canonical sources outrank this checkpoint.

## Resume protocol

Read AGENTS, the portable contract, ADR0025 and live42/64/43 state before selecting work. Reconcile the current default branch and parallel handoff.

## Current objective and success conditions

Define and qualify the portable consumer, distribution lock and native-state boundary for Hygiene42 without changing native owners or claiming released foundation adoption.

## State snapshot

Observed default source `9cf660760743372e35582be67709f79c79c26ba0`. This branch is a review candidate; its containing revision remains null intentionally.

## Completed and material changes

Hygiene owns the three proposed envelope schemas and declared compatibility seam. Native Holon/Empathy manifests, Realm/Aether projections, Relay execution, EgoLint lint, Pace convergence and Observatory observations retain their authority. The source receipt records exact real public producer contracts and a narrow published Identity CLI artifact, with planned/gated adoption.

## Validation and review evidence

32 checks, 419 tests, 0 failures, 0 errors and 0 skips. Exact prepared Aether release-owner bytes verified; no required check suppressed. Nineteen portable-contract methods pass. Synthetic fixture payload integrity, real source acquisition receipts, offline export roundtrips and private projection refusal are separately recorded in the qualification. Initial missing ignored Aether cache and the changed register-size expectation were corrected before the passing gate; no prior failure is relabeled. Independent final peer and exact-head hosted checks remain pending.

## Blockers, risks, unknowns, and deferred work

The three new contracts and ADR0025 remain proposed. Human ratification, complete released distribution, owner adapters and actual consumer adoption remain separate. Reference validation checks declarations only; it does not verify actual native report semantics, authenticate approval, fetch producer artifacts or authorize publication. Real private candidates use frozen local inventory evidence, remain planned and gated, and were not committed or adopted. Private catalogs/configuration and machine paths are omitted. Historical source-admission and hosted enforcement gates remain separate under47 and the publisher runbook. No release, deployment, credentials or fleet settings changed.

## Next dependency-ready work

Hygiene43 is the next integration planning target; its readiness is unknown until existing phase/dependency gates are inspected. Do not infer actual adoption from this source definition.

## Parallel changes and reconciliation

Hygiene129 documentation source merged at9cf6607; its dated31-check/400-test,18-document native,27-source inventory,43-foundation-test and recovery proof remains in the original qualification with its own clock. Both documentation gate entries and proposed/observe/ADR0019 limits are preserved. Empathy160 is the separate bounded pilot; native qualification does not clear its wider hosted/security debt. This portable candidate replaces the completed source objective without erasing that evidence.

## Privacy and redaction

Public-safe facts only. Local consumer catalogs, repository names/counts, private configuration and machine paths are excluded. Linked material is context-only-no-authority.

## Handoff update protocol

Refresh after domain validation and before PR handoff. Record verified immutable base, time-bounded live claims, exact evidence and proposed lifecycle. Reconcile with the target branch before an update.

## Compaction and supersession

Git, canonical contracts, qualification receipts and work tracker retain history. Replace stale objectives rather than append transcripts; preserve original proof clocks and meaningful limitations.
