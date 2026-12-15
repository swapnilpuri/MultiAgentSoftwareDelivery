# Recovery checkpoint — owner v1.0.6

Status: corrected baseline established; implementation continues at G2. This is
an engineering recovery checkpoint, not a G2 acceptance or project completion.

Central base: `04a36099d394434c3cf86dfd5f5c8f86186cec65`.
Branch: `docs/fpae-v106-baseline` in `fpae-v106-central`.
The checkpoint commit is obtained with `git rev-parse HEAD`; do not substitute
that engineering commit for any of the seven approved starting main commits in
`approved-baseline-v1.0.6.json`.

All seven remote main references were revalidated against the exact owner list
before this recovery. The quarantined reference was unchanged and its run
49470073806 remained completed/cancelled. No CI was initiated for that repository.

Completed recovery work: retained the four authority documents, both supplied
drafts and the superseded working manifest; imported 109 accepted design files
without byte changes; pinned 37 earlier specification/design sources and three
complete accepted handoffs; retained 167 namespaced legacy IDs and all 35 FPA
traceability rows; reset all 14 dependency packages to unqualified status; mapped
the baseline, continuation and phased monitoring enhancements without duplicating
canonical product IDs. Each package inherits the full earlier source inventory
pending source-by-source reconciliation. Historical code has no completion credit.

The process guard validates owner authority, exact repository identities,
checkpoint/source/design integrity, requirement coverage, package DAG and
protected restrictions. Action checks validate owning worktree, origin, feature
branch and ancestry. External action checks additionally require a clean exact
head and unchanged approved remote main. This does not replace service-side
authority enforcement, required independent review, CI or human protected gates.

Verification on the checkpoint source: full `python -m scripts.check` passed
with **79 tests**, Ruff lint/format, strict mypy, governance and baseline checks,
zero secret findings and no known dependency vulnerabilities. Tooling used the
existing `fpae-g1-central/.venv` only; no historical implementation was inherited.
An initial sandbox pytest temp-directory failure was resolved by running the
same checks in the authorized execution context. Immutable prototype scripts are
style-excluded solely within the retained design directory; all design bytes
remain integrity-checked and secret-scanned. Reviewed checksum field handling
has explicit tests that credentials and unrelated fields remain detectable.

Remaining gaps: original supplemental AEP prompt/monitor HTML unavailable in the
inspected sources; no new Orchestrator remote authorization; no new independent
CI/review or G2–G4 completion evidence. All original historical limitations,
including identity, retained-user, accessibility, browser, rollback and future
branch-protection obligations remain open unless explicitly closed by preserved
accepted evidence. Paid-provider behavior is unverified and no calls are authorized.

Immediate continuation: create owning worktrees from the seven exact approved
commits as needed; implement fresh application-level execution authority and a
clean independent local Temporal worker with fail-closed dispatch. Preserve the
quarantined repo and all original dirty worktrees. Continue toward the first real
application-originated delivery/recovery workflow and evidence-based progress.
Do not stop for a routine review of this checkpoint. See `README.md` for resume
commands and protected boundaries.

## Continuation — fresh policy draft slice

Fresh local candidates: Contracts `f5c6842` (129 tests, 24 validated OpenAPI
documents), Project Service `cc3331a` (499 PostgreSQL tests passed, two opt-in
live-provider skips), Web `0050278` (453 Angular plus 41 governance tests).
All required local quality/security gates passed. Service browser-fixture support
was also checked with strict mypy (64 source files). The actual Angular/API/
PostgreSQL policy save, reload and concurrent-edit conflict passed Chromium,
Firefox and WebKit, including desktop/phone light/dark captures. No application
API was intercepted; the unused model catalog used deterministic test metadata.
The three 0.33.0 contract copies are byte-identical. Source Git blobs will have
LF normalization on publication; compare Git blobs when verifying exact commits.

This slice provides versioned bounded policy drafts only. It grants no authority,
verifies no target repository baseline and dispatches no work. No full canonical
package completion credit is assigned. Policy history is append-only in the API
and database; empty-schema rollback remains possible and populated policy history
is retained. Initial integration regressions were corrected and all executed
reruns passed. All historical acceptance obligations remain in force.

Next: clean independent local Orchestrator foundation, then actual application
readiness/roadmap binding, trusted baseline verification and scoped execution
grant/dispatch. Independent CI/review and Docker build evidence remain pending;
continue eligible local work while preserving mandatory protected gates.

## Continuation — independent local Orchestrator and CI portability

The new local Orchestrator root is
`d4585e9a93d0fe063fb9e36e12fffd37013aa093`, branch
`feat/fpae-v106-foundation`, directory `fpae-v106-orchestrator`, with no remote
and exactly one independent root. Its approved standards/dependency bootstrap
passed 14 governance tests, lint/types, secret scan and dependency audit; no
runtime implementation is accepted. Baseline revision 2 records this local-only
root under the existing owner authorization. The seven approved main commits
are unchanged. The guard's `--role local-orchestrator` rejects publication,
remote configuration, historical roots and branch substitution.

Draft PRs: Central #36, Contracts #17, Project Service #18, Web #30. All remain
drafts and unmerged. Central CI run 49480279027 on `06b9fed` failed because three
native workspace tests assumed the owner's worktree directory existed on the
Linux runner. The tests now create disposable Git repositories on either OS;
real authority/design/source integrity remains checked by the mandatory gate.
Additional tests reject wrong branches/remotes and local Orchestrator publication.
The corrected local full gate passes **84 tests**, lint/format/types, governance,
zero secret findings and clean dependency audit. Successor CI is still pending.
No required test was skipped to resolve the CI failure.
