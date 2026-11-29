# M3.2 — Dependencies and authorization gates

Status: approved staged roadmap; technical details subject to contract review.

| Slice | Hard prerequisites | Conditional dependency / stop gate |
|---|---|---|
| A.1 | Human roadmap approval | Review package, authorize docs publication, merge docs PR |
| B | Published planning baseline, explicit B authorization | Verify current Web head and approved token specs |
| C | B | Auth provider configuration/policy; separate contract/security approval if missing |
| D | C | Existing authorized list/lookup and guards |
| E | D | Existing CRUD, models/capabilities and archive rules |
| F | D/E | Intake schema, ownership, limits, stale feedback; draft persistence and create idempotency require separate design |
| G | D/E | Existing studio/lineage contracts; F integration for creation journey as applicable; missing revision/impact/edit contracts gated |
| H | C/D | Existing operation API and tracker; no durable Discovery claim |
| I | B–H applicable approved scope | Confirm browser/visual policy; conditional gaps disclosed |
| J | I and approved required outcomes | Full integration, exact-head CI, review closure, human functional acceptance |
| M3.3A | H baseline and separate authorization | Discovery lifecycle and ownership ADR if necessary |
| M3.3B | A where Discovery included | Event schema and observable measurement |
| M3.3C | B where ETA relies on measurements | Log security/retention; evidence-based estimate |
| M3.3D | Approved scheduling design | Ownership, lease, retry and restart semantics; may require reordering relative to A/B |
| M3.3E | D and approved checkpoint model | Safe effects/replay policy |
| M4+ | Separate domain design and human authorization | Approved source baselines, agent execution isolation, QA/release gates |

H is independently schedulable after D; F/G can overlap only with separate change surfaces and approved interfaces. No shared-tree edit races. The explicit dependency table governs over any illustrative diagram in the earlier conversation.

## Repository ownership and release ordering

| Repository | Responsibility / expected impact |
|---|---|
| MultiAgentSoftwareDelivery | Coordination, ADRs, approved milestones, acceptance and evidence; A.1 docs only |
| masd-web | Angular shell and studios; independent build/deployment; consume versioned APIs |
| masd-contracts | Immutable additive contract publication before affected consumer/service changes |
| masd-project-service | BFF identity, authorized projects, domain persistence, revisions and approvals; operation ownership subject to approved ADR |
| masd-agent-service | Bounded PM/Architect proposal generation; changes only when required; no approval or domain persistence authority |
| masd-llm-gateway | Model routing, provider credentials, availability and limits; no browser keys |
| masd-infrastructure | Compose/integration and independently pinned artifacts; changes only when justified and approved |

For additive features: approved domain/contract design → publish immutable contract → owning service implementation/compatibility tests → Web consumer → real integrated acceptance. Old clients remain compatible; independent builds/deployments retained. No new service assumed. API versions in historical audit are evidence snapshots, not current-head verification. Recheck actual contracts, heads, local changes and standards pins before each authorized slice.

## Approval gates

Planning approval ≠ publication authorization ≠ implementation authorization ≠ merge ≠ functional acceptance ≠ deployment. Every slice requires explicit human authorization. Stop affected work for unresolved contract conflicts, consequential migrations, security/credential/permission changes, new service ownership or deployment. No implicit approval from AI output, run completion or a screenshot. Review comments and required CI must be resolved on exact PR head. Human merge only.
