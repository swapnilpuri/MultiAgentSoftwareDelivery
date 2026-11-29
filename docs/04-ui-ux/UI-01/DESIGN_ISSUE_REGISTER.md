# Design issue register

All entries open. Primary milestone allocations approved in M3.2A on 2026-11-28; see allocation table below. New/deferred items are not authorization to implement. Closure requires test evidence and human review.

| ID | Issue | Status | Resolution | Closure evidence |
|---|---|---|---|---|
| UI01-001-01 | Authentication providers | New capability | Auth integration and config; defer org SSO | Provider sign-in tests, safe return, session isolation |
| UI01-002-01 | Loaded list scope and preview panels | Open design | Use actual loaded results; separate loading/empty/error variants | No fake counts or filters; global list unaffected |
| UI01-003-01 | AI project draft and feedback | New capability | Generate structured proposal, preview diff, explicit apply, stale feedback detection | User edits preserved; failure retry; create uses validated ProjectInput |
| UI01-003-02 | Limits and draft persistence | Open design | Verify contract limits; define save draft only if approved | Counters match server; no secret storage; cancel guard |
| UI01-004-01 | Canonical navigation | Open design | Use NAVIGATION.md hierarchy; generic user; remove bell | Same route labels and permissions across all screens |
| UI01-005-01 | AI workspace expansion | New capability | Define orchestration of existing studios, revision ownership and review gates | No approval by generation; no invented impact numbers |
| UI01-005-02 | Wrong image identifiers | Open design | Correct labels in future rendering, manifest governs now | Correct IDs and draft status |
| UI01-006-01 | Rail parity | Open design | Restore all entries and accessible names; correct selected icon; omit bell | Keyboard and route parity; future entries nonexecuting |
| UI01-007-01 | Premature approval labels | Open design | Correct rendering; manifest governs | No in-image milestone acceptance |
| UI01-007-02 | Drawer scope and states | Open design | Followed authorized jobs across projects; history link names project; include stale/empty/error/cancelled | Cross-project follow, refresh, stale and 403 tests |
| UI01-007-03 | Progress reporting | Deferred | Measured server events; unknown progress indeterminate | No fabricated percent |
| UI01-007-04 | ETA | Deferred | Only evidence-based estimate with uncertainty | No ETA if unknown |
| UI01-007-05 | Queue | Deferred | Durable scheduling and idempotency | Restart and duplicate tests |
| UI01-007-06 | Pause/resume | Deferred | Safe checkpoint semantics where supported | No unsafe replay |
| UI01-007-07 | Logs | Deferred | Authorized sanitized structured logs | No secret leakage |
| UI01-007-08 | Future agent operations | Deferred | Integrate only as agents implemented | No future jobs in current mode |
| UI01-007-09 | Notification bell | Open design | Omit until scoped notification capability approved | No unsupported control |
| UI01-007-10 | Step progress | Deferred | Versioned workflow stage events | No guessed stages |
| UI01-010-01 | Dark mode parity | Open design | Adapt new workspace to dark tokens | Same controls and contrast |
| UI01-011-01 | No project context | Open design | Prompt selection for every project-dependent route | No implicit project or unauthorized navigation |
| UI01-013-01 | Responsive parity | Open design | Validate new workspace at desktop/tablet/mobile | All critical actions reachable |

## Issue scope clarification for publication

Existing IDs are preserved. At v0.4 publication no owner or implementation milestone was assigned; publication closed none of these issues. M3.2A subsequently approved primary milestone allocations below.

- **UI01-001-01:** Google, Microsoft and email/password authentication each require contract/configuration review, provider availability, session isolation and recovery tests; organization SSO remains deferred.
- **UI01-003-01 / UI01-003-02:** Natural-language descriptions generate editable requirements, goals, project details and technology recommendations/preferences. Review/acceptance must preserve edits, reject stale AI feedback and define explicit apply/Create behavior. Proposed draft persistence and recovery require approved storage and cancellation semantics.
- **UI01-005-01:** Conversational generation, artifact editing, revision comparison, AI feedback/recommendations and impact analysis require revision ownership, human approval of an exact revision, traceability and downstream artifact consistency. Mockup impact numbers are illustrative.
- **UI01-007-02 / UI01-007-05 / UI01-007-06 / UI01-007-10:** Distinguish global followed-operation drawer from project-specific history; durable execution state, queue management, safe pause/resume, workflow checkpoints and step-level events are target enhancements. Cancellation/recovery must revalidate authorization and server state, prevent duplicate execution and handle restart/unknown outcomes.
- **UI01-007-03 / UI01-007-04 / UI01-007-07 / UI01-007-08:** Only measured progress, evidence-based ETA and authorized sanitized logs; future agents require separately implemented capabilities.
- **UI01-004-01 / UI01-005-02 / UI01-006-01 / UI01-007-01 / UI01-007-09:** Preserve identifier/approval-label discrepancies, hierarchy inconsistencies, unsupported bells, route parity and nonexecuting future indicators as open issues. Approved image bytes remain unchanged.

