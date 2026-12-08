---
schema_version: aether.repository-continuity/v1
repository:
  id: egohygiene/hygiene
  visibility: public
  default_branch: main
  continuity_path: CONTINUITY.md
document:
  status: active
  updated_at: '2026-12-08T00:30:29Z'
  max_bytes: 16384
  max_lines: 240
  stale_reason: null
  superseded_by: null
scope:
  purpose: Qualify the reviewed public catalog minimum and refreshed public-only capture for the Relay #153 fleet handoff.
  includes:
  - Fresh public endpoint identities and exact reviewed-public projection with historical role/gate clocks preserved.
  - Source-backed deckystream/ethics admission with unknown compatible plane/lifecycle/maturity.
  - Existing native public helper runtime, privacy/drift controls and deterministic owner-gate parity.
  excludes:
  - Public identity freshness does not certify source roles, maturity, next work, conformance or publication.
  - ADR0016 and checkpoint profile remain proposed; human approval and scheduled/hosted cadence are separate.
  - No actual private inventory, secrets, workflow dispatch, release, deployment or fleet adoption was performed.
  - Historical consumer Audit/Sanity models, admission pins and source clocks remain unchanged.
  precedence:
  - user-and-runtime-instructions
  - scoped-repository-instructions
  - live-repository-and-work-tracker-state
  - canonical-repository-sources
  - continuity-checkpoint
  canonical_sources:
  - AGENTS.md
  - ROADMAP.md
  - catalog/repositories.yaml
  - catalog/public-repositories.json
  - catalog/public-repository-observation.json
  - catalog/organization-checkpoints.json
  - docs/ecosystem/PUBLIC_REPOSITORY_INVENTORY.md
  - docs/decisions/ADR-0016-public-repository-catalog-and-checkpoints.md
  - tools/public_inventory.py
  - tests/test_public_inventory.py
  - docs/evidence/2026-12-08-public-inventory.json
work:
  objective: Qualify the reviewed public catalog minimum and refreshed public-only capture for the Relay #153 fleet handoff.
  success_conditions:
  - Explicit public capture and reviewed source projection agree without protected identities, raw full-catalog hashes or
    silent policy mutation.
  - Native CLI/parity/privacy/drift and full owner regression checks pass at exact recorded source.
  - Consumer integration can use an immutable public artifact/schema/helper pin; unknown and historical evidence stay explicit.
  active_issue:
    provider: github
    id: egohygiene/hygiene#36
    url: https://github.com/egohygiene/hygiene/issues/36
  next:
    kind: issue
    id: egohygiene/relay#153
    description: Consume the qualified public minimum through exact artifact/schema/helper pins; preserve independent historical
      module admission.
    readiness: ready
    references:
    - https://github.com/egohygiene/relay/issues/153
    depends_on:
    - egohygiene/hygiene#36
state:
  base:
    revision: 567ec67757feb259a932a8967af75efc7c6ac681
    ref: refs/heads/main
    verified_at: '2026-12-08T00:30:29Z'
  candidate:
    branch: feat/36-public-catalog-20261208
    revision: null
    pull_request: null
    handoff_state: ready-for-review
  live:
    status: verified
    observed_at: '2026-12-08T00:30:29Z'
    default_branch_revision: 567ec67757feb259a932a8967af75efc7c6ac681
    issue_state: open
    pull_request_state: not-applicable
    notes: Default branch and issue36 read back through GitHub. Source interface eaee94c is pushed; clean runtime29c94ea is
      qualified. This candidate remains a review proposal, not merged or adopted.
  parallel_changes:
  - provider: github
    id: egohygiene/relay#153
    url: https://github.com/egohygiene/relay/issues/153
  - provider: github
    id: egohygiene/egohygiene.io#27
    url: https://github.com/egohygiene/egohygiene.io/issues/27
  - provider: github
    id: egohygiene/relay#106
    url: https://github.com/egohygiene/relay/issues/106
