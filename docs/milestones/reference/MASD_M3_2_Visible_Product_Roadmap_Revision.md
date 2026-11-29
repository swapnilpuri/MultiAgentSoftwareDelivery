# MASD M3.2 — Visible product delivery roadmap revision

Version 1.1 PROPOSAL | November 29, 2026 | Human approval pending

Planning only. No GitHub modification, merge, functionality implementation, identity recovery or C.1 implementation prompt is authorized or performed. Current approved roadmap remains effective until this revision is approved.

## Decision proposed

Preserve merged B and useful B.1 hardening. Complete a bounded foundation acceptance gate, then implement WF-001 Login as C.1. Replace permanent old-page visual baseline work with shared-primitive baselines now and redesigned-page baselines in each owning milestone. Retain functional regression and all security, accessibility, integration, CI, independent review and human gates.

## Review findings and limitations

Reviewed central planning at cc43d855593bee6d0936a84f9b50c46bde36b46e: roadmap, acceptance matrix, issue register, wireframe manifest and page specifications. Reviewed PR #16 metadata, file inventory, patch, acceptance matrix, handoff, evidence index, integration diagnosis and delivery checkpoint. Observed PR OPEN/DRAFT at 6a1c548062ec72bc98074a5eeecf918e55490a1d; base/original #15 merge 0d60a6c9f34f9cb27fc4a63638dc42ad9690338b; corrective implementation source 220a3d43574462994604e19dee40891678e7ace9.

PR #16 corrects busy-button accessible names, modal focus/lifecycle/fallback behavior and 200% text layout, and adds useful state, contrast and primitive verification. Retain these changes and existing semantic palette/themes. Test-only primitive application remains excluded from production. Its existing-page evidence does not demonstrate implementation of the approved new page compositions.

Published exact-head checkpoint reports CI SUCCESS: 308 Angular, 41 Python, 27 Chromium foundation tests; quality/security and independent build pass; 114 contrast samples pass. These are recorded results, not tests rerun here. There are 24 candidate screenshots and zero approved comparisons. Fifteen actual-service tests failed at sign-in on an intermediate frontend image; final-image integration remains unverified. Native zoom and actual screen-reader checks remain pending. Sourcery substantive review was budget-blocked; a generated guide is not approval.

This is a roadmap/dependency review, not full independent code acceptance. No screenshot pixels were independently inspected and no test suite was rerun. The human report and evidence inventory establish the old-page/new-page scope mismatch. PR #16 remains unaccepted.

## Minimum remaining foundation gate

| Requirement | Minimum completion before B/B.1 acceptance and C.1 authorization |
|---|---|
| Source/CI | Confirm current head and implementation-source relationship; exact-head required checks/build/security/governance green; investigate real failures |
| Shared primitives | Preserve button states/names, dialog native keyboard/focus/inertness/cleanup, statuses/live regions and theme/storage tests; approve representative primitive screenshot identities and execute matching comparisons |
| Accessibility | Actual native 200%/400% zoom and screen-reader checks for shared controls, announcements, focus return and reflow; retain forced-colors/reduced-motion checks; new-page manual checks belong to each page |
| Integration | Owner-approved compatible identity recovery; all original 15 scenarios passing on final corrective frontend image; diagnose post-login failures separately |
| Browser policy | Explicit human support matrix; recommend blocking Chromium and Firefox/WebKit smoke where supported; never silently narrow existing requirements |
| Review | Independent review covering inherited B foundation and B.1 corrections; all actionable comments addressed and applicable threads resolved; explicit human-approved substitute if configured reviewer unavailable |
| Human gate | Reconcile DS-01–12 with actual evidence, independent Web UI review and explicit acceptance; merge remains a separate human action |

DS-01/02/03/08/11 have reported technical evidence. DS-04/05/06/09 still need scoped primitive/manual/baseline checks, DS-07 needs real integration, DS-10 needs exact-head confirmation and independent review, DS-12 needs acceptance. Preserve every criterion and historical result. No blanket waiver or premature PASS.

Do not require permanent old-form/login/shell image approval. Retain those candidates as historical diagnostic evidence and keep existing application smoke, geometry, security and semantic regression tests. Preserve any already approved unrelated baselines until reviewed successor coverage exists. Compact primitive baseline set covers button variants/states, statuses, modal/focus and light/dark/critical reflow. This changed baseline scope requires roadmap approval.

Reuse valid unchanged-source/environment evidence. Focused checks during development; full affected-repository gates at completion. Repeat broad checks for code/config/environment changes, failures or new concerns, not repeated status polling. Do not repeatedly retry unchanged identity failures. B acceptance still blocks C implementation; roadmap approval alone does not authorize C.1.

## SSO blocker — investigation and disposition

Project Service source at 4748b157c766b788f38cd17f7a42cd1a60dddd06 confirms bind_subject keys on tenant_id/human_id and refuses a different provider subject with identity_conflict. This prevents recreated usernames inheriting another account's data and must remain enforced.

