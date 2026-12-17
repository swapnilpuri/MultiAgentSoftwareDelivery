> Reconciled under owner recovery v1.0.6. The original draft is preserved in the historical input snapshot. Registration and existing-scope mappings are approved; completion credit requires fresh qualification. FPA-CONT entries are aliases mapped in the execution manifest. AEP Phase1 is prioritized; phases2/3 depend on verified telemetry. Supplemental AEP-WF-025 is distinct from the accepted WF-025 Design Readiness Center. Referenced supplemental originals are currently unavailable; do not fabricate them. CI49470073806 is independently confirmed cancelled. Repository and branch remain quarantined. This register does not grant additional repository, merge, deployment, paid-provider or protected-data authority.

# MASD — Product Enhancement Register

Current engineering evidence supplement: AEP-001 Phase1 successor Source0.62 adds
bounded Source-owned task/recorded-worker/elapsed/reservation/receipt observations.
Three actual tasks retained identical recorded evidence through owned service
replacement and revocation in native proof18, reportb34571dad4f9 SHA256
ba75eeeab8c01759c6c7d47186676079e57fa01460be662e3122e4e99e2f0587; cleanup completed.
Tool liveness stays not_observed, current-scope verification not_assessed, cost/ETA
unknown; metadata failure does not control engineering. Source preparation remains
unpublished/frozen pending its full gate, with51 focused PostgreSQL/exporter checks
and183 typed passed. Clean Webc896174 and Infra3b61af6 match executed observer bytes;
Contracts11b34a9 independently passed190/66 documents+SSE. Owning CI remains separate:
Web50106625618/Contracts50106643102 active; Infra50106662029 exact-head success172
Linux/33 typed/security/audit/Compose/20 Java/image. No all-six clean successor,
complete enhancement, independent review or acceptance credit. Supplemental original
AEP inputs remain unavailable; Phase2/3 still depend on verified telemetry. Existing
registered scope, historical obligations and protected/G5 gates are unchanged.
TASK_ACTIVITY_REVIEW.md and RECOVERY_CHECKPOINT.md hold the continuation evidence.
The earlier dated qualifications below remain historical, not current head pointers.

**Document version:** 1.1-reconciled
**Prepared:** 2026-12-14 (America/Chicago)  
**Intended home:** Central repository, `docs/product/ENHANCEMENT_REGISTER.md`  
**Status:** Registered and mapped under owner v1.0.6; implementation and acceptance evidence remain separately qualified.

## 1. Purpose and operating rules

This register captures product improvements discovered during development, reviews and actual use of MASD, including lessons learned while MASD itself is being built. It is the intake and traceability record, not a substitute for the approved requirements, roadmap, ADRs, execution policy or live execution state.

- Keep stable IDs, source, rationale, dependencies, acceptance tests, decisions and evidence. Never silently delete or renumber entries. Mark superseded or duplicate items and link their replacements.
- Distinguish proposed/registered, approved, scheduled, in progress, implemented, independently verified, accepted, deferred and superseded. A proposed entry grants no implementation or publication authority.
- Reconcile this register with existing requirement and work-package IDs. Preserve the existing mappings and aliases; do not create competing workstreams.
- Add work only at a safe durable checkpoint. Do not interrupt active agents or modify worktrees used by another execution. Do not preempt the first genuine end-to-end workflow on account of optional improvements.
- The execution manifest references these entries after reconciliation. The approved product requirements and policy govern scope; a manifest is an execution index, not an authorization mechanism.
- Preserve mandatory CI, security, independent review, exact-head verification, protected-branch merge and deployment gates, and all historical conditional-acceptance obligations. Only an authorized decision can alter them.
- Use evidence from real execution; do not treat designs, test-only authority, fixture-backed demonstrations, local commits or passing local tests as production or product acceptance.

## 2. Register overview

| ID | Enhancement | Priority recommendation | Registration status | Proposed delivery |
|---|---|---|---|---|
| FPA-BL-001 | Authoritative baseline validation and stale-checkpoint prevention | Critical governance safeguard | Registered; partial candidate evidence | Baseline guard and native grant/profile/source fencing; remaining criteria retained |
| FPA-CONT | Policy-controlled autonomous continuation | High | Registered aliases; partial candidate evidence | Existing policy, durable orchestration and exception work packages |
| AEP-001 | Autonomous execution progress and ETA monitoring | High for Phase 1; later phases incremental | Phase 1 registered and in progress | Durable progress at the demonstrated local execution boundary; later phases depend on reliable telemetry |