review:
  status: partial
  reviewed_at: '2026-12-08T00:30:29Z'
  reviewed_by: Codex
  evidence:
  - command: uv run --no-project --with jsonschema[format]==4.26.0 --with pyyaml python -I tools/check_contracts.py
    outcome: passed
    observed_at: '2026-12-08T00:30:29Z'
    notes: Clean functional29c94ea:33 checks,431 tests,0failures/errors/skips; unit 47.373s under unchanged 60s cap. Includes 12
      new public-inventory methods.
  - command: Explicit unauthenticated public endpoint capture and independent public/owner source replay
    outcome: passed
    observed_at: '2026-12-08T00:14:53Z'
    notes: Complete public capture 00:13:07Z contains 30 identities. Independent read agrees; new owner heads match. Protected
      inventory was excluded.
  - command: Native project/check-generated/check, full owner schemas/formats, source and Aether auditor pin verification
    outcome: passed
    observed_at: '2026-12-08T00:30:29Z'
    notes: Exact public projection 3d45e21d; private-row/digest invariance, partial/future/stale/rename/alias controls and
      canonical-input preservation pass.
  environment_limitations:
  - Public identity freshness does not certify source roles, maturity, next work, conformance or publication.
  - ADR0016 and checkpoint profile remain proposed; human approval and scheduled/hosted cadence are separate.
  - No actual private inventory, secrets, workflow dispatch, release, deployment or fleet adoption was performed.
  - Historical consumer Audit/Sanity models, admission pins and source clocks remain unchanged.
privacy:
  classification: public-repository
  contains_sensitive_data: false
  redactions:
  - Non-public source rows and raw complete-catalog hashes excluded from public interface receipts.
  - Credentials, local machine paths and actual private inventories omitted.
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

Read AGENTS, the public-inventory guide, ADR0016 and current #36 / Relay #153 / site #27 state. Pin public artifacts and owner interfaces together; do not use the complete authored catalog as public transport.

## Current objective and success conditions

Qualify the public catalog minimum for real fleet data without changing owner engines or claiming complete organization readiness.

## State snapshot

The observed default is `567ec67757feb259a932a8967af75efc7c6ac681`. Pushed interface `eaee94c059e286530e739fe82a9498afd0a4bf00` admits the refreshed public scope. Clean source 29c94ea5fecb1e677d817a02ee62072c2fdcbef5 qualifies runtime/gate behavior; later documentation does not relabel that execution. This candidate is unmerged; its containing revision intentionally stays null.

## Completed and material changes

Explicit unauthenticated discovery captured 30 public repositories at `2026-12-08T00:13:07Z`. Existing native catalog/schema/helper semantics admit deckystream and ethics with exact owner sources and unknown plane/lifecycle/maturity. Old role and gate clocks remain dated declarations. The unchanged helper now has 12 tracked runtime controls and deterministic public parity in the existing owner gate.

## Validation and review evidence

The exact clean runtime source passed 33 checks and 431 tests with zero failures/errors/skips. Native public export repeats across differently named directories, matches the tracked public bytes and refuses canonical-input overwrite. Full owner schemas/formats and exact Aether auditor source verification pass. The dated source receipt maps every original criterion. Final proposed ADR/continuity/link checks and exact-head hosted evidence are separate from those runtime results.

## Blockers, risks, unknowns, and deferred work

Actual private inventory, complete source role/gate reconciliation, scheduled/hosted cadence, retained-baseline operation, consumer rollout, publication and human ratification remain separate. The partial inventory evidence is not a complete Aether organization audit. ADR0016/profile stay proposed; no human approval is inferred from source, tests or merge.

## Next dependency-ready work

Relay #153 can consume the qualified public minimum at its exact pin. Observatory owns normalization; the website owns UI/sealed-export composition and the selected `.github` publisher retains hosting/recovery. Each consumer preserves older model clocks and admission instead of silently adopting new data.

## Parallel changes and reconciliation

Relay #153 and site #27 consume this public source slice. Relay #106 separately reconciles historical/current publication proof. Their drafts and actual deployment acceptance do not become Hygiene policy authority. Portable foundation #42 source remains established; real consumer #43 acceptance is independent.

## Privacy and redaction

Only explicitly public endpoint rows and admitted owner sources enter the new public artifacts. Synthetic hidden inputs qualify invariance. Actual private repository metadata, raw complete-catalog hashes, credentials and machine paths stay outside public receipts.

## Handoff update protocol

Refresh after domain validation and before PR presentation. Record exact source and clocks, use schema-compatible parallel references, preserve original proof attribution and validate format/size/privacy.

## Compaction and supersession

Git, canonical sources and dated evidence retain history. Replace completed current objectives instead of appending a transcript; preserve proposal states and material unknowns.
