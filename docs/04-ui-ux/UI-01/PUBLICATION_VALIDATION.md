# M3.1B.4B publication validation

Date: 2026-11-28 (America/Chicago). Documentation/artifact publication only.

## Baseline and reconciliation

Origin: https://github.com/swapnilpuri/MultiAgentSoftwareDelivery. Fetched main: `261d5f3` (PR #29). Branch: `docs/m3.1b4b-ui01-v04-reconciliation`. Original tracked tree matched main; pre-existing untracked `out/` preserved. Source extraction was read-only throughout.

Source inventory: 97 files; 51 identical, 8 changed and 38 new against main. Seven changed specifications add overlays to unchanged baseline prose; supplied historical copies exactly matched main before relative-link rebasing. The old publication prompt and manifest are archived. Historical image/reference bytes are preserved; new approved images and session history are additive. Historical document relative links are rebased for their archive location; original bytes remain in Git main and the source inventory. No newer conflicting tracked changes were found.

The legacy source manifest contains 73 entries: 50 exact extracted matches, 8 changed documents and 15 context files absent from the extraction. It predates this package and is retained at `historical/ARTIFACT_MANIFEST.md`; it is not a current v0.4 integrity claim. A complete extracted source inventory and current publication manifest replace that role.

## Approval and boundaries

The human explicitly stated M3.1B.4A visual review and v0.4 reconciliation package approval in the supplied M3.1B.4B instructions. [Decision provenance](DESIGN_DECISION_LOG.md#publication-approval-provenance) records the scope. Source draft/pending labels are retained as historical evidence. Functional/technical contracts remain unverified; all 21 issue IDs remain open/new/deferred and unassigned. No application code, APIs, migrations, services, deployment or M3.2 work is included.

## Validation evidence

- ZIP-level integrity: NOT PERFORMED; the supplied extraction was used as instructed.
- Required publication files: all 14 supplied.
- Primary coverage: 14 identifiers and 15 screen images (WF-007A/B).
- Primary SHA-256 and PNG header dimensions: 15/15 match the revision manifest.
- WF-008-014: approved variants match existing v0.3 image bytes.
- Full PNG decoding: 68/68 PASS. Existing wireframe files: 47/47 byte-identical to fetched main. Source inventory: 97/97 PASS. Relative link targets: 132/132 PASS. Repository gate `uv run --frozen python -m scripts.check`: PASS (governance, Ruff lint/format, mypy, 46 tests, secret scan with 0 findings, dependency audit with no known vulnerabilities). Source standards pins match the located AIEngineeringStandardProject files. Current publication manifest is generated after this record and checked before commit.
- Duplicate images are intentional retained v0.3 variants; historical/session assets are nonprimary.
- No current API/runtime/browser behavior or independent visual acceptance test is claimed.

## Publication and external review checkpoint

PR: https://github.com/swapnilpuri/MultiAgentSoftwareDelivery/pull/30. Initial publication commit: `2f3af67c836e76d9a796a74c7057d4436eb5de7c`. All 117 committed manifest entries verified. Three Markdown fragments checked with no errors. Reconciled the shell overlay's ambiguous no-project sentence with UI01-011-01: project-dependent entries prompt for selection when no project is selected.

At this checkpoint, GitHub `validate` is in progress; final current-head result must be observed on the PR. Sourcery review is SKIPPED because the account exhausted its weekly review budget (reported by the bot on PR #30); this is not a passed review. Submitted reviews: none. Review threads: none. No actionable findings were present at inspection. Independent human review remains required. No auto-merge.
