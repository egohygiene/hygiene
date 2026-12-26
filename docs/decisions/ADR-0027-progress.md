---
schema: egohygiene.architecture-decision/v1
id: ADR-0027
title: Separate durable repository achievements from live progress
status: proposed
date: '2026-12-26'
decision_scope: organization
visibility: public
owners: [egohygiene/hygiene]
issue: https://github.com/egohygiene/hygiene/issues/66
pull_request: null
related: [ADR-0005, ADR-0013]
supersedes: []
superseded_by: []
affected_repositories: [egohygiene/hygiene, egohygiene/observatory, egohygiene/relay]
affected_contracts: [egohygiene.public-site-surface-registry/v1, egohygiene.progress-catalog/v1]
implementation_status: in_progress
evidence: []
exceptions: []
approval: null
---

# ADR-0027: Separate durable repository achievements from live progress

## Context

A new issue changes a backlog immediately. It cannot disprove an earlier
historical delivery. Incomplete inventories can also look deceptively empty.

## Decision

Propose an optional Progress route and versioned catalog with consumer-owned
award events, explicit coverage and independent backlog and campaign scopes.
Preview the new route under a separate version until complete declarations
can migrate together. Preserve existing ADR statuses and ownership.

## Alternatives considered and rejected

Recomputing history from current counts loses prior achievements. A local
browser record cannot establish provenance. Mutating the pinned registry
would silently invalidate complete declarations.

## Consequences and tradeoffs

Consumers must retain reviewed events, including corrections. In return they
can replay awards without publishing private subjects or inventing dates.
Unqualified repositories may have no visible progress.

## Implementation and evidence links

See the [contract and examples](../ecosystem/PROGRESS.md),
[catalog](../../catalog/progress.json) and [boundary tests](../../tests/test_progress.py).
The preview validates a route candidate only. No provider or renderer is enabled.

## Replacement or exit strategy

Retain the prior registry pin and omit the optional projection. Preserve
authorized historical events separately. Migrate incompatible rules explicitly.

## Follow-up work

Review with the three owners before selecting declaration changes, the
Observatory model or Relay rollout. Human disposition remains pending.