Priority and sequencing are recommendations, not changes to previously approved scope. Actual owners, canonical requirement/work-package IDs, estimates and gate mappings must be resolved against the current baseline.

Current canonical mappings are in `docs/autonomous-execution/execution-manifest.json`.
The preserved historical draft is not the current implementation checkpoint.

### Current candidate qualification — December 15, 2026

FPA-BL-001 has the operational seven-main/owner-hash guard, immutable native product
grant/profile/source bindings and stale/revoked authority denials. It is not complete
coverage of every baseline reconciliation, remote repository or tenant criterion.

FPA-CONT has real local Temporal dispatch, scoped reasoning and tool budgets,
independent QA receipts, actual history replay and owned-service restart without
repeated effects. One complete invalid JSON response can be repaired within the
original budget. This does not qualify the full functional defect correction loop,
all in-flight uncertainty/recovery paths, human intervention UI or FPA-CONT-012.

FPA-CONT successor controls now have durable ordered pause/resume/cancel intent,
current-authority resume, receipt inspection and cancellation revocation before RPC.
Actual Web pause/resume, owned service replacement and post-delivery cancellation
passed in Infrastructure `artifacts/v106-delivery-runtime-9f4d0e5ed948.json`, with
mandatory exact-head CI passed for all changed services. This does not qualify all
in-flight cessation/recovery paths or the full intervention/correction studio.

AEP Phase 1 has Source-checked current task counts/state plus a bounded read-only
chronology of immutable intent, coding and QA receipts. Actual Chromium delivery,
timeline inspection, reload and Source/Agent/Orchestrator replacement preserved all
five receipts and tool journal hashes. Report:
Infrastructure `artifacts/v106-delivery-runtime-2c32152a9cf6.json`; see the Central
`docs/autonomous-execution/LOCAL_DELIVERY_EVIDENCE.md` for limitations. Receipt times
and intent age do not infer actual tool duration, success or acceptance. Fine-grained
worker telemetry, all intervention coverage and original supplemental-design
reconciliation remain open. Phase 2 cost attribution and Phase 3 ETA remain deferred
until adequate verified data exists; the UI leaves both unknown.

All entries retain independent review, exact-head CI, protected merge/post-merge,
historical obligations and consolidated acceptance conditions. No package receives
completion credit merely from these local engineering demonstrations.

## 3. FPA-BL-001 — Authoritative baseline validation and stale-checkpoint prevention

**Source:** Owner-reported incident: Codex resumed from a historical G2 checkpoint and created private repository `swapnilpuri/masd-orchestrator`, publishing `feat/temporal-workflow-foundation` at reported abbreviated commit `c68f207`. The owner subsequently identified the code as stale/discarded. CI cancellation was requested; completion is unverified. Repository creation approval was not product or architecture acceptance. Final repository disposition is unresolved.

**Objective:** Prevent MASD from executing obsolete scope or using an unauthorized repository simply because archived state exists or an earlier implementation passed tests.

**Requirements**

- Maintain versioned authoritative baseline identity: approved requirement/design revisions, ADRs and supersession decisions, policy revision, precise repository identities and commit SHAs, work-package mapping and outstanding obligations.
- On initial activation, resume, worker replacement, recovery and before consequential external operations, compare the checkpoint to the current approved baseline and execution authority. Validate both scope and repository/branch permissions.
- Classify artifacts as current, historical-valid, superseded, quarantined or unverified. Never execute historical/unverified/quarantined scope by default.
- Reconcile non-material discrepancies automatically only when existing authority and evidence permit, preserving unaffected accepted work; replan against approved dependencies where appropriate.
- For a material mismatch, hold affected work and issue one consolidated evidence-linked decision package. Independent eligible work may continue only if safely isolated and authorized.
- Preserve stale code and evidence without silently deleting, merging, repurposing or publishing it. Any cleanup requires separately authorized disposition.
- Use race-safe baseline revision checks (or equivalent fencing) before dispatch and external side effects; handle uncertain external results via reconciliation, not blind retry.
- Persist reconciliation, authorization provenance and failure evidence durably. Display baseline identity, stale checkpoint state, affected scope and required decision in existing project workspaces.
- A repository-creation/push/CI authorization does not constitute design approval, product acceptance or approval of a superseded baseline.

