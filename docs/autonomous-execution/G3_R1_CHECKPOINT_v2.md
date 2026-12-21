# G3-R1 checkpoint v2 — frozen candidates published, qualification pending

Observed 2026-12-17, 12:36 CST. Supersedes v1's active qualification state while
retaining its recovery inventory, historical failures, limitations and obligations.
This is not stage completion. Execute G3-R1 only and stop at its boundary.

Source's security screen passed with zero findings. The corrected migration tests
passed on PostgreSQL (last two corrections: 2 passed) and SQLite (22 focused passed,
153 deselected). Full canonical PostgreSQL regression is still active in session
85055, now beyond the original failure point with no observed failure markers.
Ruff, format and strict mypy passed (188 sources). Its eventual full result and
owned cleanup must be collected before qualification.

To run mandatory remote CI alongside this long local regression, the same frozen
Source bytes were committed and published to the existing draft branch. Exclusive
precommit file inventory proves all 425 Git-visible file hashes remained unchanged
across the Git identity change. No test/runtime source was edited under the reader.
This draft publication is not a local-gate pass or review-readiness claim. It is
the bounded CI candidate; both local and remote gates remain mandatory.

| Candidate | Exact head | Mandatory exact-head CI |
| --- | --- | --- |
| Source #18 | 36b53af85c94ba7a015bbff6d97d00c13d42c46c | 50127899453 active |
| Contracts #17 | e445d762d3fb12107a8277d6ad6e72a2a875c8fd | 50125446004 succeeded; job154558429499, exact checkout/assertion, 196 tests, 67 documents/SSE, security/audit |
| Web #30 | 31e1f95063907e8dec518c5884d547928d1b1f56 | Push50125246103 and PR50125260764 active; both required |
| Infrastructure #15 | 0d01ba2ac29e237a4abcbf1de27739213867a030 | 50124692423 succeeded; job154555817534, exact checkout/assertion, 172 Linux tests and 20 Java tests, security/audit/image |

Central parent checkpoint a2f7323 is local only. Its updated full gate passed:
100 tests, baseline/design guard, Ruff/format, seven typed sources, zero secrets and
clean audit. Final Central documentation head still requires its own publication
and exact-head CI. Agent, Gateway and runtime Orchestrator remain unchanged at v1's
qualified pins. No completed unchanged-head CI was rerun.

Canonical readiness native proof passed 3/3 browsers; roadmap 3/3 and authority 3/3
compatibility flows also passed. Capture/log/runtime hashes and all original proof
versions remain preserved. The canonical Source/Web runtime fingerprints match the
recovered native02/native03 bytes. Actual Source/PostgreSQL and native Git are used;
identity/reasoning remain engineering fixtures, not native OIDC or semantic acceptance.

All 25 existing v106 worktrees were subsequently inventoried read-only in
`artifacts/g3-r1-all-worktree-inventory-01.json`. Stale preparations remain preserved;
none gained publication authority. The initial raw-byte recovery backup remains
`artifacts/g3-r1-recovery-01`. Source's frozen file inventory is
`artifacts/g3-r1-source-frozen-precommit-files.json`. Exact pin equality across all
three Source0.63 contract copies was verified. Stage scheduling retains all 35 FPA
IDs and all broader normative source sections. No package credit is assigned.

`G3_R2_CONTINUATION_PROMPT.md` is prepared for the next session, conditional on
successful G3-R1 qualification. Preparing it does not execute any G3-R2 work.
Next within this stage: collect Source full gate and owning CI, collect both Web
runs, record all mandatory job steps/logs, finish Central final gate/publication/CI,
persist final checkpoint and stop. Independent formal review and all historical,
protected-action, post-merge and G5 consolidated acceptance obligations remain open.
