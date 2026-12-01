# M3.2 — Approved visible product delivery roadmap

Version 1.1 | APPROVED PLAN — C.1 PARALLEL IMPLEMENTATION AUTHORIZED ONLY

Approved in the supplied conversation, exact timestamp not recorded. The later human approval covers revised sequencing, bounded foundation gate, baseline strategy and preserved allocations; it supersedes the proposal labels in the [unchanged source](reference/MASD_M3_2_Visible_Product_Roadmap_Revision.md). See the [approval and publication handoff](M3_2_ROADMAP_V1_1_HANDOFF.md), [acceptance matrix](M3_2_ACCEPTANCE_MATRIX.md), [dependencies](M3_2_DEPENDENCIES.md) and [primary issue register](../04-ui-ux/UI-01/DESIGN_ISSUE_REGISTER.md).

## Authority and boundaries

This is current sequencing authority over v1.0 and historical proposed plans. It authorizes documentation publication only. Merged B is not functionally accepted; preserve its useful B.1 corrections and evidence. C.1 may start in parallel with remaining B.1 work under the narrow [sequencing amendment](M3_2C_1_SEQUENCING_HANDOFF.md); all foundation acceptance and merge gates remain. Every increment has independent review and human acceptance; merge is a separate human action. No issue closes through this publication. Original technical, functional, approval, lineage, model-consent and security requirements remain in force, including conditional contracts and deferred M3.3/M4+ scope. Written reconciliation governs illustrative unsupported controls; preserve approved PNG bytes.

## Minimum remaining foundation gate

| Requirement | Minimum completion before B/B.1 acceptance |
|---|---|
| Source/CI | Confirm current head and implementation-source relationship; exact-head required checks/build/security/governance green; investigate real failures |
| Shared primitives | Preserve button states/names, dialog native keyboard/focus/inertness/cleanup, statuses/live regions and theme/storage tests; approve representative primitive screenshot identities and execute matching comparisons |
| Accessibility | Actual native 200%/400% zoom and screen-reader checks for shared controls, announcements, focus return and reflow; retain forced-colors/reduced-motion checks; new-page manual checks belong to each page |
| Integration | Owner-approved compatible identity recovery; all original 15 scenarios passing on final corrective frontend image; diagnose post-login failures separately |
| Browser policy | Explicit human support matrix; recommend blocking Chromium and Firefox/WebKit smoke where supported; never silently narrow existing requirements |
| Review | Independent review covering inherited B foundation and B.1 corrections; all actionable comments addressed and applicable threads resolved; explicit human-approved substitute if configured reviewer unavailable |
| Human gate | Reconcile DS-01–12 with actual evidence, independent Web UI review and explicit acceptance; merge remains a separate human action |

DS-01/02/03/08/11 have reported technical evidence. DS-04/05/06/09 still need scoped primitive/manual/baseline checks, DS-07 needs real integration, DS-10 needs exact-head confirmation and independent review, DS-12 needs acceptance. Preserve every criterion and historical result. No blanket waiver or premature PASS.

Do not require permanent old-form/login/shell image approval. Retain those candidates as historical diagnostic evidence and keep existing application smoke, geometry, security and semantic regression tests. Preserve any already approved unrelated baselines until reviewed successor coverage exists. Compact primitive baseline set covers button variants/states, statuses, modal/focus and light/dark/critical reflow. This baseline strategy is approved; candidate identities, environments and unexecuted checks still require explicit evidence and decisions.

Reuse valid unchanged-source/environment evidence. Focused checks during development; full affected-repository gates at completion. Repeat broad checks for code/config/environment changes, failures or new concerns, not repeated status polling. Do not repeatedly retry unchanged identity failures. The C.1 sequencing amendment permits only that increment to start before B/B.1 acceptance; later increments retain their prerequisites.

## ENV-AUTH-01 — environment prerequisite

Project Service source at 4748b157c766b788f38cd17f7a42cd1a60dddd06 confirms bind_subject keys on tenant_id/human_id and refuses a different provider subject with identity_conflict. This prevents recreated usernames inheriting another account's data and must remain enforced.

Infrastructure README at 9d93152c02927afecc7c556744b8ee984c81a915 documents Keycloak development database tmpfs and realm recreation on restart. Its imported users have no pinned user IDs. The failed integration report records retained PostgreSQL bindings and this callback conflict. These facts support recreated provider identities as the likely cause, not a CSS/dialog defect. Actual subject-to-binding comparison was not performed here; exact causality and running backend-image source provenance remain unproven.

