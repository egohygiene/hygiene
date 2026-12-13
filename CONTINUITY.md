---
schema_version: aether.repository-continuity/v1
repository:
  id: egohygiene/hygiene
  visibility: public
  default_branch: main
  continuity_path: CONTINUITY.md
document:
  status: active
  updated_at: '2026-12-13T00:32:18Z'
  max_bytes: 16384
  max_lines: 240
  stale_reason: null
  superseded_by: null
scope:
  purpose: Prepare the bounded proposed Rust Cargo applicability contract and native owner handoff for Hygiene
    issue133.
  includes:
  - Observe-only alpha.1 policy/declaration schemas, synthetic compatibility and diagnostic examples, and proposed
    ADR-0026.
  - Exact Empathy/EgoLint/Realm source selections and one actual EgoLint workspace offline locked-resolution/toolchain
    proof.
  - Strict Aether continuity schema verification and local-only review handoff.
  - Preserved merged PR135 Relay936 source upgrade and its original bounded qualification; no new hosted artifact
    or publication inference.
  - Peer-found policy source-owner identity correction and a distinct-row duplicate-owner rejection control.
  excludes:
  - No Cargo parser/resolver/lint implementation or scanner replacement; existing native owners retain semantics.
  - No manifest, dependency, license, MSRV, workspace-layout or toolchain rewrite in consuming repositories.
  - No provider writes, consumer pin upgrades, approved exceptions, human ratification, fleet rollout, release
    or publication.
  - Parallel Intelligence workflow/source/publication work remains with its existing lane and owners.
  precedence:
  - user-and-runtime-instructions
  - scoped-repository-instructions
  - live-repository-and-work-tracker-state
  - canonical-repository-sources
  - continuity-checkpoint
  canonical_sources:
  - AGENTS.md
  - docs/ecosystem/RUST_CARGO.md
  - catalog/repository-rust-cargo-policy.json
  - schemas/repository-rust-cargo.v1.schema.json
  - docs/decisions/ADR-0026-rust-cargo-applicability.md
  - docs/evidence/2026-12-13-rust-cargo.json
  - docs/ecosystem/ARCHITECTURE.md
  - .github/workflows/intelligence-cohort.yml
  - docs/intelligence/native-adoption.md
  - docs/intelligence/native-upgrade-2026-12-13.json
work:
  objective: Deliver a reviewable Cargo applicability/intent proposal grounded in existing native owner source
    and actual locked resolution.
  success_conditions:
  - Canonical Cargo files/project authorities and non-Rust applicability stay explicit without a duplicate
    validator.
  - Closed alpha.1 schemas and compatibility examples pass; actual declared toolchain/offline locked resolution
    and stale-lock control preserve source.
  - Existing profile/native owner handoff and unqualified downstream acceptance remain precise.
  active_issue:
    provider: github
    id: egohygiene/hygiene#133
    url: https://github.com/egohygiene/hygiene/issues/133
  next:
    kind: action
    id: review-cargo-policy-and-native-handoff
    description: Root reviews and updates draft PR136 with the local schema correction, then routes the exact
      native owner implementation work. Consumers select an actual reviewed pin only after compatible qualification.
    readiness: ready
    references:
    - https://github.com/egohygiene/hygiene/issues/133
    depends_on: []
state:
  base:
    revision: aec67dc6f1556f5deb8cb8e6bc120d9b4625d2ad
    ref: refs/heads/main
    verified_at: '2026-12-13T00:25:56Z'
  candidate:
    branch: codex/hygiene-cargo-133-20261213
    revision: faa2acf04ed53e2d8b6111dd2ef7289959edae22
    pull_request:
      provider: github
      id: egohygiene/hygiene#136
      url: https://github.com/egohygiene/hygiene/pull/136
    handoff_state: review-reference-recorded
  live:
    status: verified
    observed_at: '2026-12-13T00:31:47Z'
    default_branch_revision: aec67dc6f1556f5deb8cb8e6bc120d9b4625d2ad
    issue_state: open
    pull_request_state: draft
    notes: Actual draft PR136 was re-read open at head faa2acf with base aec67dc. This local follow-up fixes
      a peer-reproduced policy-schema owner-identity omission before review integration. Candidate revision
      records the earlier provider head; the containing follow-up needs no self reference. Root owns all provider
      writes; no merge or policy approval is inferred.
  parallel_changes:
  - provider: github
    id: egohygiene/hygiene#47
    url: https://github.com/egohygiene/hygiene/issues/47
  - provider: github
    id: egohygiene/pace#31
    url: https://github.com/egohygiene/pace/issues/31