Infrastructure README at 9d93152c02927afecc7c556744b8ee984c81a915 documents Keycloak development database tmpfs and realm recreation on restart. Its imported users have no pinned user IDs. The failed integration report records retained PostgreSQL bindings and this callback conflict. These facts support recreated provider identities as the likely cause, not a CSS/dialog defect. Actual subject-to-binding comparison was not performed here; exact causality and running backend-image source provenance remain unproven.

Create planning prerequisite ENV-AUTH-01, owned by environment/infrastructure owner with auth owner review; it is separate from the 21 design issues. Compare issuer/realm, tenant, account and provider subject to retained binding using redacted diagnostics and verify image/config provenance. Prefer restoring compatible original provider identities from trusted retained state. If unavailable, present a concrete isolated recovery plan specifying affected data/identities, backup, rollback and permissions for explicit approval. A fresh stack may be considered with approval, but cannot silently replace retained-user-data acceptance.

No automatic subject rebind, binding deletion, database/volume reset, auth bypass or password-mode switch. No recovery executed. Durable development identity persistence or stable test identities require separate infrastructure review/authorization.

After recovery verify sign-in/logout, restart stability, foreign/recreated identity rejection, role/tenant isolation, then run original 15 tests against final frontend image. Record PASS/FAIL/BLOCKED, immutable image IDs and source provenance. Healthy containers/builds are not integration success.

## Revised sequence and complete wireframe ownership

UI-01 v0.4 is the package authority, with mixed manifest asset revisions: 001/003 v0.5; 002/004/005/006/007A/007B v0.4; 008–014 v0.3 retained references. Use exact approved-visual files/hashes and written reconciliation. Preserve approved PNG bytes. Fourteen numbered wireframes contain fifteen assets because WF-007 has A/B variants.

| Milestone | Owning visible deliverable | Acceptance boundary / dependency |
|---|---|---|
| B.1 | Bounded foundation closure | Gates above; no redesigned page claimed |
| C.1 | WF-001 Login v0.5 | Accepted B/B.1; separately authorized; configured login, pending/loading/error/unavailable/signed-in states and safe return |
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

All prefixes above mean M3.2. C.1 must visibly implement approved login layout/content hierarchy while showing only functioning configured authentication choices. Google/Microsoft/password expansion remains conditional C work requiring policy, contracts, configuration and authorization; do not block all visible login work on unsupported providers or close UI01-001-01 with partial delivery.

Each increment has a separate acceptance checkpoint. Shell screenshots clearly label unchanged child-page content until D–H replace it. E manual CRUD alone cannot claim complete WF-003; F owns AI-assisted acceptance. G must deliver the conversational workspace, not only repaint the old dashboard. H can follow D independently if shared-shell edits are coordinated. F/G may be further split later without waiving contracts/acceptance.

## All 21 primary issue allocations unchanged

| Issue | Unchanged allocation | Supporting increment / closure |
|---|---|---|
| UI01-001-01 | M3.2C | C.1 and separately approved provider expansion; remainder open |
| UI01-002-01 | M3.2D | D.1 scope/states |
| UI01-003-01 | M3.2F | Proposal/edit/diff/apply/Create |
| UI01-003-02 | M3.2F | Limits and separately approved persistence |
| UI01-004-01 | M3.2C | C.2 canonical navigation |
| UI01-005-01 | M3.2G | Workspace/revisions/approval/traceability |
| UI01-005-02 | M3.2G | Correct new render IDs; original bytes preserved |
| UI01-006-01 | M3.2C | C.3 rail parity |
| UI01-007-01 | M3.2H | Correct new IDs/approval labels |
| UI01-007-02 | M3.2H | Global followed jobs vs project history |
| UI01-007-03 | M3.3B | Measured progress |
| UI01-007-04 | M3.3C | Evidence-based ETA |
| UI01-007-05 | M3.3D | Durable queue; owner ADR/contracts |
| UI01-007-06 | M3.3E | Safe checkpoints/side effects |
| UI01-007-07 | M3.3C | Authorized sanitized logs |
| UI01-007-08 | M4+ | Future agents separately authorized |
| UI01-007-09 | M3.2C | C.2/C.3 omit unsupported bell |
| UI01-007-10 | M3.3B | Versioned stage events |
| UI01-010-01 | M3.2I | Per-page dark evidence; I closes parity |
| UI01-011-01 | M3.2D | D.2/D.3 no implicit project |
| UI01-013-01 | M3.2I | C.5 and every page; I closes parity |

Reconciliation: 14 core, 6 M3.3, 1 M4+. No issue closes by assignment or screenshot. ENV-AUTH-01 is an environment prerequisite, not a reassignment.

## Acceptance strategy for every delivered page/variant

