# M3.2 — Dependencies and authorization gates

Status: APPROVED PLAN — C.1 PARALLEL IMPLEMENTATION AUTHORIZED ONLY (v1.1). [Approval record](M3_2_ROADMAP_V1_1_HANDOFF.md); technical details remain subject to contract review.

| Slice | Hard prerequisites | Conditional dependency / stop gate |
|---|---|---|
| A.1 | Human roadmap approval | Review package, authorize docs publication, merge docs PR |
| B | Published planning baseline, explicit B authorization | Verify current Web head and approved token specs |
| B.1 | Preserve B; current-head source/CI identity and bounded foundation gate | ENV-AUTH-01, approved representative primitive comparisons, actual manual zoom/AT, final-image integration, independent review and human acceptance; merge separate |
| C.1 | Parallel implementation explicitly authorized by the [narrow amendment](M3_2C_1_SEQUENCING_HANDOFF.md) | Acceptance/merge retain foundation disposition and all required gates; expanded hosted auth journeys explicitly authorized; contracts 0.12.0 → BFF → Web; infrastructure proposal review only; live/provider/enrollment/acceptance gates remain open |
| C.2 | C.1 accepted | WF-004 expanded protected shell, preserve existing studios |
| C.3 | C.2 accepted | WF-006 collapsed parity |
| C.4 | C.1/C.2 accepted | WF-012 recovery; earlier increments already preserve session security |
| C.5 | C.2/C.3 accepted | WF-013 responsive shell; I retains primary issue closure |
| C.6 | C.2 accepted | WF-014 truthful future view; additive routes only after review |
| D.1 | C accepted | WF-002 global Home/list and guards |
| D.2 | D.1 accepted | WF-011 successful empty workspace and project-dependent route guidance |
| D.3 | D.1 accepted | WF-008 guarded switch, URL priority and race fencing |
| E | D | Existing CRUD, models/capabilities and archive rules |
| F | D/E | Intake schema, ownership, limits, stale feedback; draft persistence and create idempotency require separate design |
| G | D/E | Existing studio/lineage contracts; F integration for creation journey as applicable; missing revision/impact/edit contracts gated |
| H.1 | C/D accepted | WF-007A drawer; existing operation API/tracker, no durable Discovery claim |
| H.2 | H.1 accepted | WF-007B bounded project history; no fake queue/progress/ETA/logs |
| I | B–H applicable approved scope | Confirm browser/visual policy; conditional gaps disclosed |
| J | I and approved required outcomes | Full integration, exact-head CI, review closure, human functional acceptance |
| M3.3A | H baseline and separate authorization | Discovery lifecycle and ownership ADR if necessary |
| M3.3B | A where Discovery included | Event schema and observable measurement |
| M3.3C | B where ETA relies on measurements | Log security/retention; evidence-based estimate |
| M3.3D | Approved scheduling design | Ownership, lease, retry and restart semantics; may require reordering relative to A/B |
| M3.3E | D and approved checkpoint model | Safe effects/replay policy |
| M4+ | Separate domain design and human authorization | Approved source baselines, agent execution isolation, QA/release gates |

C and D mean the accepted owning group, including applicable sub-increments. Every increment requires separate review/acceptance. This is a dependency graph, not a blanket serial chain: C.4/C.5/C.6 and D.2/D.3 follow their listed prerequisites. H is independently schedulable after D; F/G can overlap only with separate change surfaces and approved interfaces. No shared-tree edit races. The explicit dependency table governs over any illustrative diagram in the earlier conversation.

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

## ENV-AUTH-01 — outside the 21 design issues

Owner: environment/infrastructure; auth-owner review required. See [read-only diagnosis and recovery boundaries](M3_2_IMPLEMENTATION_ROADMAP.md#env-auth-01--environment-prerequisite). Existing bind_subject refuses a different subject for the same tenant/user. Keycloak tmpfs recreation with retained PostgreSQL bindings supports a likely cause; runtime subject comparison and running backend-image provenance remain unproven.

Read-only diagnosis compares redacted issuer/realm, tenant/account and provider subject with retained binding and verifies image/config source. Prefer trusted restoration of compatible original identities. Any alternate recovery needs an explicit owner-approved plan covering affected identities/data, backup, rollback and permissions. No automatic rebind, binding deletion, auth weakening, password-mode substitution or database/volume reset. Fresh data cannot replace retained-user acceptance. No recovery is authorized or executed here.

After separately approved recovery, verify sign-in/logout, restart stability, foreign/recreated identity rejection and role/tenant isolation; rerun all original 15 scenarios on the final frontend image, recording immutable image IDs and source provenance. Healthy containers are not acceptance. ENV-AUTH-01 blocks foundation integration acceptance, not this documentation publication.


## M3.2F intake implementation candidate

Authorized F needs additive stateless contracts: Project Service 0.13.0 `/api/v1/project-proposals`, Agent Service 0.5.0 `/api/v1/pm/project-proposal`. Project Service owns human/tenant/session/CSRF authorization, eligibility and consent; Agent owns bounded proposals. Gateway/credential ownership unchanged. Existing operation records require project/studio sessions and do not apply before Create; synchronous failure/interruption has no durable recovery claim.

Intake/revision returns ProjectInput-compatible context only. Browser explicitly reviews/applies suggestions, then explicitly invokes existing Create. No domain persistence, approval, execution or provisioning by intake. In-view drafts are isolated/ephemeral; separately designed durable drafts and Create idempotency remain conditional.

Release order: immutable additive Contracts review/publication, independently pinned Agent/Project Service releases, then Web. Companion draft links are in Web M3_2F_HANDOFF. No new service/scope expansion/reassignment: all 21 allocations and 15 approved asset owners unchanged. Evidence is not acceptance, merge or deployment authorization. Actual-service acceptance stays on Web's consolidated checklist.

Companion drafts: [Contracts #14](https://github.com/swapnilpuri/masd-contracts/pull/14), [Agent #4](https://github.com/swapnilpuri/masd-agent-service/pull/4), [Project Service #15](https://github.com/swapnilpuri/masd-project-service/pull/15). Web M3_2F_HANDOFF owns the consolidated acceptance checklist.
