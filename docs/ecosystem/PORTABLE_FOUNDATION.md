# Portable consumer and foundation contracts

Status: **proposed v1alpha1, declaration checks available; adoption gated**.
Owner: Hygiene. Decision: [ADR-0025](../decisions/ADR-0025-portable-consumer-foundation.md).
Delivery scope: [Hygiene #42](https://github.com/egohygiene/hygiene/issues/42).

Ego Hygiene is a consumer of reusable platform capabilities. Its GitHub login,
business policy and repository inventory are instance data. Another organization
or a personal account can select the same interfaces without copying source or
making its identity an upstream platform default.

```mermaid
flowchart TD
  P[Producer-owned immutable artifacts] --> D[Distribution compatibility lock]
  C[Consumer-owned profile and private catalog] --> M[Native repository manifests]
  D --> M
  M --> N[Holon / Realm / Aether / Relay / EgoLint]
  N --> S[Consumer-local resolved state and native evidence]
  S --> O[Observatory: permitted observations]
  S --> A[Pace: reviewed convergence proposals]
```

## The three documents

| Canonical contract | Purpose | Schema |
| --- | --- | --- |
| `egohygiene.organization-consumer/v1` | Consumer-owned identity, catalog, exact distribution selection, policies, defaults and repository choices | [consumer](../../schemas/organization-consumer.v1alpha1.schema.json) |
| `egohygiene.foundation-distribution/v1` | Immutable compatibility set of semantic capabilities and producer artifacts | [distribution](../../schemas/foundation-distribution.v1alpha1.schema.json) |
| `egohygiene.organization-resolved-state/v1` | Generated overview representing those exact inputs and referencing native owner state | [resolved state](../../schemas/organization-resolved-state.v1alpha1.schema.json) |

The `egohygiene` contract namespace identifies this contract's publisher; it
does not constrain a consumer login or an artifact's producer. All three schemas
are closed, standalone Draft 2020-12 documents. They introduce a proposed
organization-level exchange boundary, rather than changing existing native
manifest dialects or claiming every producer supports this boundary today.

Document `version`, producer artifact revision, and producer contract version
are independent. A consumer's stable `id` survives a provider login rename or
an Organization/User binding change. Provider kind describes a binding; it
does not establish permissions, integration support or file applicability.
The profile declares its control repository and immutable catalog source.
The actual catalog, business intent and private knowledge remain consumer-owned.

`capabilities[].id` is stable semantic identity. `native_id` in the lock maps
that identity to the producer's actual native key, separately from producer
coordinates. Moving a producer requires a reviewed new lock with provenance;
it does not rename the semantic capability. A proposed mapping is not an
assertion that it is already a registered Holon capability.

## Consumer selections and overlays

`capabilities` declares permitted required, optional and disabled selections.
`capability_defaults` declares the usual enabled set. Each canonical
`repository_selections` entry explicitly includes/excludes optional capabilities.
Its effective declaration is required capabilities plus defaults and includes,
minus excludes. Required distribution or consumer choices cannot be excluded;
disabled or unknown choices cannot be included. State must represent exactly
these repositories and effective choices. This small set check does not infer
repository classes, owner dependency closure or native applicability.

A selected profile must be declared by the producer binding. Overrides use
only lock-declared keys and a finite typed value allowlist; `true` and integer
`1` are distinct. Unknown keys, profiles, policies and exact contract versions
fail closed. Policy selections bind a capability, its advertised native
contract/version and its exact artifact. An organization overlay never waives
a native security floor, required file or generated ownership rule. Owner
validators must still qualify the resulting native manifests.

The source example selects architecture policy, repository baseline, bootstrap,
agent context, environment, automation, lint and identity sources. These are
independent selections. Release, site, publication, infrastructure and knowledge
capabilities use the same owner-bound mechanism only when applicable; they are
not universal prerequisites. Credentials and machine roots are separate runtime
inputs. There is no arbitrary settings map, command execution or secret field.

Exceptions name their capability, accountable owner, rationale, compatibility
effect, status, approval reference and review/expiry clocks. `review_at` is the
last completed review, not a future deadline. A future review, expired exception,
proposed status or blocked compatibility remains gated. Approved status requires
an approval artifact; its authenticity still requires independent review.
An exception cannot bypass required capabilities or native owner rules.

## Artifact and compatibility lock

Each capability records canonical producer, native identity, required/optional
state, artifact kind, exact revision and SHA-256, supported contracts/profiles,
bounded overrides, exact compatibility dependencies, availability, lifecycle,
provenance/checksum/signature/SBOM declarations, replacement, migration and
rollback. A verified assurance declaration requires evidence references.
These declarations do not authenticate their own evidence.

Artifact references allow credential-free HTTPS or `urn:sha256:<digest>` for
offline content-addressed material. URN digests must match the artifact digest.
HTTPS query strings, userinfo, fragments, control characters, machine paths and
known mutable branch references are rejected. The consumer verifies retrieved
payload bytes against SHA-256 through the artifact's owner workflow. A URL or a
declared checksum alone supplies no acquisition or integrity proof.

`source-preview` and `released` are separate distribution lifecycles.
`source-contract` artifacts cannot be relabeled as released. Availability is
independently `available`, `unavailable` or `unknown`; producer lifecycle is
`supported`, `deprecated` or `retired`. No fallback to `main`, guessed compatible
version or silent replacement occurs. Exact declared compatibility is checked,
while actual compatibility and full closure stay with native owner validators.

As observed on December 6, 2026, current public producer contracts can be
represented, but this is not a released complete platform foundation. The
[source receipt](../../fixtures/portable-foundation/producer-source-receipt.json)
binds the example's exact public source bytes and pins. Relay and Identity also
have limited published releases; those older artifact scopes do not imply that
all current source capabilities have been published. Holon's finite unreleased
candidate is likewise not a complete available distribution.

## Generated state, evidence and authority

Profile/lock bindings contain ID, semantic version and digest of canonical JSON:
UTF-8, sorted keys, no whitespace, no ASCII escaping, no NaN/Infinity. Arrays
retain order. This is this contract's digest convention, not a claim to implement
RFC 8785 for arbitrary JSON. Artifacts instead use the hash of actual bytes.

Changing either canonical input makes previous resolved state stale. Each
repository records exact artifact bindings and explicit planned, adopted,
unknown, unavailable or excepted state. Native evidence metadata binds producer,
consumer, repository, capability and both represented input digests. Foreign
consumer evidence or old input bindings are rejected. An `adopted` declaration
requires capability evidence, native manifest/report references and a native
ownership-ledger reference. Hygiene stores references, never a parallel path
ownership ledger or copied owner report. Native tools independently verify the
actual report, manifest and ledger bytes, result semantics and provenance.

The reference check always reports `authority: declarations-only`, artifact
integrity and native conformance `not-verified`, and adoption/publication
authorization false. A consistent declaration is not an execution decision.
`declared-compatible` is possible only without declared gates; `gated` retains
source preview, missing qualification, availability, deprecation and exception
states. Evidence freshness is not guessed from a successful historical check;
input digest drift is stale, and time-sensitive native checks retain their own
owner clocks. Human approval and actual adoption require separate evidence.

## Native compatibility and migration

Existing Holon manifests remain version `1.0.0` with native class, include/exclude,
pins, parameters and `preserve_paths`. Empathy's current foundation is
`empathy/repository-foundation@3.0.0`, with authoring schema `1.2.0`; these version
numbers are not interchangeable. The organization profile is an input envelope,
not an alternate native manifest or a command to reinterpret an old manifest.

1. Validate the profile and selected lock; retain the prior complete pair.
2. Prepare the owner's native manifest in a reviewable consumer change.
3. Resolve and qualify through the native owner, retaining represented inputs,
   compatibility reports and exact generated ownership/recovery state.
4. Reference those immutable outputs from the local overview and review the diff.
5. Execute only with actual available artifacts and the consumer's authority.

Empathy's universal ten-file baseline remains intact, including `.mailmap`,
Dependabot and Copilot instructions. A personal account does not silently
demote those files. Holon's generic engine continues to refuse unmanaged
takeover, including an existing file with identical desired bytes. This contract
does not adopt existing repositories or substitute for Pace's reviewed proposals.

## Upgrade, rollback and offline export

A profile upgrade and a distribution upgrade are separate reviewed changes.
Both rebind all represented digests and requalify affected native selections.
Breaking changes get a new contract version and migration map; unknown versions
fail closed. Keep prior exact inputs, native artifacts, report/ledger references
and recovery receipts. Rollback selects the prior profile/lock pair and invokes
each owner's recovery after checking later edits. It does not erase authored
content, adoption history, expired exceptions or human dispositions. The state
rollback target must retain consumer and distribution identity and differ from
the current pair. Cross-identity migration needs a separate reviewed process.

The offline `export` contains complete profile, lock and local overview, including
their immutable native evidence references. It needs no hosted control plane,
never fetches those references, writes a new mode-0600 file and refuses overwrite.
The consumer separately retains referenced payloads/reports in its approved
content-addressed store for actual owner replay. The export is portable intent
and lock, not a claim that all producer runtime payloads are embedded.

```bash
python3 -I tools/portable_foundation.py validate-fixtures
python3 -I tools/portable_foundation.py validate \
  --profile fixtures/portable-foundation/consumer.egohygiene-source.json \
  --distribution fixtures/portable-foundation/distribution.egohygiene-source.json \
  --state fixtures/portable-foundation/state.egohygiene-source.json \
  --as-of 2026-12-06T12:00:00Z --public-output
```

For `export`, supply the same inputs plus a new consumer-local `--output` path.
Validate it with `validate-export --bundle <path> --as-of <UTC-time>`. Supply an
explicit UTC clock; the tool never reads the wall clock. `--require-released`
rejects source previews or declared gates and still grants no execution authority.
Without that option, exit 0 means declarations are structurally and relationally
valid; inspect readiness/diagnostics. Exit 2 rejects unsafe, stale, incompatible
or inaccessible inputs. Diagnostics contain stable codes without rejected values.

| Diagnostic | Required action |
| --- | --- |
| `PF-UNKNOWN-*`, `PF-UNSUPPORTED-*` | Select a declared compatible capability/profile/policy/override; do not guess |
| `PF-STALE-STATE`, `PF-*-BINDING` | Regenerate represented state from the exact reviewed input pair |
| `PF-INCOMPATIBLE-CONTRACT`, `PF-REQUIRED-EXCLUSION` | Reconcile through the native owner; retain its required floor |
| `PF-UNAVAILABLE`, `PF-UNKNOWN`, `PF-SOURCE-PREVIEW` | Keep acquisition/release gates visible |
| `PF-DEPRECATED`, `PF-RETIRED` | Follow declared replacement, migration and rollback after review |
| `PF-NATIVE-*`, `PF-EXCEPTION-*` | Acquire exact subject-bound owner evidence or reviewed exception |
| `PF-PRIVATE-*`, `PF-URI` | Keep private inputs local and remove unsafe reference forms |

## Consumers and privacy

The committed external-organization and personal fixtures are synthetic and
qualify from a clean checkout with no network. Their fixture artifact's actual
bytes are checked. The public Ego source candidate represents real immutable
producer contracts and planned consumer choices, not actual org-wide adoption.
A private Incompris candidate and offline export are validated outside the
public tree. Its catalog, repository names, private configuration and raw report
remain local; the public qualification states only the non-sensitive result.
The proposed provider binding supports both Organization and User. Three real
consumer shapes remain separate from synthetic fixture proof and actual rollout.

Public projections reject private/internal profile or artifact references.
Default publication is deny. A public allowlist requires explicit selection;
even then, validation does not publish. Free-text rationale is never automatically
safe to publish. Consumers review their own authored material before committing
or sharing it; text-free diagnostics do not sanitize a raw export.

## Ownership and next gates

| Owner | Responsibility retained |
| --- | --- |
| Hygiene | Architecture, proposed envelope schemas and declared compatibility rules |
| Holon | Native manifests, new-repo resolution, guarded materialization and recovery |
| Empathy | Golden baseline composition and real integration proof |
| Realm / Mantle | Environment artifacts/workspaces and shell behavior respectively |
| Aether | Context, skills, agent/document protocols and their projections |
| Relay / EgoLint | Execution/evidence transport and lint semantics respectively |
| Pace / Observatory | Reviewed existing-repo convergence and privacy-safe observations respectively |
| Identity | Reusable identity/assets; consumer retains its identity intent |
| Mindgarden / Filament | Semantic knowledge and reusable infrastructure contracts respectively |
| Consumer | Inventory, policy selection, business facts, private state, credentials, runtime roots and final authority |

This completes the definition/validation seam. Human ratification, actual
complete foundation release, native adapters and multi-repository consumer
rollout remain distinct gates under [#43](https://github.com/egohygiene/hygiene/issues/43)
and the existing producer/adoption work. No merge changes those lifecycle facts.
