# Repository Rust Cargo contract

Status: **proposed 1.0.0-alpha.1, observe only**; [ADR-0026](../decisions/ADR-0026-rust-cargo-applicability.md)
has null approval. [Hygiene #133](https://github.com/egohygiene/hygiene/issues/133)
owns this bounded proposal. Source integration does not activate fleet enforcement.

The [policy](../../catalog/repository-rust-cargo-policy.json) and
[declaration schema](../../schemas/repository-rust-cargo.v1.schema.json) describe
repository-owned intent, not Cargo's manifest grammar or a replacement lint report.
Cargo remains the authority for manifest interpretation and resolution. Existing
EgoLint adapters retain validation/report semantics; Realm retains provisioning.
No Cargo parser, dependency resolver, installer or fleet scanner is added here.

## Applicability and canonical files

An owned Rust package/workspace or explicit `language-rust` profile selection
triggers review. An existing owned manifest without a selected profile is a
profile-reconciliation finding. Selecting the profile with a missing manifest is
a missing-declaration finding, not evidence of non-applicability. Fixture-only,
vendored, generated and archived source without an owned Rust build is
`not-applicable` with a reason. Unreviewed scope is `unknown`; inaccessible inputs
or an unsupported owner surface are `blocked`. A `.rs` file alone proves neither
a Cargo project nor a required toolchain. Hygiene itself has no owned Rust
workspace; its synthetic Cargo fixtures do not select the Rust profile.

The root `Cargo.toml` is the default entry. A repository may instead declare one
or more explicit nested workspace roots; retain that layout. Each selected
package/member has its own `Cargo.toml`. Root `[workspace]` membership, exclusions,
default members, resolver and repository-local path dependencies remain authored
intent. A virtual workspace has no `[package]` and declares its resolver explicitly.
Use the selected Cargo version to interpret supported syntax. A workspace shares
one `Cargo.lock` beside its root manifest; do not invent a lock per member.
Separate independent workspaces can have separate locks.

Package `version`, `edition`, `rust-version`, features, dependency requirements,
`publish` and license facts belong to the consuming project. Members may inherit
supported values from `[workspace.package]` and dependencies from
`[workspace.dependencies]`; inheritance is explicit, never filled in by a
scaffolder. No universal package version, edition, MSRV, license or publication
permission is assigned. `rust-version` declares a compatibility floor; a
toolchain channel selects a development compiler. Neither proves the other.
The existing release contract retains package release/version authority.

## Lockfile rule and exceptions

| Workspace kind | Proposed expectation |
| --- | --- |
| Application or executable tool | Track the workspace lock and use locked CI resolution. |
| Mixed application/library | Track one workspace lock; library consumers still resolve their own graph. |
| Library only | Track a lock for repeatable development/CI by default; test newer permitted dependencies separately. |
| Reviewed library-only exception | An explicitly reviewed untracked lock may be declared; record rationale, owner, durable review evidence and review date. It cannot claim locked resolution without an actual selected lock. |

There are **no approved exceptions** in this proposal. A declaration of review
evidence is not authentication of approval. Application/tool/mixed lock omissions
are findings, not this library exception. Do not delete existing locks or broaden
ignore rules during adoption. Cargo generates/updates locks in a separate reviewed
dependency change; checks never rewrite them or retry without `--locked`.

`cargo metadata --format-version 1 --locked` is a small resolution check with a
non-null `resolve` graph. `--no-deps` is useful for inventory but is not locked
resolution evidence. Use `--offline` when the exact cache is prepared, or
`--frozen` when both locked and offline behavior are intended. Missing cache is
unavailable execution, not a stale lock verdict. A genuinely required lock update
is a failed locked check. Preserve the observed error and propose a reviewed
manifest/lock repair; do not infer which dependency change is correct.
Record feature/target selections: default-feature metadata does not qualify all
features, targets, compilation, tests, security or minimum supported Rust.

## Toolchain, CI and environment

A checked-in `rust-toolchain.toml` is warranted when the project needs a particular
compiler, nightly date, components or targets for reproducible work. Prefer an
exact stable release or dated nightly for a reproducibility claim. A library can
choose a documented CI matrix without a file; optional does not mean undeclared
CI behavior. Preserve a valid existing `rust-toolchain` legacy declaration.
Both filenames together produce a precedence-review finding because rustup uses
the legacy filename. Do not silently rewrite either.

Run from the declared workspace and record `rustup show active-toolchain`,
`rustc --version --verbose` and `cargo --version`. rustup's command-line,
environment and directory overrides can supersede the file; CI must disclose
intentional matrix overrides and flag unexplained mismatch. Merely copying a
toolchain file into an image does not prove it was honored. Realm provisions the
required project toolchain or reports it unavailable without rewriting source.
Realm-installed development CLIs keep their own environment artifact pins; their
compiler/build pins do not replace the project's selection. No environment image,
host matrix or hosted run is qualified by the local receipt below.

Do not execute unreviewed Cargo configurations, aliases, credential providers,
wrappers or build scripts to classify applicability. Preserve existing EgoLint
source containment, symlink rejection, source/provenance and scanner floors.
Any separately authorized Cargo resolution runs in an admitted workspace with
explicit configuration/environment and ordinary read-only CI credentials.

## Existing owners and exact handoff

The policy records immutable reviewed source selections and SHA-256 bindings.
They are observations of source, not claims of published owner releases.

| Owner and current surface | Applicable next work |
| --- | --- |
| Empathy `foundation/catalog.json`: existing `language-rust` and repository-owned `rust-manifest` | Extend the existing profile with this exact version/pin after review. Preserve authored manifests and nested layouts; do not add a competing profile. |
| EgoLint `src/cargo_projects.rs`, Cargo Machete and rust-semver | Reuse its bounded selector, member/path/inheritance and exception mechanisms. Add applicability/manifest-lock-toolchain diagnostics to existing native reports after selecting this policy; do not copy selection or scanners into Hygiene. |
| Realm `catalog/capabilities.json` `rust-toolchain`, `profiles/rust.profile.json` | Verify admitted project declarations against available capability/host selections, keep independent CLI pins, and report incompatible/unavailable project compilers. Native project-toolchain proof remains downstream. |
| Relay existing native runtime preparation and CI orchestration | Invoke eligible native checks and preserve exact source/toolchain/lock/command/outcome references. Never define Cargo rules, auto-update locks or convert provider failure to a clean report. |

EgoLint's actual selector at the pinned revision already handles root/nested
projects, virtual members/exclusions, explicit workspace paths, local path
dependencies, inherited version/publish and source drift. It excludes `.cargo`
configuration, bounds source and rejects escapes/symlinks. Its dependency-usage
adapter does **not** run Cargo metadata or builds. Its heuristic findings cannot
prove lock freshness or MSRV. This proposal does not extend that parser in Hygiene.
The remaining declaration/lock/toolchain checks are an owner implementation gap;
no current native `rust-cargo` report or successful execution is invented.

Relay's existing [architecture-validation preparation](https://github.com/egohygiene/relay/blob/936927924b2288b39e9fca9a6c9e9068775e02bb/docs/repository-architecture-validation.md#prepare-the-trusted-runtime)
already separates acquisition from a pinned, frozen/offline EgoLint runtime build
and verifies artifact digests. That selects the validator's build toolchain and
lock, not the consumer project's compiler. Extend existing orchestration only
after compatible native checks exist; no dedicated Rust workflow is assumed.

The compatibility [fixtures](../../fixtures/rust-cargo/cases.json) give precise
expected handoff messages: `CARGO_MANIFEST_MISSING`, `CARGO_LOCK_STALE`,
`CARGO_TOOLCHAIN_MISMATCH` and truthful non-Rust non-applicability. They are
synthetic acceptance examples, not emitted EgoLint results. Schema tests validate
the intent seam and reject unsafe paths, unsupported versions and malformed
exceptions; they do not parse Cargo or authenticate evidence.

The [real workspace receipt](../evidence/2026-12-13-rust-cargo.json) records
EgoLint at `7b4bb57f42c27eefcb9842f46bcba025ecd38a49`, its declared Rust 1.85.1,
and successful **offline locked** metadata resolution: one workspace package,
71 graph nodes. Manifest/lock/toolchain bytes remained unchanged. A disposable synthetic stale-lock
control produced Cargo exit 101 without rewriting source; its preserved diagnostic
suggests an unlocked update, but no unlocked retry was performed. No build,
MSRV test, security scan, release, native new-policy report or hosted CI is claimed.

Consumers opt in only through a reviewed exact policy revision/digest and a
compatible native owner version. Alpha.1 is observe-only. Before required rollout,
obtain separate human disposition and owner qualification. Breaking declaration
meaning requires a new major schema; alpha changes require an explicit version
and reviewed pin upgrade. Rollback restores the prior selection and leaves
project-owned manifests, locks, history and evidence intact.

## Official documentation evidence

Read on 2026-12-13; these upstream URLs are live documentation, not immutable
policy selections. Use documentation appropriate to the selected Cargo/rustup.

- [Cargo.toml vs Cargo.lock](https://doc.rust-lang.org/cargo/guide/cargo-toml-vs-cargo-lock.html): authored requirements versus Cargo-maintained exact graph; check locks in when in doubt, including library development.
- [Cargo workspaces](https://doc.rust-lang.org/cargo/reference/workspaces.html): shared lock, virtual roots, members/excludes, resolver and explicit inheritance.
- [Cargo metadata](https://doc.rust-lang.org/cargo/commands/cargo-metadata.html): format version, dependency graph, `--locked`, `--offline` and `--no-deps` limits.
- [rustup overrides](https://rust-lang.github.io/rustup/overrides.html): override precedence, checked-in toolchain formats/components and legacy-file precedence.