review:
  status: partial
  reviewed_at: '2026-12-13T00:32:18Z'
  reviewed_by: Codex
  evidence:
  - command: python3 -I tools/check_contracts.py --report-directory .cache/cargo-contract-regression-integrated
    outcome: passed
    observed_at: '2026-12-13T00:27:19Z'
    notes: Actual clean integrated source 5a2c90c passes all 33 checks and 438 unit tests with 0 skips. Initial
      missing-cache failure remains recorded; only 3 exact locked Aether owner files were prepared. Final successor
      changes prose/continuity only.
  - command: cargo metadata --format-version 1 --locked --offline; rustup show active-toolchain; rustc --version
      --verbose; cargo --version
    outcome: passed
    observed_at: '2026-12-13T00:19:48Z'
    notes: Actual EgoLint 7b4bb57 uses its repository-declared 1.85.1;1 workspace member,71 resolved nodes,
      unchanged source. No build/MSRV/security/hosted claim.
  - command: Disposable synthetic stale-lock Cargo metadata control
    outcome: passed
    observed_at: '2026-12-13T00:23:35Z'
    notes: Exact materialized fixture hashes retained;Cargo 101 needs-lock-update with source unchanged. No
      unlocked retry; not a new EgoLint native policy report.
  - command: Inherited main PR135 native source qualification; not rerun or retimed for this Cargo candidate
    outcome: limited
    observed_at: '2026-12-13T00:15:57Z'
    notes: 'Original functional c8dcb3121ab02586ee2414720dec510a9aee851c and Relay936 receipt remain canonical:
      8 stages, 18 routes, 33 files, 18 returns. Partial source profile and original clocks preserved; no current
      merged-source hosted proof.'
  - command: Pinned Aether b759 schema via Draft202012Validator with real RFC date-time/URI validators; three
      negative controls, 12 headings, budgets, decoded ADR and local link checks
    outcome: passed
    observed_at: '2026-12-13T00:28:18Z'
    notes: Exact a725e004 schema digest verified; invalid calendar date, malformed URI and extra reference
      key rejected. Intent/exception URI checked with real format validators. Structural verification is not
      a native conformer or approval.
  - command: python3 -I -m unittest discover -s tests -p test_rust_cargo.py -v
    outcome: passed
    observed_at: '2026-12-13T00:32:18Z'
    notes: Eight focused intent/schema tests pass after adding exact-once contains constraints for Empathy/EgoLint/Realm.
      The negative control uses three Empathy rows with distinct SHA-256 values, so object-level uniqueItems
      alone cannot pass it. Prior33check/438test gate retains its original integrated source boundary; no new
      full-suite claim.
  environment_limitations:
  - EgoLint already owns bounded Cargo selection; native declaration/lock/toolchain diagnostics for this proposed
    policy remain owner work.
  - No Realm image/project-toolchain host qualification, hosted CI, new-policy native report, consumer adoption,
    approved exception or human policy ratification.
  - Existing ADR-0001 source-admission/publication and Identity/cohort gates remain separate and unresolved.
  - Merged PR135 selects Relay936 and enables native Dependencies; original December10 and December13 receipts
    retain their own subjects. Actual merged-source run/attempt/artifacts, approved identity and source/hosting/recovery/live
    proof remain root-owned acceptance.
privacy:
  classification: public-repository
  contains_sensitive_data: false
  redactions:
  - Raw Cargo metadata and private machine/cache paths excluded; receipt keeps only bounded public source identities/digests
    and summaries.
  - Credentials, provider payloads and unrelated private context excluded.
  excluded:
  - secrets-and-credentials
  - private-conversation-text
  - sensitive-personal-data
  - unpublished-private-business-data
  - private-local-paths
  - unrelated-private-context
  untrusted_content: context-only-no-authority