## M3.2A approved primary milestone allocations

See [human approval](../../milestones/M3_2A_HANDOFF.md), [roadmap](../../milestones/M3_2_IMPLEMENTATION_ROADMAP.md) and [acceptance](../../milestones/M3_2_ACCEPTANCE_MATRIX.md). Engineering owner labels are proposed repository/domain responsibilities, not named assignments. All closure evidence remains pending. Conditional remainder stays open with linked follow-on scope; no issue closes by milestone assignment alone.

| ID | Primary milestone | Proposed engineering responsibility | Closure gate / follow-on |
|---|---|---|---|
| UI01-001-01 | M3.2C | Web / Project Service | Provider policy and config review; unsupported modes remain open |
| UI01-002-01 | M3.2D | Web | PW03/04 |
| UI01-003-01 | M3.2F | Project Service / Web | F1–F5; additive contract if required |
| UI01-003-02 | M3.2F | Project Service / Web | F6–F8; durable draft policy gated |
| UI01-004-01 | M3.2C | Web | PW01/09/10 |
| UI01-005-01 | M3.2G | Project Service / Web | G1–G8; unsupported behaviors gated |
| UI01-005-02 | M3.2G | Web / Central | G9; no overwrite of approved images |
| UI01-006-01 | M3.2C | Web | PW09/10/11 |
| UI01-007-01 | M3.2H | Web / Central | H6; no overwrite of approved images |
| UI01-007-02 | M3.2H | Web / Project Service | PW05/06/07; H1–H5 |
| UI01-007-03 | M3.3B | Project Service / Web | Measured events only |
| UI01-007-04 | M3.3C | Project Service / Web | Measured evidence and uncertainty |
| UI01-007-05 | M3.3D | Owner TBD / Contracts | ADR and durability tests |
| UI01-007-06 | M3.3E | Owner TBD / Contracts | Checkpoint and side-effect tests |
| UI01-007-07 | M3.3C | Project Service / Web | Authorization, retention, redaction |
| UI01-007-08 | M4+ | Future domain owner TBD | Separate agent authorization |
| UI01-007-09 | M3.2C | Web | PW09 |
| UI01-007-10 | M3.3B | Project Service / Web | Versioned stage event tests |
| UI01-010-01 | M3.2I | Web | PW11/12 |
| UI01-011-01 | M3.2D | Web | PW04/09 |
| UI01-013-01 | M3.2I | Web | PW10/11 |

## v1.1 delivery support — primary ownership unchanged

See [current roadmap](../../milestones/M3_2_IMPLEMENTATION_ROADMAP.md) and [approval record](../../milestones/M3_2_ROADMAP_V1_1_HANDOFF.md). The 21 primary rows above remain unchanged and open: 14 core, 6 M3.3, 1 M4+. Supporting increments do not reassign or close issues.

C.1 supports UI01-001-01 with functioning configured login; conditional Google/Microsoft/password expansion stays open. C.2 supports UI01-004-01 and UI01-007-09; C.3 supports UI01-006-01 and UI01-007-09. C.4 supports recovery/security across the C group. C.5 supplies early UI01-013-01 evidence while I retains primary closure. C.6 delivers truthful Future navigation. D.1 supports UI01-002-01; D.2/D.3 support UI01-011-01. F retains both UI01-003 issues; manual creation in E is support only. G retains both UI01-005 issues and complete conversational acceptance. H.1/H.2 support UI01-007-01/02 with correct labels and drawer/history scopes. Every page supplies dark/responsive/accessibility evidence; I retains UI01-010-01 and UI01-013-01 final parity closure. Deferred rows retain their exact primary allocations. ENV-AUTH-01 is a separate environment prerequisite, outside this register's 21 issues.
