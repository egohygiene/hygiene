# Public crawling and source rights review

[Investigation #126](https://github.com/egohygiene/hygiene/issues/126) ·
2026-12-26 · Draft for the publishing and rights owners. No policy activation,
site changes, grant of rights or legal conclusion.

## Decide by act and asset

| Use | Authoritative text and its limit | Evidence and reviewer before use |
| --- | --- | --- |
| Public search discovery | [OpenAI bot documentation](https://developers.openai.com/api/docs/bots) identifies OAI-SearchBot for search. Allowing a crawl cannot guarantee inclusion | Site owner records intended pages, host, current rule, user agent and tested response. Confirm permission for publication independently |
| Training crawl | The same documentation distinguishes GPTBot for potential foundation-model training. Its setting is independent of search | Rights owner records asset-level training permission or reservation and scope. Check each provider separately. A crawler rule cannot rescind prior copies |
| User-directed fetch | ChatGPT-User may visit on user action. Robots rules may not apply. This agent does not decide search eligibility | Application owner verifies authentication, authorization and cache policy at origin. Keep private resources out of public artifacts |
| Text and data mining | [TDMRep final community report](https://www.w3.org/community/reports/tdmrep/CG-FINAL-tdmrep-20240510/) §§5–6 defines reservation 1, no reservation 0 and an optional policy pointer. This [community effort](https://www.w3.org/community/tdmrep/) is not a W3C Recommendation | Rights owner records jurisdiction, asset rights, representation and response. Counsel assesses applicable exceptions, conflict handling and legal effect. Absence of a reservation does not prove a license |
| Asset licensing | [SourceAudio's June 2025 announcement](https://www.sourceaudio.com/blog/2025/06/05/a-new-chapter-in-music-licensing/) describes an opt-in music licensing program. An announcement cannot clear a recording | Verify underlying composition, recording, performers, derivatives, training scope, territory, term, withdrawal and sublicensing with rightsholders. Keep executed agreements private |
| Model certification | [Fairly Trained L requirements](https://www.fairlytrained.org/certifications) cover scoped companies, products or models, diligence and records. Sources require qualifying agreements, suitable open terms, global public domain or ownership. Third-party models and synthetic inputs also matter | Model owner checks certificate scope, version, date and underlying evidence. Certification cannot clear downstream assets or imply that Ego Hygiene is certified |

## Synthetic policy exercise

On `https://example.invalid`, suppose the owner of an invented guide permits
search discovery and wishes to reserve mining of its original illustration.
The example has one host and no other active groups. Test in isolation first.

```text
User-agent: OAI-SearchBot
Allow: /guide/
Disallow: /

User-agent: GPTBot
Disallow: /
```

For the synthetic illustration response at `/guide/diagram.svg`, consider
these headers only if the rights owner chooses the corresponding policy.

```http
TDM-Reservation: 1
TDM-Policy: https://example.invalid/rights/diagram
```

Expect search access to the guide, denial for that search bot elsewhere
and no GPTBot access. Other agents are unspecified. Check explicit groups,
longest path matches, asset responses, redirects, mirrors, CDN variants,
HTML metadata and the origin's `/.well-known/tdmrep.json` together. Resolve
conflicting signals before deployment. Test anonymous denial on a separate
protected fixture even with no crawler rules. Do not put sensitive paths or
license records in a public file.

## Evidence and change control

For each use, bind the immutable source and asset digest, rights owner, permitted
purposes, exact agreement revision, territory, expiry, transformations,
model/data lineage, reviewer, rationale and decision time. Store contracts and
personal details privately. Expose only an approved status and opaque evidence
reference. Unknown ownership, incompatible terms or withdrawn consent blocks
reuse. Preserve prior decisions, quarantine derived copies, invalidate caches
and ask counsel about takedown, retention and previously trained models.

Ask the owner and counsel whether each territory recognizes the proposed
signal, exceptions apply, third-party assets permit reservation, and an opt-in
covers the intended use. Review on changes and before expiry. After a recorded
policy decision, route a separate fixture and rollback proposal through the
owning generator and site owner. [Agent-Ready Web](AGENT_READY_WEB.md) stays
proposed. Coordinate [#95](https://github.com/egohygiene/hygiene/issues/95),
[Relay #16](https://github.com/egohygiene/relay/issues/16) and
[Holon #7](https://github.com/egohygiene/holon/issues/7) without hand-editing
published output or changing those owners' mandates.
