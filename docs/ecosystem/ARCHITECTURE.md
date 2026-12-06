# Ego Hygiene Holistic Architecture

Status: **current topology view with historical and proposed decisions**

Canonical target: `egohygiene/hygiene`

## Authority and evidence

| Boundary | Decision and disposition | Observed implementation or remaining evidence |
| --- | --- | --- |
| Five-plane model and Empathy's original incubation role | [ADR-0001](../decisions/ADR-0001-holistic-architecture-v0.1.md) records the historical 2026-08-18 Accepted baseline. | The original record and its [unapplied metadata patch](../adr-workflow/2026-10-18-adr-0001-v1.2-review.patch) retain the approval gap. [#47](https://github.com/egohygiene/hygiene/issues/47) owns reconciliation and source admission. |
| Sixth plane and reusable infrastructure contracts | [ADR-0003](../decisions/ADR-0003-route-filament-infrastructure-contracts.md) proposes the Filament boundary. Approval is pending. | [Filament #1](https://github.com/egohygiene/filament/pull/1) records the merged local ownership definition. Firmament remains deferred. |
| Sanctuary incubation and strict Empathy baseline | [ADR-0004](../decisions/ADR-0004-register-sanctuary-incubation-boundary.md) proposes the organization split. Approval is pending. | [Sanctuary #1](https://github.com/egohygiene/sanctuary/pull/1) records the local incubation bootstrap. [Empathy #66](https://github.com/egohygiene/empathy/pull/66) records the merged local strict-baseline decision. |
| Organization ADR policy | [ADR-0002 and policy v1.2.0](../decisions/RATIFICATION.md) have recorded maintainer approval. | The [decision index](../decisions/README.md) records individual dispositions. The [publisher runbook](../../publication/README.md) defines separate native source admission and deployment evidence. |

The six-plane view below and its [diagrams](diagrams/README.md) show the current
target topology. Repository implementation and organization approval have
separate evidence. The [historical release manifest](architecture-release.yaml)
records v0.1.

## 1. Intent

Ego Hygiene is a portfolio of independently useful products, tools, platform capabilities, and knowledge systems that work together through versioned artifacts and explicit contracts. It is not a monorepo split across many GitHub repositories, and no repository is a dumping ground for shared code.

The target system optimizes for one person moving very quickly without turning temporary convenience into permanent ambiguity:

- one canonical owner for every capability;
- independent releases and standalone usefulness;
- composition through packages, OCI images, CLIs, and versioned data contracts;
- generated repository context instead of copied architecture;
- local-first operation with optional cloud deployment;
- automation that proposes pull requests and preserves reviewable provenance;
- incubation is allowed, but every staged artifact has an owner, state, and exit condition.

## 2. The six planes

### 2.1 Architecture and control plane

This plane defines the ecosystem, creates and evolves repositories, distributes reusable AI artifacts, reconciles the fleet, and makes maturity visible.

- **hygiene** — canonical ecosystem architecture, repository registry, platform
  policies, cross-repository decisions, public-site surface and declaration
  contracts, adoption and continuity applicability models, and staging ledger.
- **.github** — organization profile, public defaults, funding, default
  community-health files, and the selected organization Intelligence Pages
  publisher consuming the website-owned sealed export. This publication
  boundary does not transfer model or policy ownership.
- **aether** — canonical first-party AI specifications, skills, agents, catalogs, validators, release projections, and the portable repository-continuity protocol.
- **holon** — architecture-driven bootstrapper that creates new organizations and repositories from versioned blueprints.
- **pace** — fleet reconciler for adoption, migrations, and synchronization; it proposes bounded pull requests to existing repositories.
- **observatory** — read-oriented portfolio inventory, maturity tracking, dependency visibility, conformance evidence, and platform telemetry.
- **sanctuary** — bounded incubation workspace for unfinished or ownerless
  public work, with provisional manifests, provenance, lifecycle evidence, and
  reviewed graduation proposals.

The distinction between Holon and Pace is deliberate: **Holon creates; Pace converges**. Observatory reports; it does not silently remediate. Hygiene defines policy; it does not contain the implementations of every policy.

Sanctuary incubates; it does not own a capability after graduation. Its local
lifecycle schema remains provisional until a separate Hygiene decision makes
those semantics organization-wide canonical. Stable repositories must consume
graduated work from its durable owner rather than depend on Sanctuary source.

### 2.2 Developer and runtime platform

This plane makes every repository reproducible on a workstation, in a Dev Container, and in CI.

- **realm** — environment artifact factory: layered OCI images, Dev Container templates/features, Nix flake/modules, workstation profiles, and optional self-hosted service profiles.
- **mantle** — portable shell runtime and developer-tooling framework for Bash, Zsh, Fish, Linux, macOS, and Windows compatibility environments.
- **relay** — reusable GitHub Actions, composite actions, and release/CI workflow orchestration.
- **egolint** — lint policy, profiles, CLI behavior, report normalization, autofix boundaries, and quality evidence.
- **empathy** — strict golden baseline, golden consumer, and integration testbed
  for the complete repository foundation; historical staging is migration
  evidence, not ongoing general incubation.

Realm consumes a released Mantle artifact. Relay invokes Egolint. Empathy proves that the assembled platform works without becoming the canonical source for its components.

### 2.3 Content transformation and publishing plane

This plane turns source media and documents into verified, distributable artifacts.

- **flow** — suite facade and cross-holon orchestration: planning, compatibility, execution state, provenance, recovery, progress, and diagnostics.
- **aniflow** — time-based video decomposition, ordered frame/audio/video processing, reconstruction, temporal validation, and resumable run evidence.
- **optiflow** — safe local inventory, evidence-backed media relationships, immutable optimization plans, and collection normalization.
- **renderflow** — spec-driven transform graphs and publication-ready document, image, and audio derivatives.
- **beacon** — multi-channel release assembly, validation, packaging, publication, and distribution.

Flow wraps the other engines without absorbing them. Aniflow, Optiflow, and Renderflow remain standalone libraries and CLIs and must not depend directly on one another. Flow composes them through stable public library interfaces or versioned CLI/JSON contracts. Beacon may invoke Renderflow or Flow but owns release and distribution policy, not transformation engines.

### 2.4 Knowledge and research plane

This plane captures evidence, builds usable knowledge, preserves source material, and publishes research.

- **mindcap** — capture connectors, verified source archives, canonical ingestion inputs, and provenance.
- **mindgarden** — versioned semantic knowledge model, relationships, query, curation, and second-brain workflows.
- **akashic** — curated public knowledge constellations and focused Awesome lists.
- **athena** — preserved assets, raw references, external resources, and large archival collections.
- **reflector** — research and tooling for reflective synchronization and governable recursive AI-assisted engineering.
- **antidote** — the owner-declared personalized adaptive-audio research program,
  manuscript/publication workspace and local research-instrument contracts;
  experimental implementation is separate from formal study or efficacy claims.
- **civics** — the owner-declared static civic knowledge graph, sourced public
  evidence and ballot decision-support portal; private notes and voting choices
  remain outside public evidence.

Athena is the reservoir; Akashic is an opinionated public collection; Mindcap is acquisition; Mindgarden is the living knowledge system; Reflector is a research product. Raw archives must not become runtime dependencies.

### 2.5 Identity, product, and experience plane

This plane exposes the ecosystem to people.

- **identity** — the `/identity/` product experience, brand systems, design
  tokens, voice, public metadata, and generated creative-asset packages.
- **egohygiene** — the private, local-first Flutter cognition and reflection product.
- **egohygiene.io** — the renamed `website` repository and canonical public
  company website, documentation, playground, shared web packages, and the
  organization Intelligence UI/sealed-export compositor. The selected `.github`
  publisher owns final organization Intelligence hosting and recovery through
  the [explicit hosting contract](ORGANIZATION_INTELLIGENCE_HOSTING.md).
- **store** — provider-neutral storefront and commerce adapter deployed at `egohygiene.io/store`.

Identity publishes versioned brand artifacts that products consume. The website and store retain separate release boundaries even when they share a domain. The Ego Hygiene app is a product, not the platform-control repository.

### 2.6 Infrastructure and deployment plane

This plane publishes reusable infrastructure definitions without taking
ownership of every environment built from them.

- **filament** — reusable infrastructure-as-code modules, stack contracts,
  schemas, provider and engine adapters, examples, tests, and validation
  semantics.

Filament consumers retain deployment intent, credentials, budgets, approvals,
environment-specific topology, and production state. Relay may execute
Filament validation and release workflows, while Realm supplies development
environments and tools; neither owns Filament's infrastructure semantics.

## 3. Foundational document architecture

The earlier “Engineering Universe” diagrams remain useful, but they describe a documentation and reasoning system rather than repository topology. The new architecture preserves that system inside Hygiene as a governance plane:

- **Purpose and identity:** `VISION`, `PURPOSE`, `MANIFESTO`, `PRINCIPLES`, `PILLARS`.
- **Method and system:** `METHODOLOGY`, `FOUNDATIONS`, `SYSTEM`, `ROADMAP`, `ARCHITECTURE`.
- **Meta and AI governance:** `META`, `EPISTEMOLOGY`, `AI_CONSTITUTION`.
- **Domain model:** `ONTOLOGY`, `PERSONAL_MODEL`.
- **Experience:** `DESIGN`, `DESIGN_SYSTEM`.
- **Oversight:** `DECISIONS` and cross-repository ADRs.

Ecosystem-level versions of these documents belong in `hygiene/docs/foundation/`. Product- or repository-specific versions remain local and link back to the canonical ecosystem context. A file with the same name is not automatically the same bounded context.

## 4. Composition and dependency rules

### 4.1 Allowed integration mechanisms

Repositories compose through one or more of these versioned surfaces:

1. OCI images and Dev Container features from GHCR.
2. GitHub Releases and checksummed standalone binaries or bundles.
3. Ecosystem-native packages such as crates, npm packages, Python packages, or Nix inputs.
4. Reusable workflows and actions pinned to immutable references.
5. Versioned JSON schemas and CLI contracts.
6. Pull-request projections generated from a canonical catalog or template.
7. HTTP APIs only where a running service is genuinely required.

### 4.2 Forbidden coupling

- No copying a sibling repository's source tree to “integrate” it.
- No direct dependency between Aniflow, Optiflow, and Renderflow.
- No permanent component source in `empathy` after extraction.
- No unversioned dependency on another repository's default branch in production.
- No circular build dependencies.
- No giant universal base image containing every optional tool.
- No raw Athena archive as a runtime or build dependency.
- No infrastructure secrets, workstation secrets, or private identity data in images or templates.

### 4.3 Contract ownership

Contracts live with the capability that owns their semantics. Flow owns suite
orchestration schemas; Aether owns AI artifact catalogs; Hygiene owns the
repository registry, public-site surface policy and declaration schema, and
conformance model; Identity owns the `/identity/` product contract and brand
package schemas; each product owns its domain contracts. A site repository
owns its truthful declaration and source facts, and its publication repository
retains final route composition, hosting, credentials, deployment, rollback,
and publication authority. A generic “shared contracts” repository is
intentionally avoided.

## 5. Realm artifact architecture

Realm should emit multiple targets from a shared, tested definition rather than treat one Docker image as the whole workstation system.

### 5.1 OCI image family

Recommended initial tags:

- `ghcr.io/egohygiene/realm:base` — minimal supported developer substrate, non-root user, certificates, common transport/archive tools, shell prerequisites, labels, and health metadata.
- `ghcr.io/egohygiene/realm:<profile>` — independently useful toolchain profiles extending `base`, such as `rust`, `python`, `node`, `flutter`, `media`, or `cloud` after the exact list is accepted.
- `ghcr.io/egohygiene/realm:full` — the union intended for the primary all-capabilities workstation and integration tests.
- immutable release and digest tags alongside moving convenience tags.

Every variant must extend the same released base, support the declared architectures, produce an SBOM and provenance attestation, run a profile smoke test, and stay free of credentials and personal state.

### 5.2 Mantle in Realm

Mantle should be installed from a pinned release artifact and configured for the non-root developer user. Realm owns the installation decision and image integration; Mantle owns the shell behavior and portable installer.

Docker's `SHELL` instruction is **not** the correct way to make Mantle the interactive shell. `SHELL` changes the interpreter used by later shell-form Dockerfile instructions (and shell-form command instructions); it does not change the user's login shell. Mantle is currently a framework layered over supported shells, not a replacement POSIX shell executable.

Use a conventional build shell such as:

```dockerfile
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
```

Then install Mantle, select Bash/Zsh/Fish as the actual user shell, and source Mantle through the appropriate login/interactive startup integration. Dev Container settings may select the terminal profile, but the image must also behave correctly without VS Code.

### 5.3 Workstation and runtime outputs

Realm may additionally publish:

- a Nix flake with reusable modules and host profiles;
- Dev Container templates and features;
- native bootstrap manifests for supported hosts;
- optional Compose/service profiles for local self-hosting;
- a machine-readable capability manifest shared by all outputs.

Nix, Dev Containers, and OCI are peer projections of the same capability model. Nix should not be forced to “consume a Docker image” when a native host module is the correct artifact.

### 5.4 Infrastructure definitions and future operation boundary

Reusable multi-cloud and local infrastructure definitions are separate from
the developer environment. Filament owns those versioned modules, stack
contracts, provider adapters, and validation semantics without owning consumer
credentials or state.

The working-name **firmament** remains a separate deferred possibility for
organization-operated infrastructure compositions, networking, clusters,
deployment environments, and operational state. It is not part of the current
26-repository inventory. It must not duplicate Filament modules and should be
created only after Realm and Filament artifact contracts are stable and a
separate decision proves a durable operational need.

## 6. Repository context distribution

Hygiene will publish an architecture release containing:

- `catalog/repositories.yaml` — machine-readable repository registry;
- `catalog/repository-presentation-profile.json` — repository presentation,
  applicability, evidence-state, and badge-claim policy after approval;
- `catalog/repository-release-policy.json` — repository release applicability,
  migration, exception, and ownership policy composed from Aether's immutable
  release declaration contract;
- `catalog/repository-continuity-policy.json` — repository-continuity
  applicability, required-file composition, staged rollout, exception,
  migration, and privacy policy composed from Aether's immutable portable
  contract;
- `catalog/agent-ready-web-profile.json` — proposed human-first and
  machine-readable web publication vocabulary, site classes, discovery and
  representation policy, guarded browser-capability envelope, descriptive
  commerce and advertising boundaries, integrated concern and authority
  invariants, deterministic conformance and evidence policy, maturity,
  compatibility, reference review, extensions, and ownership policy;
- `schemas/agent-ready-web-conformance.v1.schema.json` — proposed site-owned,
  revision-bound whole-profile evidence, diagnostics, level, and negative-
  authority assertion contract;
- `catalog/public-site-surface-registry.json` — proposed stable surface IDs,
  scoped route profiles and bindings, applicability, state, ownership,
  compatibility, dependency, and privacy policy;
- `schemas/public-site-surface-registry.v1.schema.json` and
  `schemas/public-site-surface-declaration.v1.schema.json` — proposed registry
  and repository-owned declaration exchange shapes;
- this ecosystem architecture;
- cross-repository ADRs and contract indexes;
- diagram sources and approved rendered diagrams;
- a staging migration ledger.

Each repository should contain a generated `docs/ecosystem/CONTEXT.md` with:

- the pinned Hygiene architecture release;
- its portfolio, purpose, ownership, and non-responsibilities;
- upstream inputs and published outputs;
- local maturity and immediate migration gate;
- links to canonical diagrams and decisions.

Each active repository has a repository-owned root `AGENTS.md` that preserves
local instructions and contains exactly one managed Aether continuity pointer.
Applicable sessions read and reconcile the repository-owned root
`CONTINUITY.md` before selecting work, then refresh it after validation and
before pull-request presentation. Static instructions do not install an
automatic hook. Pace later opens update PRs when canonical projections or
policy pins change. Repository-local docs may add detail but may not silently
redefine cross-repository ownership.

Repository presentation follows the same control-plane separation. Hygiene
defines the semantic profile; Identity publishes approved visual assets; Holon
composes new repositories; Egolint evaluates conformance; Relay transports
evidence; Pace proposes existing-repository changes; Observatory reports; and
each repository retains its facts and final review.

Repository release conventions follow that separation as well. Aether owns the
release declaration and authoring guidance; Hygiene defines applicability and
migration; Relay owns reusable execution; Egolint owns diagnostics; Pace
proposes adoption; and repositories own their version authority, delivery
adapters, credentials, release decisions, and final publication review.

Repository continuity follows the same separation. Aether owns the portable
schema, template, skill, and managed instruction projection; Hygiene owns
organization applicability and migration; Holon materializes new repositories;
Egolint reports deterministic conformance; Relay executes reusable preflight;
Observatory records privacy-safe metadata; Pace proposes existing-repository
adoption; and each repository owns its current-state wording and review.

Agent-Ready Web publication also preserves control-plane separation. Hygiene
defines the versioned profile, discovery catalog, representation-integrity
rules, guarded capability envelope, descriptive commerce and advertising
policy, deterministic conformance semantics, compatibility, reference review,
and lifecycle. Holon may later scaffold and generate new-site artifacts from an
eligible immutable pin; Relay owns reusable validation and publication
workflows plus privacy-safe evidence transport; Pace owns reviewed adoption
planning, rollout, migration pull requests, and convergence; Store owns every
transaction-domain capability contract; Observatory reports privacy-safe
evidence and aggregate metrics; and each site retains its facts, site class,
credentials, consent interaction, configuration, represented revision, and
final publication authority. Discovery, structured metadata, advertising, and
maturity never grant capability, consent, authorization, or transaction
authority. The proposed profile does not implement downstream responsibilities
or make an adoption, conformance, publication, or enforcement claim.

Public-site surface composition follows the same separation. Hygiene defines
stable IDs, route profiles and bindings, base-path resolution, applicability
and state semantics, schemas, compatibility, dependency rules, and privacy
boundaries; it neither renders nor publishes a site. A declaring repository
owns its facts and evidence, and the named publication repository owns final
composition and deployment. Relay may provide reusable validation, redirects,
rendering, and publication execution without taking publication authority;
Renderflow supplies exact-pinned magazine and presentation transformation
artifacts without owning routes; and Identity retains the `/identity/` product
experience and its versioned brand and asset inputs. Holon may scaffold new
declarations, Observatory may aggregate privacy-safe declaration state, and
Pace may propose reviewed adoption changes. The catalog identity
`egohygiene/egohygiene.io` is the canonical repository identity; `website` is a
declared historical alias. The [public inventory contract](PUBLIC_REPOSITORY_INVENTORY.md)
separates reviewed public identity admission from role declarations, provider
observations, conformance and publication. Existing lifecycle declarations are
not refreshed by inventory discovery; undeclared facts stay unknown.

## 7. Control loops

### Portable consumer composition

The proposed [portable foundation contract](PORTABLE_FOUNDATION.md) separates
consumer-owned organization or personal-account intent from an immutable
producer compatibility lock and a generated local overview. Ego Hygiene is
one consumer instance. Stable semantic capability IDs do not encode provider
coordinates; Incompris and personal consumers retain their own catalogs,
identity, policy selections, private state and final authority. Native Holon,
Empathy, Realm, Aether, Relay and EgoLint contracts remain authoritative for
their own resolution, applicability, generation and validation. Pace proposes
convergence and Observatory observes permitted evidence. Source-preview,
release availability, native qualification and actual adoption remain distinct.
[ADR-0025](../decisions/ADR-0025-portable-consumer-foundation.md) remains proposed;
this new envelope does not change existing owners or approve fleet rollout.

### 7.1 Create and adopt

1. Hygiene defines a versioned repository class and policy.
2. Holon creates a new repository from that class.
3. Aether supplies appropriate agent/skill projections.
4. Realm supplies the development environment.
5. Relay runs CI and Egolint validates quality.
6. Observatory records evidence and maturity.
7. Pace proposes upgrades as the platform evolves.

### 7.2 Capture to publication

1. Mindcap captures and verifies source material.
2. Mindgarden structures and relates knowledge.
3. Akashic curates public knowledge where appropriate.
4. Flow coordinates selected media/document operations.
5. Specialized work runs in Aniflow, Optiflow, or Renderflow.
6. Beacon assembles and distributes releases.
7. Identity supplies brand packages.
8. `egohygiene.io`, Store, and the Ego Hygiene app present experiences.

These are capability flows, not a requirement that every repository imports every predecessor.

## 8. Success criteria

The architecture is operating—not merely documented—when:

- every repository in the reviewed applicable catalog has one explicit owner
  boundary and generated local context, with unknown declarations preserved;
- no production component exists only under `empathy/.staging`;
- Mantle is independently tested across its supported shells/platforms;
- Realm publishes a tested base image, at least one profile, and `full` with SBOM/provenance;
- Empathy consumes released platform artifacts and passes an end-to-end golden-repository test;
- Relay and Egolint replace copied workflow/lint implementations;
- Flow can plan and execute at least one cross-holon pipeline without sibling engine dependencies;
- Observatory can report versions, conformance, and maturity across the fleet;
- selected diagrams are generated from reviewed sources and old visuals are archived with provenance.
