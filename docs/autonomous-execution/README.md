# MASD autonomous engineering recovery v1.0.6

Status: G1/G2 engineering qualification retained; G3 functional integration in
progress; G4/G5 pending. Execute only the explicitly launched scheduling stage.
Prior G3-R1/R2/R3/R4 bounded qualification is preserved at its exact receipts.
Current C1 qualification is controlled by `G3_R4_C1_CHECKPOINT_v6.md` and the
append-only `g3-r4-c1-final-qualification.json` receipt under workspace artifacts.
Read `STAGED_EXECUTION_PLAN_v5.json`, coverage v2 and the canonical manifest.
Missing/failed/stale evidence blocks qualification. Stop at C1; C2/G4/G5 are not
started. A stage handoff is a session boundary; final
consolidated human acceptance remains G5. Formal package credits remain 0/14.
R1.2b conditional closure and unresolved obligations remain preserved.

Start with `authority/recovery-v1.0.6.md`, `approved-baseline-v1.0.6.json`,
`requirements-inventory.json` and `execution-manifest.json`. These identify all
seven owner-approved main commits, accepted architecture/design, authority,
dependency packages, scope and retained obligations. The complete master and
overlays are retained under `authority/`; read them before acting. Earlier
specifications remain binding where compatible. Section locators and ID mappings
do not narrow full source requirements or turn historical planning directions
into current authority.

`historical/` preserves the supplied drafts, superseded working manifest and
complete accepted R1.1b/R1.2a/R1.2b handoffs. Their next-action instructions are
historical. Original branches, worktrees, dirty files and evidence remain intact.
The accepted v5 package is retained byte-for-byte under
`../04-ui-ux/approved-v5.0`; its scripts are immutable design evidence and are
excluded only from production Python style checks. All bytes are checked by the
baseline guard and all Git-visible sources remain subject to secret scanning.

## Resume safely

Run from this clean Central worktree on `docs/fpae-v106-baseline`:

```powershell
uv sync --frozen
uv run --frozen python -m scripts.execution_guard
uv run --frozen python -m scripts.execution_guard --role central --action edit
uv run --frozen python -m scripts.check
```

Use the owning repository worktrees/branches declared in the approved baseline,
each descended from its exact approved commit. Before an eligible feature push
or draft PR, run the guard with the role, `--action feature_publish` or `draft_pr`
and `--expected-head` equal to the prepared committed source head. The guard
checks local identity/ancestry and current remote main. A changed main requires
reconciliation; never silently substitute it. The guard is an operational aid,
not a universal command interceptor or product execution authorization service.

The recovery checkpoint intentionally rejects all package completion credit and product
dispatch. Advance the evidence schema and its tests explicitly when newly
qualified evidence is available; never import old progress or switch dispatch
on by changing a manifest flag. Real application authority must be enforced by
owning services and trusted workers.

Current scheduling boundary is G3-R3. Preserve completed engineering work and
existing worktrees; do not restart foundation milestones. Complete mandatory owning
exact-head CI and its final qualification receipt, then stop. G3-R4 becomes eligible
only in a separately launched session after the G3-R3 receipt succeeds and live
heads/dependencies reconcile. `G3_R4_CONTINUATION_PROMPT.md` records that scope.
The versioned plan retains broader integration, actual delivery/recovery and AEP
obligations. Cost/ETA remain unavailable until backed by verified measurements.

The original supplemental AEP prompt and monitor HTML are not accessible in
the local or connected sources inspected. Preserve the reference as AEP-WF-025;
existing WF-025 remains Design Readiness Center. Do not invent an accepted visual
design or let optional cost forecasting delay the integrated workflow.

## Protected boundaries

`swapnilpuri/masd-orchestrator` / `feat/temporal-workflow-foundation` /
`c68f207198830b4faf32a0f4089cd68df35bf251` remains quarantined. Its only recorded
workflow run, 49470073806, is completed/cancelled. Do not push, merge, delete,
repurpose or use it as an implementation parent. The separate
`authority/orchestrator-repository-authorization-2026-12-15.md` explicitly authorized
PRIVATE `swapnilpuri/masd-orchestrator-runtime`, exact initial candidate `805d04e`
and a controlled feature branch. Its initial own-repository CI49677416766 passed.
This scoped exception is pinned by the guard and does not authorize any other
repository creation, paid providers, protected merges, identity/data changes or
production deployment. The original seven approved mains are unchanged; a new
feature publication is not architecture or product acceptance.

Continue eligible G2â€“G4 work without routine owner approval. Keep mandatory CI,
exact-head independent verification, manual merge, branch-protection and
deployment gates. Stop affected work only at a genuine material, protected,
environment or mandatory human gate, or final consolidated G5 acceptance.
