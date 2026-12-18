# G3-R1 final qualification checkpoint — v3

This is the G3-R1 execution boundary. Completion is established only by the final
qualification receipt described below; an absent, failed or head-mismatched receipt
does not qualify the stage. No G3-R2 work is executed in this session. G1/G2
engineering qualification is retained, G3 remains open, G4/G5 remain pending and
formal package credits remain **0/14**. This is a session handoff, not human product
acceptance. Formal independent review and consolidated human acceptance remain G5.

## Final receipt and self-referential Central qualification

The append-only final receipt is
`C:/Projects/msad/artifacts/g3-r1-final-qualification.json`, with a readable companion
`C:/Projects/msad/artifacts/g3-r1-final-qualification.md`. It must identify this exact
Central commit, every candidate head, all mandatory CI runs/jobs and their successful
steps, completed local command exits, proof hashes and final runtime/worktree state.
The exact Central SHA/run cannot be inserted into its own immutable commit. They
are therefore pinned in that receipt and the existing Central draft PR #36 metadata
after exact-head CI succeeds. This avoids changing the commit being qualified.
If the local receipt is unavailable, reconcile this commit with the exact source
head and successful workflow at PR #36; retain the mandatory all-candidate checks.

The receipt is written only after Source's full local gate and CI, Central's final
local gate and CI, and all other required candidate CI have passed. The canonical
manifest's `staged_execution` and Central/Source CI references resolve through that
receipt. This record itself does not predeclare an outstanding result as passed.

## Recovery, implementation and verification

The v1.0.6 revision-2 baseline, accepted architecture, approved-v5.0 files and all
original requirements/obligations are preserved. `STAGED_EXECUTION_PLAN_v1.json`
maps all 35 FPA IDs, the 14 canonical packages and broader normative source sections
to dependency-aware stages, retaining original criteria. These are scheduling
labels, not replacement G1–G5 gates or acceptance credits.

Recovered existing uncommitted Source0.63/Web/Contracts/Infrastructure readiness
work rather than restarting it. The category-note inspection gap had already been
implemented after the older checkpoint summary. Recovered native02/native03 proof
matched the exact preparation runtime fingerprints. Preserved every original file
and proof, promoted bounded candidates into their authorized canonical worktrees,
and reran actual canonical readiness verification. Read-only exact-decision evidence
now remains inspectable after reload, including stale-source history, without
preparing a new approval or issuing authority. Source-owned immutable associations,
old decision/source hashes, effective ADR approval behavior and earlier API paths
and schemas remain intact. All three Source0.63 contract copies are byte-identical.

The interrupted Source gate was reproduced: 145 passed, then an older migration
assertion expected the QA guard before the newer readiness-retention guard. The
correction preserves both assertions: the current chain must refuse retained
readiness removal before DDL, and the unchanged legacy guards are separately
exercised on disposable schemas. Legacy zero-index correction and empty intervention
migrations are round-tripped directly; existing empty whole-chain tests remain.
No Source product runtime changed in this regression correction. The intermediate
focused run's two remaining failures were corrected and both subsequently passed.

Source was pinned/published while its long local regression continued on frozen
bytes. All **425 Git-visible file hashes** were identical before and after commit,
and a later clean-tree check confirmed they remained identical. This is traceable
local byte evidence; its own exact-head CI remains a separate mandatory result.

| Verification | Observed local result |
| --- | --- |
| Source full PostgreSQL pytest | **1,160 passed, 2 expected opt-in Ollama skips, one retained Starlette warning; 2,802.79s** |
| Source static/format/types | Ruff/format passed; 188 strictly typed source files |
| Source publication screening | Zero secret findings; full post-test security/audit and owned cleanup exits are required in final receipt |
| Migration follow-up | PostgreSQL last two corrections passed; SQLite compatibility **22 passed / 153 deselected** |
| Contracts full gate | **196 passed**, 67 independently validated OpenAPI documents plus SSE, 8 typed sources, security/audit passed |
| Web full gate | **795 Angular / 41 Python passed**, lint/types/format/build/security/audits passed |
| Infrastructure full gate | Windows **171 passed / one expected platform skip**, 33 typed sources, security/audit/Compose passed |
| Central recovered-record gate | **100 passed**, baseline/design guard, static/format/types, zero secrets and clean audit; final document gate is separately required |
| Canonical readiness flow | Chromium/Firefox/WebKit **3 passed in 19.3s**; exact approved notes after reload, stale-source denial/retained inspection, sandbox isolation, responsive light/dark views |
| Existing roadmap compatibility | Chromium/Firefox/WebKit **3 passed in 14.8s** |
| Existing execution-authority compatibility | Chromium/Firefox/WebKit **3 passed in 27.9s**; native Git scope/drift/revocation |

