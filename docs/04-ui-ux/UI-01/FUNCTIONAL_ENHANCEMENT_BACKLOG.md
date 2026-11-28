# Functional enhancement backlog

Proposed sequencing only; no milestone commitments.

| Issue | Capability | Dependency / gate |
|---|---|---|
| UI01-001-01 | Authentication providers: Auth integration and config; defer org SSO | Provider sign-in tests, safe return, session isolation |
| UI01-003-01 | AI project draft and feedback: Generate structured proposal, preview diff, explicit apply, stale feedback detection | User edits preserved; failure retry; create uses validated ProjectInput |
| UI01-005-01 | AI workspace expansion: Define orchestration of existing studios, revision ownership and review gates | No approval by generation; no invented impact numbers |
| UI01-007-03 | Progress reporting: Measured server events; unknown progress indeterminate | No fabricated percent |
| UI01-007-04 | ETA: Only evidence-based estimate with uncertainty | No ETA if unknown |
| UI01-007-05 | Queue: Durable scheduling and idempotency | Restart and duplicate tests |
| UI01-007-06 | Pause/resume: Safe checkpoint semantics where supported | No unsafe replay |
| UI01-007-07 | Logs: Authorized sanitized structured logs | No secret leakage |
| UI01-007-08 | Future agent operations: Integrate only as agents implemented | No future jobs in current mode |
| UI01-007-10 | Step progress: Versioned workflow stage events | No guessed stages |

Recommended order: authentication and shell baseline; AI project intake; AI workspace revision/review; durable operation events; scheduling/checkpoints/logs; future agents. Verify existing contracts before changes.

## Cross-cutting open design work

The detailed [issue scope clarification](DESIGN_ISSUE_REGISTER.md#issue-scope-clarification-for-publication) is part of this backlog. It preserves authentication contracts (Google/Microsoft/email-password; organization SSO deferred), natural-language intake and editable goals/requirements/technology, AI feedback and draft recovery, conversational artifact editing/comparison, impact analysis, exact-revision human approval and downstream traceability. Durable operation state, project history, cancellation/recovery, checkpoints, queue, measured progress/ETA, step events, sanitized logs and future agents remain proposed/deferred. Visual labels, unsupported controls, navigation hierarchy, future indicators and expanded/collapsed parity remain open reconciliation work under their existing issue IDs. No implementation milestone is assigned.
