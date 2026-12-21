# G3-R2 final qualification checkpoint — v4

This supersedes v3's incorrect attribution of the publication-guard denial to the sandbox. The guard requires `--expected-head`; the initial invocation omitted it and failed before remote-main verification. Central predecessor8e43924 passed CI50142246126 but does not qualify this corrected checkpoint. Original v3 is preserved as historical evidence.

This is the G3-R2 scheduling boundary. Stage completion requires the final
append-only qualification receipt at
`C:/Projects/msad/artifacts/g3-r2-final-qualification.json` and readable companion
`g3-r2-final-qualification.md`. An absent, failed or head-mismatched receipt blocks
completion and dependent execution. No G3-R3 work is performed in this session.
G1/G2 and G3-R1 are preserved; G3 remains open, G4/G5 pending, formal credits0/14.
Formal independent review and consolidated human acceptance remain G5.

## Exact-head qualification rule

The receipt must pin this exact Central commit, every repository head/branch/PR,
all mandatory workflow runs/jobs/steps, completed local command exits, proof hashes
and final runtime/worktree state. Central's own SHA/run cannot be embedded into its
own immutable commit; resolve them through the receipt and existing draft PR36
metadata after CI succeeds. This checkpoint does not predeclare pending CI passed.

| Repository | Exact head | Owning CI required |
| --- | --- | --- |
| Central / docs/fpae-v106-baseline / PR36 | Commit containing this checkpoint, pinned in receipt | Exact final PR CI in receipt |
| Web / feat/fpae-v106-delivery / PR30 | 7ce06e2af41b7711e80821bbd46912efeec4996f | Both push50141479027 and PR50141491430; successful final receipt required |
| Infrastructure / feat/fpae-v106-runtime / PR15 | 37a36b67c8a1a66b0b866486e5b5d88a7e339e6b | PR50141044597/job154613252594 succeeded,172 Linux and20 Java tests/image |
| Source / feat/fpae-v106-delivery / PR18 | 36b53af85c94ba7a015bbff6d97d00c13d42c46c | Retained unchanged50127899453/job154567019271 succeeded |
| Contracts / feat/fpae-v106-contracts / PR17 | e445d762d3fb12107a8277d6ad6e72a2a875c8fd | Retained unchanged50125446004/job154558429499 succeeded |
| Agent / feat/fpae-v106-agents / PR5 | af83348b7e77365c795d6d2b9db8a2eca1ec18b5 | Retained unchanged50086925724 succeeded |
| Gateway / feat/fpae-v106-runtime / PR6 | d00b3ac65a79a50ed48aa6fdb010d29c4ffa7a50 | Retained unchanged50071086286 succeeded |
| Private runtime Orchestrator / feat/fpae-v106-foundation | 5441f9f2aaeae78f4d5d1346a877a4f2d4a30073 | Retained unchanged push49930919215 succeeded; no main/PR target |

All PRs remain draft/unmerged. Original approved mains, architecture and accepted
design tree are unchanged. No successful unchanged owning CI was redundantly rerun.

## Implemented scope and reconciliation

All eight canonical worktrees originally matched the G3-R1 final receipt and were
clean. All25 registered v106 worktrees were inventoried; existing dirty preparations
and historical evidence were preserved without reuse or promotion. No prior
qualified milestone was rebuilt. `G3_R2_REQUIREMENTS_RECONCILIATION.md` maps all14
stage FPA IDs, six original package criteria and broader normative source families.
`STAGED_EXECUTION_PLAN_v2.json` preserves every original requirement/package/source
and dependency; v1 remains historical. Stage IDs never replace G1–G5 gates.

Requirements Studio now exposes the existing canonical functional/nonfunctional
classification in the structured editor, readable approved baseline and revision
comparison. Saves preserve stable IDs, use the existing owning revision command,
and retain old approved artifacts. No API/schema/migration or ownership change.
The browser scenario proves classification save/reload/approval, old baseline
immutability and changed-upstream readiness invalidation.

Infrastructure's opt-in portability matrix now gives each browser its own disposable
runtime/account/rate-limit window. Default execution requires all three children
and all four reports per selected engine. Production rate limits remain unchanged.
Roadmap proof now awaits reload completion before selecting review. Existing
workspace/intake, discovery, architecture/UX, readiness, roadmap and policy behavior
is requalified by exact existing full gates and current targeted integration proof.

## Observed engineering verification