Record planning prerequisite ENV-AUTH-01, owned by environment/infrastructure owner with auth owner review; it is separate from the 21 design issues. Compare issuer/realm, tenant, account and provider subject to retained binding using redacted diagnostics and verify image/config provenance. Prefer restoring compatible original provider identities from trusted retained state. If unavailable, present a concrete isolated recovery plan specifying affected data/identities, backup, rollback and permissions for explicit approval. A fresh stack may be considered with approval, but cannot silently replace retained-user-data acceptance.

No automatic subject rebind, binding deletion, database/volume reset, auth bypass or password-mode switch. No recovery executed. Durable development identity persistence or stable test identities require separate infrastructure review/authorization.

After recovery verify sign-in/logout, restart stability, foreign/recreated identity rejection, role/tenant isolation, then run original 15 tests against final frontend image. Record PASS/FAIL/BLOCKED, immutable image IDs and source provenance. Healthy containers/builds are not integration success.

## Delivery slices and complete wireframe ownership

UI-01 v0.4 is the package authority, with mixed manifest asset revisions: 001/003 v0.5; 002/004/005/006/007A/007B v0.4; 008–014 v0.3 retained references. Use exact approved-visual files/hashes and written reconciliation. Preserve approved PNG bytes. Fourteen numbered wireframes contain fifteen assets because WF-007 has A/B variants.

| Milestone | Owning visible deliverable | Acceptance boundary / dependency |
|---|---|---|
| B.1 | Bounded foundation closure | Gates above; no redesigned page claimed |
| C.1 | WF-001 Login v0.5 | Parallel implementation explicitly authorized; acceptance/merge depend on foundation disposition; hosted Google/Microsoft and email/password choices, registration/verification and recovery per the expanded C.1 checkpoint; PARTIAL until live acceptance |
| C.2 | WF-004 expanded shell v0.4 | C.1; protected routes/aliases, hierarchy/header, project context; no unsupported bell/search; preserve existing studio functionality |
| C.3 | WF-006 collapsed shell v0.4 | C.2; parity of destinations, accessible names, permissions and Future qualification; collapse changes presentation only |
| C.4 | WF-012 session recovery v0.3 | C.1/C.2; private-content masking, safe return, identity-change clearing, no automatic replay; preserve existing security in earlier increments too |
| C.5 | WF-013 responsive shell v0.3 | C.2/C.3; tablet/mobile navigation, focus/inert/scroll cleanup, critical actions; I retains issue closure |
| C.6 | WF-014 future module v0.3 | C.2; truthful nonexecuting view and authorized back links; additive routes only if reviewed |
| D.1 | WF-002 Home/Projects v0.4 | C accepted; global authorized pagination, loaded-result filtering and distinct loading/error/empty |
| D.2 | WF-011 first-time workspace v0.3 | D.1; successful zero-project response only; guidance for every project-dependent route |
| D.3 | WF-008 project switcher v0.3 | D.1; guarded atomic switch, URL priority, A→B→A race fencing and no reused child IDs |
| E | WF-009 profile/settings v0.3; backed project details/edit/archive and manual create support | D; read-only identity, model consent, truthful capabilities; preserve existing controls |
| F | WF-003 create-project v0.5 complete AI-assisted experience | D/E plus reviewed intake contracts; editable structured proposal, feedback/diff, explicit apply/Create, real limits; persistence conditional |
| G | WF-005 conversational project workspace v0.4 | D/E plus reviewed gaps; rich answers, existing studios, lineage/revisions/exact approvals; F integration as applicable |
| H.1 | WF-007A operations drawer v0.4 | C/D; followed authorized jobs across projects, genuine states/cancel/retry/recovery |
| H.2 | WF-007B operations dashboard v0.4 | H.1; explicitly project-scoped bounded history; no fake queue/progress/ETA/logs |
| I | WF-010 dark mode v0.3; final cross-page responsive/accessibility parity | B–H; every earlier page already supplies applicable dark/responsive/accessibility evidence |
| J | Integrated product acceptance | I and approved core outcomes; independent builds/API compatibility, actual service smoke, CI/review and human approval |