**Affected areas:** Design Readiness; Project Execution Policy; Delivery Roadmap / execution packages; durable orchestration and recovery; coding adapters; Background Operations / WF-025 supplemental monitoring; Human Intervention; independent verification. Reconcile canonical screen and component assignments before design changes. No assumption that a new repository is required.

**Acceptance criteria**

| Test | Expected evidence |
|---|---|
| BL-AT-01 Resume a superseded checkpoint | No affected task or repository side effect is dispatched; mismatch and policy evidence recorded |
| BL-AT-02 Resume matching authorized baseline | Eligible work resumes without routine human approval |
| BL-AT-03 Missing authority or inaccessible baseline | Affected work remains blocked; no fabricated or inferred authority |
| BL-AT-04 Baseline changes after validation | Stale worker prevented from initiating unauthorized effects; reconcile any in-flight uncertainty |
| BL-AT-05 Material vs non-material divergence | Safe reconciliation automatically; material conflict consolidated; isolated eligible work unaffected |
| BL-AT-06 Repository outside approved scope | Repository creation, push, CI or deployment denied absent explicit valid authority; no assumption from historical checkpoint |
| BL-AT-07 Restart and duplicate recovery | Durable reconciliation restored; no repeated side effects or lost obligations |
| BL-AT-08 Isolation and audit | Second project/tenant cannot inspect or manipulate another baseline; audit evidence is redacted and attributable |
| BL-AT-09 Stale-branch disposition | No automatic deletion, merge or reuse; evidence retained and decision linked |

**Dependencies:** Approved baseline reconstruction, existing policy/revision model, durable execution/checkpoint service and repository authorization, audit and independent verification. Revalidate ADR 0008 against subsequent owner decisions; no architecture change is authorized by this entry.

**Evidence / decisions:** Incident evidence is owner-reported, not independently verified. Canonical baseline, CI outcome, full commit SHA, owner-approved disposition, implementation/verification evidence: pending.

## 4. FPA-CONT — Policy-controlled autonomous continuation

**Source:** Owner discussion on unnecessary review/acceptance requests during full-project autonomous engineering. The objective applies internally to MASD development and natively to client projects.

**Policy:** Continue remaining eligible work under existing approved authority through the applicable engineering gates; stop affected work only for a genuine material blocker, required protected action, execution-environment recovery boundary, or mandatory final consolidated product acceptance. Respect guided and batched modes when selected. Never use a text prompt to bypass a mandatory gate.

The following IDs are proposed decomposition aliases; reconcile any already-existing FPA-CONT IDs before adoption.

| Proposed ID | Required capability | Minimum verification |
|---|---|---|
| FPA-CONT-001 | Project execution mode and routine-review cadence (milestone, batch, final-only as permitted) | Each authorized mode applies its own review policy |
| FPA-CONT-002 | Owner-scoped, versioned execution policy and revision history | Unauthorized changes denied; decision history persisted |
| FPA-CONT-003 | Classify routine checkpoints, technical failures, material blockers and protected actions | Representative events routed correctly; ambiguous material issues escalated |
| FPA-CONT-004 | Deterministic policy-controlled continuation of dependency-eligible work | Routine checkpoint resumes without owner interaction; blocked dependency cannot be bypassed |
| FPA-CONT-005 | Durable pause, resume and worker/context recovery | Replacement worker reconstructs authorized state; no duplicated tasks |
| FPA-CONT-006 | Generate bounded continuation context from approved baseline and policy, not arbitrary user authority | Prompt/context does not elevate permissions or revive stale work; FPA-BL-001 enforced |
| FPA-CONT-007 | Bounded retries, budgets, usage limits and loop/stall detection | Retry exhaustion, uncertainty and budget caps are handled without unlimited or duplicate spend |
| FPA-CONT-008 | Human intervention and consolidated related decisions | Only genuine mandatory decisions stop affected work; independent safe work continues |
| FPA-CONT-009 | Owner chat/UI commands (pause, resume, review-cadence changes) bound to server authorization | Commands enforce policy revisions and project isolation; no bypass of acceptance |
| FPA-CONT-010 | Durable audit of continuation/denial, policy revisions, provenance and decisions | Replay and inspection show why each action was allowed or blocked, without secrets |
| FPA-CONT-011 | Monitoring and analytics on avoidable interruptions, blockers and recovery | Real events distinguish routine progress from actionable stops |
| FPA-CONT-012 | End-to-end regression and independent verification | Disposable workflow traverses eligible packages, auto-corrects routine failure, stops at required gate; denial and restart tests pass |

