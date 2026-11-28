# Design issue register

All entries open; owner and target milestone unassigned pending planning. New/deferred items are not authorization to implement. Closure requires test evidence and human review.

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

Existing IDs are preserved. No owner or implementation milestone is assigned, and publication closes none of these issues.

- **UI01-001-01:** Google, Microsoft and email/password authentication each require contract/configuration review, provider availability, session isolation and recovery tests; organization SSO remains deferred.
- **UI01-003-01 / UI01-003-02:** Natural-language descriptions generate editable requirements, goals, project details and technology recommendations/preferences. Review/acceptance must preserve edits, reject stale AI feedback and define explicit apply/Create behavior. Proposed draft persistence and recovery require approved storage and cancellation semantics.
- **UI01-005-01:** Conversational generation, artifact editing, revision comparison, AI feedback/recommendations and impact analysis require revision ownership, human approval of an exact revision, traceability and downstream artifact consistency. Mockup impact numbers are illustrative.
- **UI01-007-02 / UI01-007-05 / UI01-007-06 / UI01-007-10:** Distinguish global followed-operation drawer from project-specific history; durable execution state, queue management, safe pause/resume, workflow checkpoints and step-level events are target enhancements. Cancellation/recovery must revalidate authorization and server state, prevent duplicate execution and handle restart/unknown outcomes.
- **UI01-007-03 / UI01-007-04 / UI01-007-07 / UI01-007-08:** Only measured progress, evidence-based ETA and authorized sanitized logs; future agents require separately implemented capabilities.
- **UI01-004-01 / UI01-005-02 / UI01-006-01 / UI01-007-01 / UI01-007-09:** Preserve identifier/approval-label discrepancies, hierarchy inconsistencies, unsupported bells, route parity and nonexecuting future indicators as open issues. Approved image bytes remain unchanged.
