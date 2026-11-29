# M3.2 — Approved staged implementation roadmap

Version 1.0 | Human roadmap approval: 2026-11-28 | Status: APPROVED PLAN; IMPLEMENTATION NOT AUTHORIZED

Central planning baseline: `951d2c8ce227b9333cef14b85fe7ed6f0b790f24` (PR #30, merged). See [approval record](M3_2A_HANDOFF.md), [acceptance matrix](M3_2_ACCEPTANCE_MATRIX.md), [dependencies](M3_2_DEPENDENCIES.md), [issue register](../04-ui-ux/UI-01/DESIGN_ISSUE_REGISTER.md), [design decisions](../04-ui-ux/UI-01/DESIGN_DECISION_LOG.md), [technical design](../04-ui-ux/UI-01/TECHNICAL_DESIGN.md), [wireframe manifest](../04-ui-ux/UI-01/WIREFRAME_REVISION_MANIFEST.md) and [existing audit](../04-ui-ux/IMPLEMENTATION_AUDIT.md).

## Authority and boundaries

The human approved staged sequencing and all 21 allocations, with no comments. This approves planning only. UI-01 v0.4 visual publication approval does not verify backend capabilities, close issues, approve every detailed technical decision, or authorize implementation. This roadmap supersedes the sequencing recommendation in the historical M3_2_PROPOSED_PLAN.md, not its preserved evidence or technical constraints. Written reconciliation governs illustrative pixels; preserve all approved PNG bytes. Conflicts or missing contract decisions block the affected work until human resolution. M3.1 functional acceptance is separate.

Angular remains independently deployable. Preserve versioned OpenAPI, Project Service ownership of domain persistence, BFF authentication and approvals, stateless bounded Agent proposals, Gateway-only provider credentials, independent CI/deployment and AIEngineeringStandards. No new service by screen or role; ADR and approval required for changed boundaries. No automatic merge, deployment, migration, credential or permission changes.

## Delivery slices

| Milestone | Outcome and boundaries | Primary scope | Dependency |
|---|---|---|---|
| M3.2A | Approved planning; A.1 packages evidence | Central | PR #30 |
| M3.2B | Violet tokens, shared primitives, accessible dialog/status controls, Light/Dark/System; no new framework | Web | A.1 published, explicit authorization |
| M3.2C | Config-driven login, single protected shell, canonical routes/aliases, expanded/collapsed/mobile parity, safe return and expiry; provider expansion conditional | Web; auth owner if separately approved | B |
| M3.2D | Global paginated Home, authorized picker, guard-safe switching, URL identity, zero/error/loading states, first-time guidance | Web | C |
| M3.2E | Existing create/edit/archive and backed project details, read-only identity/settings and model consent | Web | D |
| M3.2F | Natural-language intake, structured proposal, editable goals/requirements/technology, feedback/diff, explicit apply/Create, truthful limits; durable drafts conditional | Web, Project Service, Contracts; Agent/Gateway only if required | D/E + reviewed intake contract |
| M3.2G | AI-first conversational workspace; rich answers, sources, governed promotion, revision/edit/feedback/comparison/impact where supported, exact approval | Web, owning services if approved | D/E + reviewed workspace gaps; F integration as applicable |
| M3.2H | Global followed-operation drawer versus bounded selected-project history; real cancel/retry/recovery, no fake progress | Web, existing Project Service API | C/D |
| M3.2I | Full visual, theme, responsive and accessibility parity | Web | B–H applicable approved scope |
| M3.2J | Integrated regression, CI, independent build verification, evidence and human acceptance | All affected repos | I and all approved core outcomes |

Each milestone is independently authorized, implemented, tested and reviewed. F/G can be subdivided at contract, backend and UI boundaries without waiving their acceptance criteria. H may progress independently after D, but shared shell edits must not race. Partial delivery of conditional features does not close their issues.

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

## Delivery policy

Follow [operating model](../AI_DEVELOPMENT_OPERATING_MODEL.md), [quality gates](../governance/QUALITY_GATES.md), root AGENTS.md and [PR review policy](../PR_REVIEW.md). Use one cohesive Codex task per authorized slice, short plan, targeted reads/tests, safe parallel reads, persisted handoff, full checks at completion, exact-head CI and all PR comments addressed and applicable threads resolved. Never report skipped checks as pass. Human review and merge required. No implementation prompt is included in this package.