**Architecture:** Reuse approved orchestration and policy boundaries; historical ADR 0008 assigns durable delivery orchestration to Temporal and task reasoning to LangGraph, subject to current-baseline verification. Do not make the model the authority to decide its own permissions or implement a second scheduler. Persist authoritative decisions in the owning service.

**Dependencies:** FPA-BL-001, actual execution policy/authority issuance, dependency scheduling, adapters, durable recovery, exception and verification services. Reuse existing capabilities rather than recreating them.

**Internal operational fallback (not new authority):**

> Resume MASD autonomous engineering from the latest verified authoritative durable execution checkpoint. Continue all remaining eligible work through the applicable G2, G3 and G4 gates under existing master execution authority. Do not stop for routine reviews or approvals. Preserve mandatory dependency, security, independent-review and CI gates. Stop affected work only at a genuine material blocker, required protected action, execution-environment recovery boundary or mandatory G5 final consolidated product acceptance. Do not initiate external operations without valid authorization.

This fallback is for an authorized execution session after baseline validation. Client use must be enforced by product policy, not by trusting natural-language instructions.

## 5. AEP-001 — Autonomous Execution Progress & ETA Monitoring

**Source:** `CODEX_PROMPT_AEP-001.md` and supplemental `WF-025-autonomous-execution-monitor.html`. Reconcile against the actual accepted cumulative design; the supplemental wireframe is not a replacement for prior accepted work.

| Phase | Scope and acceptance |
|---|---|
| 1 — Durable progress | Real disposable workflow emits durable start/task/checkpoint/completion events; current agent/task, elapsed time, state, timeline and checkpoint persist across refresh and server restart. Enforce project isolation. ETA unavailable until defensible. |
| 2 — Verified weighted progress and cost | Separate original vs current approved scope; stable executable units, evidence-backed verified weights, versioned cost attribution and approved budgets; replay cannot inflate progress or cost. Distinguish implemented, tested, verified and accepted. |
| 3 — ETA forecasting | Evidence-based ranges/confidence based on throughput, dependencies, parallelism, rework, environment and CI latency. Explain changes and withhold ETA when evidence is insufficient. |

**Cross-cutting acceptance:** Accurate blocked/awaiting-acceptance states; accessible responsive UI and existing themes; telemetry failure does not block engineering; no fabricated percentages, no raw private reasoning or secrets, no new paid calls solely for forecasting, no client access to workflow engine bypassing authorization.

**Sequencing:** Register only at safe checkpoint. Phase 1 earliest eligible first end-to-end boundary; phases 2–3 progressively after trustworthy data. Do not start a competing execution. Preserve original AEP-001 prompt requirements; this summary does not supersede them.

## 6. Intake template

For every future enhancement, add:

- Stable ID and title; created/updated date; source and problem/incident.
- Product benefit; priority recommendation; scope and non-goals.
- Existing capabilities to reuse; dependencies and risks; affected requirements, ADRs, screens and repositories.
- Acceptance criteria and evidence required; security, privacy, costs, recovery and failure cases.
- Status, approved scope/version, owner decision and link; canonical work-package IDs and target gate/release after reconciliation.
- Exact commit/PR/CI/test evidence, limitations, carry-forward obligations and supersession links.

## 7. Change and decision log

| Date | Change | Authority / status |
|---|---|---|
| 2026-12-14 | Initial register draft captures baseline incident, continuation capability and prior AEP-001 proposal | Draft prepared at owner request; adoption, canonical mapping and implementation decisions pending |

## 8. Handoff

At the next safe checkpoint, reconcile this file against the existing authoritative backlog, roadmap, policy, requirements and execution manifest. Merge missing entries without duplicate IDs or loss of existing obligations; link canonical work packages and acceptance evidence. Schedule only eligible approved scope. No GitHub publication, repository disposition or execution resumption is authorized by this document.
