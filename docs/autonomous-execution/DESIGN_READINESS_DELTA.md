# Design readiness reconciliation for the next eligible scope

The subsequent DESIGN_READINESS_EVIDENCE_MATRIX.md maps the exact approved WF-025
twelve AE_CHECKS and manual note/attestation semantics to current Source behavior.
It identifies concrete migration/integration category evidence and ADR disposition
review gaps without inventing a new approval domain or claiming acceptance.

The approved WF-025 register and FPA-REQ-002–005 require current approved source
assessment, source-workspace links, evidence review and immutable consolidated
approval. Master sections6.3/6.11/6.12 remain the governing product scope. This note
records implementation evidence and gaps; it grants no new architecture or acceptance.

Current Source61cd461 already owns this lifecycle. `design_sources.current_sources`
checks project ownership, current approved requirement/architecture revisions and
hashes; `readiness_findings` preserves approval while blocking unresolved mandatory
source gaps. `ux_schema.findings` checks requirement-to-page/nonvisual dispositions,
retained wireframe sources/states, review notes, acceptance plan and open decisions.
`ux.view` derives current readiness from those exact sources and a matching immutable
`UXRevision`/`UXCommand` consolidated-design approval. `roadmap.decide` refuses current
source findings. Execution authority continues to bind the approved design/manifest/
policy and does not originate from a browser readiness label.

Current Web already contains a Design Readiness Center inside UX Studio, with bound
requirements/architecture links, exact revision/hash inspection, source findings,
approver acknowledgement and durable decision history. Planning and execution
authority link to that workspace. A second approval domain or duplicate center is
not justified by the absence of a separately named route.

Remaining qualification must map WF-025's twelve checks to actual Source evidence:
scope, FR/NFR, acceptance criteria, architecture, ADRs, wireframes, traceability,
security, data/migration, integration dependencies, outstanding product decisions
and integrated acceptance plan. A category-specific review cannot be invented from
a generic green readiness label. Check retained source/decision notes and real
upstream browser flows; distinguish structural checks, recorded owner review and
independent semantic assessment. Where a required category lacks retained evidence,
extend the existing Source-owned lifecycle with bounded explicit evidence and hash
binding; preserve old approvals/history and fail closed on changed source.

Before claiming complete G3/G4 readiness, exercise missing/unapproved/stale source,
unknown mappings, open ADR/decision, foreign project/account, uncertain approval
reconciliation and restart without duplicate writes. Reuse existing immutable UX
history and conditional owner decisions. Do not infer full workflow qualification
from actual15, whose planning/identity are labelled engineering fixtures. Broader
release/operations, cross-revision carry-forward, native accessibility, historical
obligations, independent review and G5 acceptance remain separate outstanding scope.

Continue the current artifact-inspection Source gate/promotion/own CI first while
performing independent read-only reconciliation. Then close demonstrated gaps in
dependency order under the existing master, without routine owner interruptions.

Existing regression names support this reconciliation: Source test_ux_design covers
idempotent exact-source approval/no execution, incomplete and changed source,
owner/tenant/CSRF/key boundaries, mandatory traceability/open decisions, immutable
history/populated rollback, concurrent revisions and stale cross-project references.
Web ux-studio tests cover exact version/revision/hash approval, uncertain save
reconciliation, concurrent edits, identity/permission changes, delayed imports and
history reads, and no redundant approval from a read-only viewer. These are existing
tests being covered by owning gates; their names alone are not new execution evidence.
