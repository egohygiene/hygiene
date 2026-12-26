# Open Factory Spec compatibility review

[Research #137](https://github.com/egohygiene/hygiene/issues/137) · 2026-12-26

**Adapt a pinned format for a single offline experiment. Defer adoption and
runtime selection.** It can describe worker placement and an evaluation brief.
The proposed interchange cannot replace the authority, evidence or rollback
boundaries in the [architecture](ARCHITECTURE.md), [portable foundation](PORTABLE_FOUNDATION.md)
or [dependency register](DEPENDENCY_BOUNDARIES.md).

## Source and compatibility receipt

- [Discovery](https://www.warp.dev/open-source/open-factory-spec) and
  [upstream README](https://github.com/warpdotdev/open-factory-spec/blob/a2e08ab586c0c962b19a74cec89781c8bd6f88fa/README.md).
  Select `warpdotdev/open-factory-spec` v0.1 revision
  `a2e08ab586c0c962b19a74cec89781c8bd6f88fa`, [MIT, copyright Warp 2026](https://github.com/warpdotdev/open-factory-spec/blob/a2e08ab586c0c962b19a74cec89781c8bd6f88fa/LICENSE).
  Preserve the notice if redistributing substantial portions. No schema
  vendoring, runtime license or model entitlement is implied.
- [SPEC.md](https://github.com/warpdotdev/open-factory-spec/blob/a2e08ab586c0c962b19a74cec89781c8bd6f88fa/SPEC.md)
  Git blob `eb5cb8f31b22eb1214b085b941865fd44fa34b7f`, sections 1–5.
  [Schemas](https://github.com/warpdotdev/open-factory-spec/tree/a2e08ab586c0c962b19a74cec89781c8bd6f88fa/schemas)
  are Draft 2020-12. Pin common definitions and sibling refs together.
  Reject duplicate YAML keys. Core fields are strict and extensions use
  `x-`. Recheck semantics and example hashes together on any update.

| Construct | Existing boundary and possible projection | Gap and owner |
| --- | --- | --- |
| `factory.yaml`, repositories, worker defaults | Consumer profile and resolved state select repos, forge and one of model or harness | Consumer owns local configuration. Holon still materializes inputs and Pace still manages reviewed adoption. No implicit bootstrap, migration or reconciliation |
| `workers/<name>/worker.md`, shared and local `skills/` | Aether resolves catalog roles, instruction modules and skill closure into a generated projection | Exactly one foreman. Local skills shadow shared names. Reject collisions and retain a separate digest manifest. An `x-egohygiene` hint carries no authority |
| Blueprint start, nested stages, ordered edges, gates | Consumer can describe intake, implementation, checks and review | Relay would need deterministic bounds, worker resolution, real process exit checks and authenticated gate responses bound to the exact diff. Natural-language conditions can be misinterpreted |
| Runners, setup and network | Realm owns pinned environment inputs. Linux requires a Docker image, while macOS and Windows declarations differ | No verified launcher. Realm qualifies image digests, setup, resources and host support. Relay verifies effective isolation. Empty network policy denies non-platform egress in the spec, omission can allow it |
| Automations and webhooks | Relay could translate selected events to an explicitly granted workflow | Filter semantics depend on provider. Bind secrets by name only. Authenticate deliveries, reject replays, bound retries and deduplicate. A stage target cannot also override run settings. Disable all triggers for a pilot |
| Governance, model and tool access | Hygiene sets shared boundaries. Consumer retains grants, [ADR authority](../decisions/POLICY.md) and merge control | Model shorthand depends on default harness. Resolve inheritance, effective repositories, credentials and tool grants before execution. Never let null inheritance widen a grant. Secret names and private settings remain consumer-local |
| Scorers and benchmarks | Aether binds one target per suite, task slugs and exact starting refs. An optional judge has a rubric, labels and threshold | EgoLint and repository commands own actual checks. A score cannot authorize a transition. Observatory receives only separately approved aggregate evidence. Consumer owns review and recovery |

Ego Hygiene, Incompris and a personal consumer could each pin the same public
Aether release while selecting separate local factories, worker subsets,
repository lists, runners and credentials. No cross-consumer trigger, shared
secret store, implicit profile import or central private manifest is needed.

## What was verified

| Candidate | Evidence | Unverified or unsupported |
| --- | --- | --- |
| Warp Factories | Upstream README identifies a cloud implementation with running, visualization, scoring and benchmarks | No account test. Provider entitlement, code-host access, runner images, model catalog, secret handling, gate audit, retention and cost need owner review |
| Local YAML and JSON Schema tooling | Checked the paired examples below against worker, factory, benchmark suite and benchmark task schemas with pinned local references. Unknown keys failed | It cannot launch work. A fabricated worker name passed isolated schema validation and failed the separate tree check |
| Current consumer commands | Empathy ran catalog, workspace and EgoLint contract checks against both historical revisions. The existing EditorConfig rehearsal reported six formatting differences | No demonstrated OFS parser in Relay or Realm. Local commands, CI and act cannot establish native factory scheduling, judge execution or approval support |
| Custom runtime | Upstream allows independent implementations | Would require worker assembly, inheritance, credential boundaries, durable execution, interruption recovery and gate evidence. Reject building an engine for this experiment |

Compare the [Aether projection](https://github.com/egohygiene/aether/pull/147)
([#146](https://github.com/egohygiene/aether/issues/146)) and
[Empathy experiment](https://github.com/egohygiene/empathy/pull/174)
([#167](https://github.com/egohygiene/empathy/issues/167)). Manual cross-file
checks covered the one foreman, required repo, stage assignments, reachable
end and task list. These checks are scoped to this fixture. No complete
semantic validator, compatible runtime or approval is established.

## Smallest next decision

Estimate one engineer-day for Aether to render one reproducible offline worker
and Empathy to bind its public fixture. Allow another half to one day for
Realm and Relay to assess isolated command execution and denial controls.
These are planning estimates excluding runtime procurement and model trials.

First check two byte-identical renders, then mutate a worker reference, a path,
an exit code and a gate digest. Require rejection of each mutation and
reproducible artifact hashes. Stop for unsupported isolation, unverifiable
provenance, credentials, network, costs or missing review authority. On
interruption preserve redacted hashes and logs, discard the checkout and
require fresh review. Do not auto-resume or publish.

Only after separate authorization compare one 20-minute historical task per
arm with frozen inputs, identical privileges and independent command evidence.
Require no scope violations, all hard checks and no extra reviewer corrections.
A single comparison cannot justify fleet adoption. A consequential proposal
requires a proposed ADR under [existing policy](../decisions/README.md),
owner review and explicit human disposition. This review changes no contract.
