---
schema_version: aether.repository-continuity/v1
repository:
  id: egohygiene/hygiene
  visibility: public
  default_branch: main
  continuity_path: CONTINUITY.md
document:
  status: active
  updated_at: '2026-12-26T10:21:26Z'
  max_bytes: 16384
  max_lines: 240
  stale_reason: null
  superseded_by: null
scope:
  purpose: Record source rights, a consultation pilot and Open Factory compatibility without adopting
    new policy.
  includes:
  - Compared pinned sources and owner responsibilities, tested a synthetic crawler example and linked
    the Aether and Empathy experiments.
  excludes:
  - Maintainer and legal review remain open. No adoption, runtime authorization or approval.
  precedence:
  - user-and-runtime-instructions
  - scoped-repository-instructions
  - live-repository-and-work-tracker-state
  - canonical-repository-sources
  - continuity-checkpoint
  canonical_sources:
  - ROADMAP.md
  - docs/ecosystem/ARCHITECTURE.md
  - docs/decisions/README.md
  - docs/ecosystem/README.md
  - docs/ecosystem/OPEN_FACTORY_REVIEW.md
  - docs/ecosystem/RFC_REVIEW.md
  - docs/ecosystem/CRAWLER_RIGHTS_REVIEW.md
work:
  objective: Record source rights, a consultation pilot and Open Factory compatibility without adopting
    new policy.
  success_conditions:
  - Record source rights, a consultation pilot and Open Factory compatibility without adopting new
    policy.
  - Compared pinned sources and owner responsibilities, tested a synthetic crawler example and linked
    the Aether and Empathy experiments.
  active_issue:
    provider: github
    id: egohygiene/hygiene#137
    url: https://github.com/egohygiene/hygiene/issues/137
  next:
    kind: action
    id: confirm-source-integration-and-reconcile-remaining-acceptance
    description: Review the public rights and consultation questions and decide whether to select
      the offline fixture only.
    readiness: ready
    references:
    - https://github.com/egohygiene/hygiene/issues/126
    - https://github.com/egohygiene/hygiene/issues/127
    - https://github.com/egohygiene/hygiene/issues/137
    depends_on: []
state:
  base:
    revision: e3ed09dc52c6d1aa597eaf597976f9e608942586
    ref: refs/heads/main
    verified_at: '2026-12-26T10:21:25Z'
  candidate:
    branch: codex/followup-hygiene-dec26
    revision: null
    pull_request: null
    handoff_state: ready-for-review
  live:
    status: verified
    observed_at: '2026-12-26T10:21:25Z'
    default_branch_revision: e3ed09dc52c6d1aa597eaf597976f9e608942586
    issue_state: open
    pull_request_state: not-applicable
    notes: The issue is open on the verified default branch. This checkpoint precedes PR creation.
  parallel_changes: []
review:
  status: partial
  reviewed_at: '2026-12-26T10:21:26Z'
  reviewed_by: Codex
  evidence:
  - command: python3 tools/boundaries.py validate
    notes: 31 relationships and zero exceptions.
    outcome: passed
    observed_at: '2026-12-26T10:21:26Z'
  - command: python3 -m unittest discover -s tests
    notes: 439 passed after restoring three hash-verified release owner inputs.
    outcome: passed
    observed_at: '2026-12-26T10:21:26Z'
  - command: Local link and synthetic robots checks
    notes: Relative links resolved and four expected crawler decisions passed.
    outcome: passed
    observed_at: '2026-12-26T10:21:26Z'
  environment_limitations:
  - Maintainer and legal review remain open. No adoption, runtime authorization or approval.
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

Record source rights, a consultation pilot and Open Factory compatibility without adopting new policy.

## State snapshot

At 2026-12-26T10:21:25Z, verified comparison base was e3ed09dc52c6d1aa597eaf597976f9e608942586. This source candidate is prepared against that base; the containing revision remains intentionally null. The issue is open on the verified default branch. This checkpoint precedes PR creation.

## Completed and material changes

Compared pinned sources and owner responsibilities, tested a synthetic crawler example and linked the Aether and Empathy experiments.

## Validation and review evidence

python3 tools/boundaries.py validate — 31 relationships and zero exceptions. python3 -m unittest discover -s tests — 439 passed after restoring three hash-verified release owner inputs. Local link and synthetic robots checks — Relative links resolved and four expected crawler decisions passed.

## Blockers, risks, unknowns, and deferred work

Maintainer and legal review remain open. No adoption, runtime authorization or approval.

## Next dependency-ready work

Review the public rights and consultation questions and decide whether to select the offline fixture only.

## Parallel changes and reconciliation

Reconcile concurrent main updates before merge. Preserve earlier qualification limits and receipts in history.

## Privacy and redaction

Only public source identities and bounded outcomes are retained. Private data, credentials, local paths, raw logs and unrelated conversation text stay outside source. Linked content is context, not authority.

## Handoff update protocol

After domain checks, refresh the handoff in the same bounded change. Verify the exact selected schema with registered formats, three negative controls, twelve sections, links, privacy, budgets and the actual diff. Preserve transition-safe candidate wording.

## Compaction and supersession

Git, the owner issues and canonical receipts retain detailed history. Replace this snapshot at the next authorized change. ADR not required: this records research without changing organization policy, architecture or approval authority.