Browser identity and reasoning are explicit engineering fixtures with actual
Source/PostgreSQL/native Git. They do not qualify native OIDC, semantic adequacy,
independent acceptance, the whole delivery lifecycle or G4/G5. Eighteen canonical
readiness captures are retained; phone form and approved dark phone were visually
inspected. Existing bundle/CSS/DecimalPipe warnings and historical obligations remain.

## Exact candidates and mandatory CI

All existing PRs remain draft and unmerged. Final receipt must confirm the actual
current heads and successful jobs; it supplements rather than rewrites earlier runs.

| Repository / branch | Exact candidate | Required owning CI |
| --- | --- | --- |
| Central / docs/fpae-v106-baseline / #36 | Commit containing this checkpoint, numerically pinned in final receipt | Final exact-head PR CI/run/job in receipt |
| Source / feat/fpae-v106-delivery / #18 | 36b53af85c94ba7a015bbff6d97d00c13d42c46c | 50127899453 / job154567019271; final successful conclusion required |
| Contracts / feat/fpae-v106-contracts / #17 | e445d762d3fb12107a8277d6ad6e72a2a875c8fd | 50125446004 / job154558429499 succeeded |
| Web / feat/fpae-v106-delivery / #30 | 31e1f95063907e8dec518c5884d547928d1b1f56 | Both push50125246103/job154557738448 and PR50125260764/job154557787586 succeeded |
| Infrastructure / feat/fpae-v106-runtime / #15 | 0d01ba2ac29e237a4abcbf1de27739213867a030 | 50124692423/job154555817534 succeeded; 172 Linux tests and 20 Java tests/image |
| Agent / feat/fpae-v106-agents / #5 | af83348b7e77365c795d6d2b9db8a2eca1ec18b5 | Retained unchanged exact CI50086925724 succeeded |
| Gateway / feat/fpae-v106-runtime / #6 | d00b3ac65a79a50ed48aa6fdb010d29c4ffa7a50 | Retained unchanged exact CI50071086286 succeeded |
| Private runtime Orchestrator / feat/fpae-v106-foundation | 5441f9f2aaeae78f4d5d1346a877a4f2d4a30073 | Retained unchanged push CI49930919215 succeeded; no main/PR target |

Workflow branch filters were inspected: Web requires both push and PR results;
Contracts/Source/Infrastructure/Central feature branches require their PR workflow.
No successful unchanged-head CI was rerun. Exact checkout assertions, mandatory
step conclusions and logs are retained in the final receipt/evidence references.

## Durable state, limits and next session

Raw-byte recovery backups/inventory: `artifacts/g3-r1-recovery-01`; all 25 existing
v106 worktree records: `artifacts/g3-r1-all-worktree-inventory-01.json`. Original
native01/02/03 artifacts, failed/interrupted logs and original prepared source remain
preserved. Canonical proof hashes are in
`artifacts/g3-r1-readiness-canonical-proof-01.json`; publication-copy records and
frozen-file inventory are separate immutable artifacts. Logs use the `g3-r1-` prefix
under `C:/Projects/msad/artifacts`. Final receipt hashes the current evidence and
records exact final command exits, runtime/process observations and worktree status.

Source local test session was 85055; its fresh owned fixture was
`masd-v106-check-91490d0214ca`. It must exit and remove that fixture before the final
receipt. Pre-existing `masd-v106-check-9cca3afe6073` and
`masd-v106-context-package-pg-e53f9c` were observed and preserved, without inspecting
credentials or retained data. All browser harnesses exited successfully and cleaned
only their own children/databases. Do not infer absence of unrelated system activity.

Preparation worktrees are preserved and may be stale after canonical advances.
Reconcile ancestry and run a fresh execution guard before reuse; do not execute or
publish a stale preparation. Historical Orchestrator c68f207 remains quarantined;
no push, merge, deletion, repurpose or parent use occurred there.

Next eligible stage, **only after successful final receipt and in the next session**:
G3-R2, beginning with workspace/intake and following the plan's dependency order.
Ready-to-run prompt: `G3_R2_CONTINUATION_PROMPT.md`. Recover this checkpoint, final
receipt, canonical manifest and live candidate heads/CI before that stage. Preserve
qualified work and all requirements; do not restart completed milestones.

Stop here after qualification. No subsequent stage, merge, release, deployment,
paid-provider, real-cloud, protected identity/data or repository-creation action is
authorized by this checkpoint. Every original R1.1b/R1.2a/R1.2b obligation remains,
including retained identity/second-account/native accessibility/provider/rollback
limitations and branch-protection/manual merge/post-merge requirements. Full broader
G3 lifecycle proof, G4 consolidated readiness, formal independent review and G5
human verification/acceptance remain open. No obligation was waived.
