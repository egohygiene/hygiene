# Repository progress and achievement evidence

[Hygiene #66](https://github.com/egohygiene/hygiene/issues/66) · proposed
[ADR-0027](../decisions/ADR-0027-progress.md) · [starter rules](../../catalog/progress.json)

## Route and version handoff

Run `python3 tools/progress.py` to validate the candidate, or add `--preview`
to print it. No files are changed. [Public-site surfaces](PUBLIC_SITE_SURFACES.md)
requires complete declarations. Adding an optional ID breaks that set.

| Input | Exact selection |
| --- | --- |
| Current registry | v1 shape, 1.0.0-alpha.1, 36 IDs at [0c2ac9b6](https://github.com/egohygiene/hygiene/tree/0c2ac9b67e0deb0a62172976c6b9865e5bfb1569). The overlay binds its exact SHA-256 |
| Proposed registry | v1 shape, 1.0.0-alpha.2, 37 IDs including `progress`. Alpha.1 readers must reject this preview |
| Rules | `egohygiene.progress-catalog/v1` 1.0.0-alpha.1, an independent version axis |
| Input facts | `egohygiene.repository-intelligence/v1` 1.0.0-alpha.2 with [explicit coverage](REPOSITORY_INTELLIGENCE_COVERAGE.md). Alpha.1 coverage is unknown |

Repository sites depend on Intelligence and use `/intelligence/progress/`.
Redirect `/progress/` to that canonical route within the site mount. Organization
sites may independently select `/progress/` with the reverse alias. Never select
both profiles for one mount. Preserve query and fragment on redirect, reject
collisions, and serve no alias if the surface is absent. Registration implies
neither publication nor a required organization UI.

The candidate is intentionally isolated. Before use, pin registry, catalog,
validator and examples to the same reviewed revision. Migrate declaration
schema, validator and complete fixtures together with explicit applicability.
Do not send the expanded set to existing alpha.1 or organization-hosting readers.
Unknown versions, missing rules and stale pins block award computation.

## What the three meters mean

| Meter | Numerator / denominator | Change over time |
| --- | --- | --- |
| Achievement collection | Distinct valid earned rule identities / applicable rule identities at this catalog pin | New work does not undo earned history. Show unavailable rules explicitly. Unknown applicability or a zero denominator yields no percentage |
| Current backlog | Currently completed eligible leaves / all eligible leaves in the current repository inventory | Show open count separately including open parents. Reopening changes live counts. Zero eligible leaves means no ratio |
| Named campaign | Verified delivered members / fixed nonempty set of unique leaf IDs pinned when the campaign starts | Changes in scope require a new version. Missing or transferred members stay unresolved. Unrelated new work cannot grow the denominator |

Count one repository-scoped, immutable forge issue ID once. Do not use issue
numbers, titles or URLs as identities. Exclude PRs, duplicate, cancelled and
not-planned dispositions from delivery. Open work stays open. An eligible
completion requires a completed closure reason with event ID and source.
If a parent has children, count eligible leaves once across all paths. Unknown
lineage or cycles block totals. Preserve transfers as linked historical events,
never a second delivery. A reopened leaf loses its current completion, while a
valid prior award survives. Reclosing that same ID cannot increment lifetime
delivery count twice.

## Earning rules

The catalog defines thresholds and evidence domains. First Win and Ten
Deliveries count distinct verified lifetime deliveries. Milestone Hunter needs
a named, applicable, nonempty milestone in the canonical roadmap with completion
and evidence for every required step. Clean Slate requires a nonempty repository
with verified delivery, complete authorized current inventory and **no** open
issue of any kind. Never infer it from a filtered query or a closed milestone.
Repository additions use `owner/repository:rule-id`, an immutable version,
requirement, evidence and target. Reject collisions. No extension can redefine
a starter award.

For a new award require the relevant domain's `observed`, `complete`,
`current` coverage, observation time and represented revision. A truthful
`observed_empty` can display zero records but cannot unlock a rule. Uncollected,
partial, denied, stale or missing evidence yields unavailable. Current zero
progress on applicable nonempty evidence is locked. Positive unmet progress
is in progress. Verified history may still show earned with a separate warning
about current coverage. Exclude private subjects before calculating counts.

## Durable history and replay

The consumer owns an append-only reviewed event history independent of
generated pages and browser caches. Key an award by immutable repository ID,
scope ID/version, rule ID/version and threshold. Each event also has a stable
event ID, action (earn, correct or revoke), prior event reference when amending,
observation time, nullable actual unlock time, source event IDs and public
evidence links, represented revision and catalog digest. Store only authorized
evidence. Withdrawal of display rights takes precedence over historical display.

Replay in recorded sequence, ignoring identical repeated events. Quarantine
conflicting IDs, missing predecessors or forks. Never infer an actual unlock
time from observation or rendering. Backfill an earlier verified event by an
explicit correction with reason, evidence and reviewer. Preserve the original
first-observed time. Revocation invalidates that award without erasing its audit
trail. A later rule version does not silently re-award or rewrite history.

| Example | Expected result |
| --- | --- |
| Parent A completed, child B completed twice, C a duplicate, D a merged PR | One distinct delivery. First Win is earned once |
| Current inventory contains only that completed B | Clean Slate can be earned. Live completion 1/1 |
| B reopens and new E opens | Prior awards persist. Current completion 0/2. A campaign frozen to B is 0/1 |
| No rows on a denied page, stale snapshot or truncated response | Unavailable. No new awards |
| Complete empty repository | Zero open records, no backlog percentage or Clean Slate |
| Correction shows B was a duplicate | Append linked revocations for unsupported awards. Recalculate affected counters |

[Observatory #26](https://github.com/egohygiene/observatory/issues/26) owns
the reviewed read model. [Relay #131](https://github.com/egohygiene/relay/issues/131)
and [#132](https://github.com/egohygiene/relay/issues/132) own rendering and
collection respectively. All remain subject to the parent
[Progress proposal](https://github.com/egohygiene/relay/issues/130).