1. Before work, identify exact wireframe asset/hash, written reconciliation, controls/routes, issue IDs, API capabilities, required states and exclusions. Resolve unsupported promises and contract conflicts explicitly.
2. Capture actual Angular product browser screenshots beside the approved wireframe. Include intended-vs-actual layout/content comparison and justified deviations. Generated images and primitive-only harness captures cannot stand in for product screenshots.
3. Include reference-size composition, applicable 320/768/1280/1600 CSS widths, light/dark with identical deterministic fixtures, and loading/error/empty/pending/expired variants as relevant. Record source SHA/image, route, fixture, browser/version, OS/fonts, viewport/scale, theme, locale/timezone. Label fixture screenshots versus actual-service evidence; UI fixtures do not establish backend authorization/durability.
4. Human accepts actual page against reference and written specification; only accepted browser captures become regression baselines. Wireframe comparison checks design fidelity; browser-to-browser diffs check subsequent regression. No automatic promotion/update-snapshots.
5. Proposed maxDiffPixelRatio 0.005 requires human approval with environment/baseline identities. Preserve expected/actual/diff; diagnose font/antialiasing differences, never enlarge tolerances or mask controls to hide regressions. Windows/Linux baselines are distinct unless approved otherwise.
6. Per-page functional, keyboard/focus, announcements, contrast, native zoom/reflow and applicable screen-reader testing; preserve forced colors/reduced motion. Preserve session/CSRF, safe return, owner/tenant checks, model consent, stale responses, unknown mutation outcome reconciliation and exact revision/hash human approval wherever applicable. No fake provider fallback or unsupported durability claims.
7. Focused tests during development, mandatory full affected-repository checks at completion, exact-head CI and independent builds; actual service integration distinct from syntax/fixture checks. Existing semantic regressions remain even when selectors need adaptation. Final J consolidates; it does not defer basic per-page correctness.
8. Record issue → control → test → evidence → SHA/image → PR → human decision, with PASS/FAIL/BLOCKED/SKIPPED/NOT EXECUTED. Independent review, actionable comments addressed, applicable threads resolved, human acceptance and separate human merge remain required.

## Architecture and governance

Preserve independently deployable Angular and existing microservices/repositories. Project Service owns domain persistence, BFF auth and approvals; Agent proposals remain stateless/bounded; Gateway alone owns provider credentials. Preserve versioned OpenAPI, independent CI/deployment, AIEngineeringStandards, AGENTS, operating model, quality gates and PR policy. No service-per-screen, framework replacement, hidden auth/API redesign or automatic deployment/migration. Missing functionality requires reviewed contracts and separate authorization in its owning service.

## Decisions for human review

Approve or amend: (1) shared-primitive baseline acceptance now and redesigned-page baseline acceptance later; (2) bounded foundation gate preserving integration/manual/review requirements; (3) C.1–C.6 and complete ownership table; (4) unchanged 21 allocations; (5) proposed browser and comparison policies or alternatives.

Roadmap approval does not approve candidate screenshots, substitute reviewers, identity recovery, merge, or implementation. After approval, planning publication occurs only when instructed. Complete foundation acceptance and separate human merge/implementation authorization before C.1 work. No C.1 Codex prompt is included.

## Sources

- [PR #16 and exact-head checkpoint](https://github.com/swapnilpuri/masd-web/pull/16#issuecomment-7251678655)
- [Foundation acceptance](https://github.com/swapnilpuri/masd-web/blob/6a1c548062ec72bc98074a5eeecf918e55490a1d/docs/milestones/M3_2B_1_ACCEPTANCE_MATRIX.md)
- [Integration diagnosis](https://github.com/swapnilpuri/masd-web/blob/6a1c548062ec72bc98074a5eeecf918e55490a1d/docs/milestones/evidence/m3.2b.1/integration.md)
- [Current roadmap](https://github.com/swapnilpuri/MultiAgentSoftwareDelivery/blob/cc43d855593bee6d0936a84f9b50c46bde36b46e/docs/milestones/M3_2_IMPLEMENTATION_ROADMAP.md)
- [Issue allocations](https://github.com/swapnilpuri/MultiAgentSoftwareDelivery/blob/cc43d855593bee6d0936a84f9b50c46bde36b46e/docs/04-ui-ux/UI-01/DESIGN_ISSUE_REGISTER.md)
- [Wireframe manifest](https://github.com/swapnilpuri/MultiAgentSoftwareDelivery/blob/cc43d855593bee6d0936a84f9b50c46bde36b46e/docs/04-ui-ux/UI-01/WIREFRAME_REVISION_MANIFEST.md)
- [Page specifications](https://github.com/swapnilpuri/MultiAgentSoftwareDelivery/blob/cc43d855593bee6d0936a84f9b50c46bde36b46e/docs/04-ui-ux/UI-01/PAGE_SPECIFICATIONS.md)
- [Identity enforcement](https://github.com/swapnilpuri/masd-project-service/blob/4748b157c766b788f38cd17f7a42cd1a60dddd06/project_service/human_auth.py)
- [Environment identity lifecycle](https://github.com/swapnilpuri/masd-infrastructure/blob/9d93152c02927afecc7c556744b8ee984c81a915/README.md)
- [Realm import](https://github.com/swapnilpuri/masd-infrastructure/blob/9d93152c02927afecc7c556744b8ee984c81a915/keycloak/masd-realm.json)
