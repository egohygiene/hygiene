# Optional cross-repository requests for comment

[Investigation #127](https://github.com/egohygiene/hygiene/issues/127) ·
2026-12-26 · Discussion aid, pending owner review.

Use an ordinary issue for a bounded fix. Consider a short RFC when a proposal
changes a shared contract, ownership or compatibility across repositories and
needs alternatives discussed before the [ADR process](../decisions/POLICY.md).
Preserve the original issue, owners, acceptance criteria and roadmap references.

[OpenEnv's RFC process](https://github.com/openenv/OpenEnv/blob/049da18e34a924cd2a6c1b5a079c4221a087e2b3/rfcs/README.md)
uses numbered Markdown proposals, PR iteration, a structured design and a
lifecycle from draft through decision and implementation.
[RFC 014](https://github.com/openenv/OpenEnv/blob/049da18e34a924cd2a6c1b5a079c4221a087e2b3/rfcs/014-environment-services.md)
separates discussion and prototype links from its in-review status.
Reuse that separation. Here the issue URL can be the stable identifier.
The decision index already owns authority and supersession. Avoid a second
numbering system or an RFC status that could be mistaken for ADR acceptance.

## Small submission template

```markdown
### Proposal and revision
- Source issue, author, date, affected owners, response window
- Problem, constraints, explicit non-goals and expected benefit
- Proposed change, alternative including no change, compatibility and rollback
- Security, rights, costs, participation concerns and tests
- Questions for each owner and links to evidence or prototype

### Comment and change log
- Revision, reviewer role, concern, response, changed section, unresolved risk

### Disposition
- Owner, date, rationale and dissent
- Withdraw, revise, defer, or forward for proposed ADR
- Decision link and separate implementation issues when available
```

1. Submit on the owning issue, or link a draft PR for longer text. Identify
   affected maintainers, an accessible response period and a moderator.
2. Keep comments on the public thread unless sensitive. Record redacted
   summaries with consent. Preserve competing options and unresolved objections.
3. Append a revision with a diff and responses. Reopen review when scope,
   rights or responsibilities change. Missing responses remain unknown.
4. A human owner records disposition. For a consequential change, link a
   proposed ADR under existing policy, including evidence, exceptions and
   affected owners. Preserve the eventual human decision separately from
   implementation and deployment receipts. Silence and reaction counts confer
   no authority.

## Synthetic walkthrough

| Event | Example record |
| --- | --- |
| Submit v1, day 0 | Fictional consumer asks to generate a worker preview for every repository. Seven-day comment period. Alternative is no generation |
| Comment, day 2 | Simulated consumer objects to private inputs. Simulated execution owner asks who prevents writes. Both concerns remain open |
| Revise v2, day 4 | Limit to one public offline fixture, preserve the consumer manifest and test denied writes. Remove default rollout. Restart the response window |
| Disposition, day 11 | Simulated owner defers pending isolation evidence. Dissent and v1 remain linked. If revived, propose an ADR before changing ownership. No real approval or adoption occurred |

## Participation review still needed

[A2A](https://github.com/a2aproject/A2A/blob/bdd9c9edfaeb11c33714fee059bd73c65ddda4d9/ANTITRUST.md)
points participants to the [LF Projects antitrust policy](https://lfprojects.org/policies/antitrust-policy/)
because A2A is an LF Projects project. That affiliation cannot be inferred for
this organization. Before convening competing firms, coordinating a standard
or discussing market access, ask the maintainer and appropriate legal owner
which participation rules apply. Review the agenda, document attendance and
decisions, avoid prices, margins, customer allocations, future competitive
plans or coordinated exclusions. Stop and object if such discussions arise,
record the objection, leave if they continue and seek counsel. No owner or
counsel review is claimed here.

**Defer [GitVote](https://github.com/cncf/gitvote/blob/cadf4f80b08697148f914fbe2a2312885104950f/README.md).**
It supports votes on issues and PRs through an application and configuration.
Before installation decide who may open, cancel or vote, how eligibility and
recusals are frozen, what quorum and denominator apply to abstentions and ties,
how deadlines, edits, appeals and bot outages work, and how to archive a
verifiable configuration, tally and dissent with minimal permissions. Specify
whether a vote is advisory. No bot result may bypass current ADR authority.