All prefixes above mean M3.2. C.1 must visibly implement approved login layout/content hierarchy while showing only functioning configured authentication choices. The human explicitly expanded C.1 to Google/Microsoft, hosted email/password, registration/email verification and expiring one-time password recovery. See the [single checkpoint](M3_2C_1_SEQUENCING_HANDOFF.md#expanded-authentication-checkpoint). Activation depends on reviewed provider/email/enrollment configuration; UI01-001-01 remains open and C.1 PARTIAL until all flows and mandatory acceptance pass.

Each increment has a separate acceptance checkpoint. Shell screenshots clearly label unchanged child-page content until D–H replace it. E manual CRUD alone cannot claim complete WF-003; F owns AI-assisted acceptance. G must deliver the conversational workspace, not only repaint the old dashboard. H can follow D independently if shared-shell edits are coordinated. F/G may be further split later without waiving contracts/acceptance.

## Existing vs new

| Domain | Audited reusable baseline (historical, revalidate current heads) | Enhancement / gate |
|---|---|---|
| Authentication | OIDC BFF, configured dev sign-in, session/CSRF | Google/Microsoft/password mode policy and integration; org SSO deferred |
| Projects | Authorized CRUD/archive, list and lookup | Guard-safe picker, global Home; structured AI intake and draft recovery conditional |
| AI | Gateway routing for OpenAI, Anthropic, Gemini, Ollama, compatible providers; configured limits | Better visibility and explicit preferences; no implied live credentials |
| Discovery | Conversation history, streaming, profiles, rich Markdown, sources, promotion | AI-first entry; no durable disconnect promise; unassigned conversation ownership separate |
| Requirements / Architecture | Typed artifacts, revisions, comparisons, lineage, traceability, human approvals | Reorganize access; missing editing/feedback/impact functions need reviewed contracts |
| Operations | Persisted Requirements/Architecture records; polling, cancel, retry | Unified observer; restart currently interrupted failure, not automatic resume |

## Deferred roadmap (not authorized)

| Milestone | Scope | Gate |
|---|---|---|
| M3.3A | Durable Discovery execution and authorized reattachment | Lifecycle, partial-output, disconnect/restart and idempotency design |
| M3.3B | Measured progress and versioned stage events | Event semantics and actual server measurements |
| M3.3C | Sanitized logs and evidence-based ETA | Authorization, retention, redaction, uncertainty |
| M3.3D | Durable queue and scheduling | Ownership ADR, leases, restart, bounded concurrency, duplicate prevention |
| M3.3E | Safe checkpoints and pause/resume | Safe points, cancellation races, no duplicate effects |
| M4+ | Future agents and downstream execution | Separately governed UX, typed plans, code/QA/release domains and authorization |

M3.3 numbering is a planning allocation, not a commitment to a new service or automatic implementation sequence; validate dependencies before each slice. Global search/inbox, account editing, speculative metrics, organization SSO, all-account enumeration and unassigned draft attachment remain outside core unless explicitly scoped. Future navigation is nonexecuting; existing per-studio approvals remain available. No invented metrics, ETAs, logs or agent execution.

## Architecture and governance

Preserve independently deployable Angular and existing microservices/repositories. Project Service owns domain persistence, BFF auth and approvals; Agent proposals remain stateless/bounded; Gateway alone owns provider credentials. Preserve versioned OpenAPI, independent CI/deployment, AIEngineeringStandards, AGENTS, operating model, quality gates and PR policy. No service-per-screen, framework replacement, hidden auth/API redesign or automatic deployment/migration. Missing functionality requires reviewed contracts and separate authorization in its owning service.

## Delivery policy

Follow the [operating model](../AI_DEVELOPMENT_OPERATING_MODEL.md), [quality gates](../governance/QUALITY_GATES.md), root AGENTS.md and [PR review policy](../PR_REVIEW.md). Use one cohesive task per separately authorized increment; targeted checks during development and mandatory affected-repository checks at completion. Reuse valid unchanged-source/environment evidence, never waive mandatory checks. All actionable PR comments must be addressed and applicable threads resolved on the exact final head. Reviewer unavailability is BLOCKED; substitution requires explicit human approval. No implementation prompt is included.

The [acceptance matrix](M3_2_ACCEPTANCE_MATRIX.md#page-and-variant-evidence-contract) governs each page's actual product captures, comparison, metadata and baseline decision. The asset ownership reconciliation below binds delivery owners to all 15 exact manifest identities; images remain design references, not regression baselines.

## Approved asset ownership reconciliation

UI-01 v0.4 is the package authority; mixed asset revisions are intentional. The [manifest](../04-ui-ux/UI-01/WIREFRAME_REVISION_MANIFEST.md) retains source provenance, dimensions and historical labels. Each owner must use the exact approved-visual path and SHA-256 below and written reconciliation. WF-007 has A/B assets, yielding 15 assets across 14 numbered wireframes.

| Asset | Owning increment | Exact approved-visual path | SHA-256 |
|---|---|---|---|
| WF-001 v0.5 | M3.2C.1 | `docs/04-ui-ux/wireframes/UI-01/approved-visual/WF-001-login-v0.5.png` | `e20047c6e0d5a9603619deb825613df36c9bd43c91a3153308282bfcbf36221e` |
| WF-002 v0.4 | M3.2D.1 | `docs/04-ui-ux/wireframes/UI-01/approved-visual/WF-002-home-projects-v0.4.png` | `649b1a9b35b87d0bb74f0db3785733077596a003633b7585d54c3b9f19ae619b` |
| WF-003 v0.5 | M3.2F | `docs/04-ui-ux/wireframes/UI-01/approved-visual/WF-003-create-project-v0.5.png` | `196935654a818cfb209101fdced7cf6f20da0ce6f367fee835e49b79b0c8fe6a` |
| WF-004 v0.4 | M3.2C.2 | `docs/04-ui-ux/wireframes/UI-01/approved-visual/WF-004-application-shell-v0.4.png` | `f0a32e640806729fcbd38197f5a9057b697271a3e538dd9f814410bdd3f591f8` |
| WF-005 v0.4 | M3.2G | `docs/04-ui-ux/wireframes/UI-01/approved-visual/WF-005-project-workspace-v0.4.png` | `c4ba6b558e085a1c315e8234acb56eeb7af3f84599995f3d33e099357eca0cde` |
| WF-006 v0.4 | M3.2C.3 | `docs/04-ui-ux/wireframes/UI-01/approved-visual/WF-006-collapsed-sidebar-v0.4.png` | `d99a16b36553f0073f3c446cb73ab9fdea93b64de4feb7522838bb0aaa72a4f6` |
| WF-007A v0.4 | M3.2H.1 | `docs/04-ui-ux/wireframes/UI-01/approved-visual/WF-007A-operations-drawer-v0.4.png` | `af59284aceed132de3e74999cbfcc223e60d8ea54f63eeaf21ad2498637a3cef` |
| WF-007B v0.4 | M3.2H.2 | `docs/04-ui-ux/wireframes/UI-01/approved-visual/WF-007B-operations-dashboard-v0.4.png` | `849b4500e4b2ecbe763ed048770811a29eee6d56529ea095e502243aa6cdb611` |
| WF-008 v0.3 | M3.2D.3 | `docs/04-ui-ux/wireframes/UI-01/approved-visual/WF-008-project-switcher-v0.3.png` | `942ef1cd2ba18bff51648ed833c91670dd30e83ff5a9d52f41bddca429a9857e` |
| WF-009 v0.3 | M3.2E | `docs/04-ui-ux/wireframes/UI-01/approved-visual/WF-009-profile-settings-v0.3.png` | `f95ff7306ca46624230121d0a750300e4d79eb7ce6d78bee2862193586ed686c` |
| WF-010 v0.3 | M3.2I | `docs/04-ui-ux/wireframes/UI-01/approved-visual/WF-010-dark-mode-v0.3.png` | `aad75888d157ecc398bb8b7020a5bf06078e752bc497a37608c2010fd9f82be1` |
| WF-011 v0.3 | M3.2D.2 | `docs/04-ui-ux/wireframes/UI-01/approved-visual/WF-011-first-time-workspace-v0.3.png` | `25b77ff7e5f19bdb30813b32430932003ab017955587fc16b95a0255497a0c8e` |
| WF-012 v0.3 | M3.2C.4 | `docs/04-ui-ux/wireframes/UI-01/approved-visual/WF-012-session-recovery-v0.3.png` | `34779ccb550737ad2f99402bab13bc6f701b84386230f7572c6aa182339955ae` |
| WF-013 v0.3 | M3.2C.5 | `docs/04-ui-ux/wireframes/UI-01/approved-visual/WF-013-responsive-shell-v0.3.png` | `7301215221f8fae3d46cba80af8bcfbdbcb40e929dc57bba19fbdab632a255cd` |
| WF-014 v0.3 | M3.2C.6 | `docs/04-ui-ux/wireframes/UI-01/approved-visual/WF-014-future-module-v0.3.png` | `1b244d87c8b3b24c4206431040cba468159f6175cc0f70504e934131c2dab97c` |
