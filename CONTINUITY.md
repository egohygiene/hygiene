---
schema_version: aether.repository-continuity/v1
repository:
  id: egohygiene/hygiene
  visibility: public
  default_branch: main
  continuity_path: CONTINUITY.md
document:
  status: active
  updated_at: '2026-12-13T00:23:35Z'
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
    description: Root reviews this local proposal and opens or links exact native owner implementation work;
      consumers select an actual reviewed policy pin only after compatible qualification.
    readiness: ready
    references:
    - https://github.com/egohygiene/hygiene/issues/133
    depends_on: []
state:
  base:
    revision: cfbaac470019bc17c3fd8ecefef65e30bccdeb69
    ref: refs/heads/main
    verified_at: '2026-12-13T00:23:50Z'
  candidate:
    branch: codex/hygiene-cargo-133-20261213
    revision: 2f4901ac9e083e4c18961b45f15b787f1c9df2e9
    pull_request: null
    handoff_state: ready-for-review
  live:
    status: verified
    observed_at: '2026-12-13T00:23:50Z'
    default_branch_revision: cfbaac470019bc17c3fd8ecefef65e30bccdeb69
    issue_state: open
    pull_request_state: not-applicable
    notes: Main was observed at the recorded immutable base; issue133 was re-read open before this checkpoint.
      This local candidate has no provider PR. Candidate revision binds the prior functional commit, not this
      containing evidence/continuity successor. Prior PR132 source is included in actual main; its historical
      capture clocks and publication gates remain unchanged.
  parallel_changes:
  - provider: github
    id: egohygiene/hygiene#47
    url: https://github.com/egohygiene/hygiene/issues/47
  - provider: github
    id: egohygiene/pace#31
    url: https://github.com/egohygiene/pace/issues/31
review:
  status: partial
  reviewed_at: '2026-12-13T00:23:35Z'
  reviewed_by: Codex
  evidence:
  - command: python3 -I tools/check_contracts.py --report-directory .cache/cargo-contract-regression-prepared
    outcome: passed
    observed_at: '2026-12-13T00:22:04Z'
    notes: All 33 checks pass;438 unit tests,0 skips. Initial missing-cache run failed 9 setup cases; prepared
      only 3 exact Aether release-owner files and verified all locked SHA-256 digests before successful replay.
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
  environment_limitations:
  - EgoLint already owns bounded Cargo selection; native declaration/lock/toolchain diagnostics for this proposed
    policy remain owner work.
  - No Realm image/project-toolchain host qualification, hosted CI, new-policy native report, consumer adoption,
    approved exception or human policy ratification.
  - Existing ADR-0001 source-admission/publication and Identity/cohort gates remain separate and unresolved.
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

Actual main cfbaac4 and open issue133 were observed for this candidate. Functional 2f4901a is local-only; no provider PR exists. This evidence/continuity successor binds that earlier source commit without a containing self reference. Prior native Intelligence source is already present in main; its original clocks remain historical.

## Completed and material changes

Added Cargo policy/declaration schemas, source-bound Empathy/EgoLint/Realm selections, proposed ADR-0026 and canonical indexes. Synthetic fixtures express expected diagnostics without claiming current native output. No consuming Cargo files, native parsers, workflows or publishers changed.

## Validation and review evidence

Full Hygiene gate passes 33 checks and 438 tests with0 skips after exact 3-file Aether cache preparation; initial setup failure remains recorded. Actual EgoLint 7b4bb57 under 1.85.1 resolves 71 nodes offline/locked without source changes. Synthetic Cargo 101 control preserves its exact inputs. Strict continuity and decoded ADR checks are performed before handoff.

## Blockers, risks, unknowns, and deferred work

Compatible native declaration/lock/toolchain checks remain owner implementation work. The real local Cargo probe is not a new-policy EgoLint report, Realm image proof, full build, MSRV/security test or hosted CI. ADR-0026 approval stays null; no approved exception or fleet activation is inferred. Existing ADR-0001/publication/Identity/cohort gates remain unchanged.

## Next dependency-ready work

Root reviews this proposed contract and routes the exact remaining checks through Empathy/EgoLint/Realm/Relay. Consumers later select the actual reviewed policy commit/digest and compatible owner versions; retain prior pins and authored source for rollback.

## Parallel changes and reconciliation

Parallel Hygiene Intelligence source/workflow and cohort acceptance remain independent. Reconcile this one root handoff semantically with that lane before integration; never overwrite its original source receipts or publication limits.

## Privacy and redaction

Public source identities, bounded exact file hashes and summarized Cargo observations are retained. Raw metadata, machine paths, credentials, private captures and unrelated session content remain outside source. Linked material grants no authority.

## Handoff update protocol

After domain checks, verify exact pinned Aether schema with real date-time/URI checks, negative controls, 12 headings and budgets. Refresh actual provider/PR facts and reconcile overlapping continuity edits before root-owned PR presentation.

## Compaction and supersession

Git, issue 133, the proposed ADR and original qualification receipt retain history. Replace this operational checkpoint for the next authorized slice; tests, source integration and agent output do not ratify policy or finish downstream acceptance.