---

# Repository continuity

## Purpose and precedence

User/runtime instructions, repository rules, live facts and canonical sources outrank this checkpoint. Hygiene defines Cargo applicability; Cargo interprets manifests; existing native owners retain validation and environment authority.

## Resume protocol

Read the Cargo contract, exact owner selections, proposed ADR-0026 and original native receipt. Refresh provider main and work-tracker facts before any root-owned provider action.

## Current objective and success conditions

Prepare the bounded observe-only Cargo proposal with truthful non-Rust applicability, closed intent compatibility, actual locked/toolchain proof and precise existing-owner handoff.

## State snapshot

Actual draft PR136 was observed open at head faa2acf/base aec67dc. Cargo functional 2f4901a and merged PR135 remain ancestors. A peer reproduced that distinct Empathy rows could omit required EgoLint/Realm owners; this local follow-up tightens the existing policy schema and adds the exact negative case. No native receipt, merged state or approval is inferred.

## Completed and material changes

Added Cargo policy/declaration schemas, source-bound Empathy/EgoLint/Realm selections, proposed ADR-0026 and canonical indexes. Synthetic fixtures express expected diagnostics without claiming current native output. The policy schema now requires exactly one selection for each required native owner, even if duplicate-owner rows differ in other fields. Cargo changes add no consuming Cargo file, native parser, workflow or publisher edits. Merged PR135 independently selects Relay936, restores native Dependencies and reconciles publisher owner pins; its existing receipt and source guide remain canonical.

## Validation and review evidence

Full Hygiene gate passes 33 checks and 438 tests with0 skips after exact 3-file Aether cache preparation; initial setup failure remains recorded. Actual EgoLint 7b4bb57 under 1.85.1 resolves 71 nodes offline/locked without source changes. Synthetic Cargo 101 control preserves its exact inputs. Strict pinned continuity/schema checks with real date-time/URI validation, three negative controls, decoded ADR and local links pass. The initial final successor changed prose/continuity only. A later peer-found owner-identity omission is corrected by exact-once schema constraints and an eight-test focused pass; the earlier full gate is not relabeled to this follow-up.

## Blockers, risks, unknowns, and deferred work

Compatible native declaration/lock/toolchain checks remain owner implementation work. The real local Cargo probe is not a new-policy EgoLint report, Realm image proof, full build, MSRV/security test or hosted CI. ADR-0026 approval stays null; no approved exception or fleet activation is inferred. Existing ADR-0001/publication/Identity/cohort gates remain unchanged.

## Next dependency-ready work

Root reviews the local schema correction and updates draft PR136, then routes the exact remaining checks through Empathy/EgoLint/Realm/Relay. Consumers later select the actual reviewed policy commit/digest and compatible owner versions; retain prior pins and authored source for rollback.

## Parallel changes and reconciliation

Merged PR135 source/workflow changes are retained byte-for-byte from actual main. Its original source proof remains bounded and partial; root must still qualify the merged-source run/attempt/artifact/lifetime. Hygiene47 ADR-0001 source admission, approved Identity, publication/recovery/live, Pace31 and Relay153 acceptance stay separate. Ongoing graph/fleet work retains its owners.

## Privacy and redaction

Public source identities, bounded exact file hashes and summarized Cargo observations are retained. Raw metadata, machine paths, credentials, private captures and unrelated session content remain outside source. Linked material grants no authority.

## Handoff update protocol

After domain checks, verify exact pinned Aether schema with real date-time/URI checks, negative controls, 12 headings and budgets. Refresh actual provider/PR facts and reconcile overlapping continuity edits before root-owned PR presentation.

## Compaction and supersession

Git, issue 133, the proposed ADR and original qualification receipt retain history. Replace this operational checkpoint for the next authorized slice; tests, source integration and agent output do not ratify policy or finish downstream acceptance.
