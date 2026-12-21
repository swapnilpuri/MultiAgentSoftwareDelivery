# Explicit readiness category evidence — unpublished preparation

Approved scope is the existing WF-025 readiness lifecycle and master section6.3.
The twelve checks combine structural current-source assessment and six explicit
review categories: ADR dispositions, security, data/migration, integration/external
gates, outstanding product decisions and integrated acceptance plan. This extends
the existing consolidated UX approval domain; it introduces no scheduler or service.

Source retains immutable design_readiness_reviews and design_approval_reviews. An
owner review records bounded notes and attestations against an exact UX revision,
content hash and Source-owned PRD/architecture binding. Recording evidence neither
approves design nor authorizes execution. The existing UXCommand consolidated
decision is bound to the exact review ID/hash through an append-only association.
Only a current authorized human approver can issue the decision. The old approval
history and UX hashes remain unchanged; old approvals without evidence remain
inspectable but do not silently satisfy fresh readiness. Existing architecture
revision approval's effective ADR statuses remain authoritative and unmodified.

New cookie-scoped readiness review/decision endpoints and exact-request recovery
GETs are additive Source0.63 interfaces. Prior paths/components remain unchanged.
Legacy approved-decision writes cannot bypass evidence requirements; historical
exact-key replay and changes-requested/rejected decisions remain retained. Review
creation and approval are distinct idempotent commands. A committed response lost
in transport is reconciled by its exact key or retried with identical content/key.
Missing or foreign evidence, changed revisions/hashes, inconsistent retained records,
unreviewed categories and blank notes fail closed. Reads issue no new authority.

Migration0038 adds only two evidence tables and immutable database triggers. Existing
UX revision/command tables are untouched. Populated downgrade refuses before DDL;
empty additive rollback/re-upgrade preserves old approval and source bytes. Only
owned disposable test databases have received this migration. Retained-data and
deployment authorization remain separate protected boundaries.

Web begins with six unchecked categories and empty notes, validates exact Source
content/binding hashes, and requires an explicit consolidated acknowledgement after
recording evidence. Category edits invalidate the prepared review; design/account/
tenant/project changes discard stale responses. Unknown outcomes retain the exact
prepared body/key; no duplicate approval, inferred semantic review or tool start.
The three-browser scenario uses fixture reasoning and identity with actual Source
APIs and PostgreSQL. It is not native OIDC or independent semantic/product acceptance.

Current exact heads, gate counts, active readers and limitations are in
RECOVERY_CHECKPOINT.md. Source whole successor gate, native proof, independent
Contracts completion, clean promotion and each owning exact-head CI remain separate.
Formal independent review, historical obligations, protected merge/post-merge and
G5 owner acceptance remain mandatory. All package completion credits remain false.