| Verification | Actual local result |
| --- | --- |
| Source selected PostgreSQL requirements/UX/roadmap/policy/portability/onboarding regression |117 passed, one retained Starlette warning;144.40s; command exit0 and owned cleanup |
| Web final full gate |796 Angular/41 Python passed; static/lint/types/format/build/security/Python+npm audit passed |
| Infrastructure final full gate |171 passed/one expected Windows platform skip,33 typed sources; static/format/security/audit/Compose passed |
| Final canonical FR/NFR-to-UX/readiness |Chromium/Firefox/WebKit3 passed25.4s; real Source/PostgreSQL, exact fixture approval/history, sandbox isolation and stale-source denial |
| Roadmap compatibility |Three engines3 passed16.0s; nested tree/approval/history/stale-source rejection |
| Native Git execution authority |Three engines3 passed33.9s; registered baseline/scope, drift and revocation |
| Execution-policy compatibility |Three engines3 passed10.3s; current policy save/reload/conflicts and responsive themes |
| Isolated portability/intake/upload/local assessment |12 cases passed across three separately owned runtimes; actual local Agent/Gateway/Ollama assessment, original projects unchanged, zero import execution grants |
| Actual local conversational discovery |Current Agent LangGraph/Gateway/installed qwen2.5:7b returned five schema-validated questions; owned Gateway cleanup succeeded |
| Contracts and unchanged full regressions |Retained exact-head owning CI revalidated; all three Source0.63 copies SHA2560e9ab8ac…58ee7b9 remain identical |
| Central final full gate |Must finish successfully at this exact candidate; result in final receipt |

Identity, proposal generation in design/policy flows and lost-acknowledgment are
explicit engineering fixtures. Actual local inference is separately identified.
None establishes semantic adequacy, native OIDC, spoken assistive technology,
whole-lifecycle delivery, independent formal acceptance or G4/G5 qualification.

Preserve failures: exact text-label selection included option text and timed out;
accessible combobox selection passed all engines. An unsynchronized Firefox reload
interaction failed before correction. Original combined onboarding reached the
unchanged source rate limit after10 passing cases; isolated successors passed12.
An attempted focused npm invocation was blocked by PowerShell's signed-script rule;
the subsequent Architect include argument was invalid. The final full gate covers
the new comparison regression; no policy was relaxed for those tool invocations.

Publication sequencing correction: Infrastructure push ran after the publication
guard rejected an invocation without its required `--expected-head` argument.
No protected branch was targeted. A subsequent guard with exact37a36b6 and network
access verified that candidate and the unchanged approved remote main. Subsequent publication commands chain guard success before push.
Retain this sequencing failure; do not present it as a successful prior guard.

GitHub's default-main Vite critical alertGHSA-p4f5-76q4-ffq7 remains open for7.3.7.
This candidate and prior qualified feature lockfile use patched7.3.8 with clean
audits. No main merge, alert dismissal or security setting change occurred.
Existing bundle/CSS/DecimalPipe warnings and dependency-override obligations remain.

## Durable evidence, runtime and next stage

Logs and inventories use `C:/Projects/msad/artifacts/g3-r2-*`. The final receipt
hashes current successful/failed evidence and copied noncredential portability
reports/captures. Three successful portability reports are retained in
`artifacts/g3-r2-portability-02/{chromium,firefox,webkit}`. Original temporary
fixtures/reports remain, with their owned credential profiles removed by runners.
Web1049 and Infrastructure117 Git-visible file hashes were unchanged across Web
publication; exact byte inventory and equivalence proof are separate artifacts.
This is local byte evidence, not a replacement for exact-head CI.

All owned browser/database/service/model-discovery processes must have exited
before receipt. Preserve pre-existing PostgreSQL `masd-v106-check-9cca3afe6073` and
`masd-v106-context-package-pg-e53f9c` and unrelated processes; inspect names/status
without credentials or retained data. Final observations and all worktree states
are recorded in the receipt. Do not infer global inactivity.

Carry forward every original obligation in the manifest and accepted R1.1b/R1.2a/
R1.2b handoffs: retained identity/access/recovery, native accessibility/spoken AT,
second retained account, broader browsers, provider/rollback/pre-icon/history,
dependency override, branch protection, independent review, manual merge/post-merge
and G5 acceptance. No obligation was closed or waived. Historical Orchestrator
c68f207 remains quarantined and unchanged. No next-cycle CAS/OBS/SDE activation,
paid request, real-cloud action, protected identity/data mutation, new repository,
delivery run, merge or deployment occurred.

After successful final receipt, the next eligible separately launched stage is
G3-R3, following preserved original dependency criteria. The ready prompt is
`G3_R3_CONTINUATION_PROMPT.md`. Reconcile exact live state before using it; no stale
preparation inherits qualification. Stop here after G3-R2 qualification.
