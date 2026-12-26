---
schema_version: aether.repository-continuity/v1
repository:
  id: egohygiene/hygiene
  visibility: public
  default_branch: main
  continuity_path: CONTINUITY.md
document:
  status: active
  updated_at: '2026-12-26T11:05:42Z'
  max_bytes: 16384
  max_lines: 240
  stale_reason: null
  superseded_by: null
scope:
  purpose: Propose scoped Progress rules and an optional pinned route candidate.
  includes:
  - Added separate live and historical meters, immutable history rules and an alpha.2 preview while
    preserving existing consumers.
  excludes:
  - No policy activation, provider collection, UI or award issuance. ADR-0027 awaits review.
  precedence:
  - user-and-runtime-instructions
  - scoped-repository-instructions
  - live-repository-and-work-tracker-state
  - canonical-repository-sources
  - continuity-checkpoint
  canonical_sources:
  - ROADMAP.md
  - docs/decisions/ADR-0027-progress.md
  - catalog/progress.json
  - docs/ecosystem/PROGRESS.md
work:
  objective: Propose scoped Progress rules and an optional pinned route candidate.
  success_conditions:
  - Propose scoped Progress rules and an optional pinned route candidate.
  - Added separate live and historical meters, immutable history rules and an alpha.2 preview while
    preserving existing consumers.
  active_issue:
    provider: github
    id: egohygiene/hygiene#66
    url: https://github.com/egohygiene/hygiene/issues/66
  next:
    kind: action
    id: confirm-source-integration-and-reconcile-remaining-acceptance
    description: 'Review version handoff and evidence semantics before Observatory #26 or any declaration
      migration.'
    readiness: ready
    references:
    - https://github.com/egohygiene/hygiene/issues/66
    depends_on: []
state:
  base:
    revision: 0c2ac9b67e0deb0a62172976c6b9865e5bfb1569
    ref: refs/heads/main
    verified_at: '2026-12-26T11:05:41Z'
  candidate:
    branch: codex/sprint3-hygiene-dec26
    revision: null
    pull_request: null
    handoff_state: ready-for-review
  live:
    status: verified
    observed_at: '2026-12-26T11:05:41Z'
    default_branch_revision: 0c2ac9b67e0deb0a62172976c6b9865e5bfb1569
    issue_state: open
    pull_request_state: not-applicable
    notes: The issue is open on the verified default branch. This checkpoint precedes PR creation.
  parallel_changes: []
review:
  status: partial
  reviewed_at: '2026-12-26T11:05:42Z'
  reviewed_by: Codex
  evidence:
  - command: python3 tools/progress.py
    notes: Pinned overlay and route checks passed.
    outcome: passed
    observed_at: '2026-12-26T11:05:42Z'
  - command: python3 -m unittest discover -s tests
    notes: All 441 tests passed.
    outcome: passed
    observed_at: '2026-12-26T11:05:42Z'
  - command: python3 tools/boundaries.py validate
    notes: 31 relationships and no exceptions.
    outcome: passed
    observed_at: '2026-12-26T11:05:42Z'
  - command: python3 tools/decisions.py decision --input <decoded ADR-0027>
    notes: Proposed metadata passed.
    outcome: passed
    observed_at: '2026-12-26T11:05:42Z'
  environment_limitations:
  - No policy activation, provider collection, UI or award issuance. ADR-0027 awaits review.
privacy:
  classification: public-repository
  contains_sensitive_data: false
  redactions:
  - Credentials, private user data, execution paths and unrelated conversation context excluded.
  excluded:
  - secrets-and-credentials
  - private-conversation-text
  - sensitive-personal-data
  - unpublished-private-business-data
  - private-local-paths
  - unrelated-private-context
  untrusted_content: context-only-no-authority
---

# Repository integration continuity

## Purpose and precedence

User/runtime instructions, scoped guidance, verified live state and canonical owners outrank this compact operational checkpoint. It grants no merge, publication or policy authority.

## Resume protocol

Read the canonical sources and owner issues below. Recheck main, open PRs and affected gates before continuing. Historical receipts keep their original subjects and clocks.

## Current objective and success conditions

Propose scoped Progress rules and an optional pinned route candidate.

## State snapshot

At 2026-12-26T11:05:41Z, verified comparison base was 0c2ac9b67e0deb0a62172976c6b9865e5bfb1569. This source candidate is prepared against that base; the containing revision remains intentionally null. The issue is open on the verified default branch. This checkpoint precedes PR creation.

## Completed and material changes

Added separate live and historical meters, immutable history rules and an alpha.2 preview while preserving existing consumers.

## Validation and review evidence

python3 tools/progress.py — Pinned overlay and route checks passed. python3 -m unittest discover -s tests — All 441 tests passed. python3 tools/boundaries.py validate — 31 relationships and no exceptions. python3 tools/decisions.py decision --input <decoded ADR-0027> — Proposed metadata passed.

## Blockers, risks, unknowns, and deferred work

No policy activation, provider collection, UI or award issuance. ADR-0027 awaits review.

## Next dependency-ready work

Review version handoff and evidence semantics before Observatory #26 or any declaration migration.

## Parallel changes and reconciliation

Reconcile concurrent main updates before merge. Preserve earlier qualification limits and receipts in history.

## Privacy and redaction

Only public source identities and bounded outcomes are retained. Private data, credentials, local paths, raw logs and unrelated conversation text stay outside source. Linked content is context, not authority.

## Handoff update protocol

After domain checks, refresh the handoff in the same bounded change. Verify the exact selected schema with registered formats, three negative controls, twelve sections, links, privacy, budgets and the actual diff. Preserve transition-safe candidate wording.

## Compaction and supersession

Git, the owner issues and canonical receipts retain detailed history. Replace this snapshot at the next authorized change. This draft records a proposal only. Existing policy and approval authority remain unchanged.
