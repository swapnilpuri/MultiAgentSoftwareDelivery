# G3-R2 engineering checkpoint — v2

Status: implementation complete, verification/publication in progress; not yet
stage-qualified. Base heads and preserved worktrees are recorded in v1 and
`artifacts/g3-r2-reconciliation-01.json`. Scope remains G3-R2 only.

Web now exposes canonical requirement kind in the structured editor, readable
approved rows and revision comparison. A classification-only diff has a focused
regression; existing API/revision/hash/approval and identity boundaries are reused.
The actual Source/PostgreSQL/three-engine UX flow passed22.9s with save/reload,
stable IDs, immutable approved baseline and later upstream invalidation. Actual
Agent/Gateway/Ollama discovery passed with five validated clarification questions.
Source's selected PostgreSQL regression completed117 passed/one retained warning,
command exit0 and owned fixture cleanup. The first Web full gate passed795 Angular,
41 Python, static/format/build and clean audits; later comparison presentation and
harness changes require the successor full gate.

Broader verification found and preserved two harness failures: Firefox clicked a
roadmap tab before reload settled; rapid combined onboarding exhausted the unchanged
owner source-add rate limit before WebKit completed. Roadmap now waits for reload
completion. Infrastructure's opt-in portability matrix launches a distinct disposable
runtime per browser and verifies each selected engine, with the default requiring
all three successful invocations. No application rate limit or auth control changed.
Corrected matrix and roadmap successor runs are active; capture their exits and
reports before claiming qualification. Original logs and failed artifacts remain.

Next: finish browser/policy/authority compatibility, full changed-repository gates,
security review/screening and guarded feature publication to existing draft PRs.
Require own exact-head CI for Web, Infrastructure and Central. Preserve unchanged
owning CI and all original obligations. Complete final coverage, exact evidence,
runtime/process/worktree checkpoint and receipt before stopping at G3-R2.
`G3_R3_CONTINUATION_PROMPT.md` is prepared conditionally; G3-R3 has not started.
