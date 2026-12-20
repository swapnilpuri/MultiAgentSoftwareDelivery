# G3-R4-C3 remaining work matrix v1

C3 consolidates all unfinished G3 engineering. Its frozen inventory is `G3_REQUIREMENTS_COVERAGE_v4.json`; original criteria, historical evidence, G1/G2 and C2 exact-head qualification remain binding.

| Inventory | Engineering verified | Total | Remaining |
| --- | ---: | ---: | ---: |
| requirements | 1 | 35 | 34 |
| legacy requirements | 0 | 167 | 167 |
| legacy sources | 0 | 37 | 37 |
| packages | 0 | 14 | 14 |
| historical obligations | 0 | 16 | 16 |
| g3 exit criteria | 0 | 9 | 9 |

The 35 FPA IDs and 167 legacy IDs form 202 declared requirement IDs. The 37 whole normative sources, 14 original packages, 16 historical obligations and nine G3 criteria are tracked independently because they overlap these IDs. Formal package acceptance remains 0/14 pending G5.

## Internal work packages

| Work package | Scope | Dependencies | Measurable exit |
| --- | --- | --- | --- |
| C3-01 | Authenticated customer, persistent backend and independent criterion oracle | Entry recovery | Independent pre-tool scoped recipe, actual authenticated owner/other/anonymous/spoof denial, durable external backend replacement and exact receipt custody; unsupported findings remain open whenever evidence is inadequate. |
| C3-02 | QA-only re-verification, independent findings and conformance | C3-01 | Actual current-scope verification of the same immutable successful candidate with preserved original findings, separate verifier, bounded reserved authority, resolved or explicitly open semantic findings and nonfunctional/conformance evidence. |
| C3-03 | Durable acceptance, release and rollback | C3-02 | Owner-scoped evidence-bound decisions and candidate history, local environment promotion and rollback verification, stale/failed evidence denial and manual production/merge boundary preserved. |
| C3-04 | Operations and continuous improvement | C3-03 | Release-linked observations, objectives, incident triage, approved remediation, verified recovery and approved planning handoff with durable audit and no implicit external effects. |
| C3-05 | Coding adapter, context management and unknown-effect safety | Entry recovery | Actual permitted Codex and Claude CLI capability-specific execution, bounded context and tool scope, cancellation and uncertain-outcome reconciliation, failures retained. |
| C3-06 | Cross-service orchestration, policy, monitoring and intervention | C3-05 | Actual Guided/Batched/Project scope, multi-item owner decisions, external prerequisite evidence, dependency impact/reuse, resource ceilings and restart/recovery with exact receipts. |
| C3-07 | Legacy and full normative-source functional conformance | Entry recovery | Every ID and uncoded normative criterion assessed against exact source and runtime evidence; fix gaps, preserve accepted UI and accessibility, and retain protected external obligations. |
| C3-08 | Consolidated actual application-originated lifecycle and G3 qualification | C3-01, C3-02, C3-03, C3-04, C3-05, C3-06, C3-07 | Actual application-originated discovery through local release and operations with independent evidence, nine G3 criteria verified, all mandatory owning CI at exact heads, historical and G5 decisions preserved. |

## Original G3 exit criteria

| Criterion | Status | Outstanding condition | Work packages |
| --- | --- | --- | --- |
| all_remaining_approved_functional_requirements | partial | Independent QA/criterion, acceptance/release/operations and legacy coverage incomplete. | C3-01, C3-02, C3-03, C3-04, C3-05, C3-06, C3-07, C3-08 |
| frontend_implementation | partial | Missing durable release/operations product workflows and full cumulative feature qualification. | C3-03, C3-04, C3-06, C3-07 |
| backend_implementation | partial | Independent criterion/defect/acceptance/release/operations records incomplete. | C3-01, C3-02, C3-03, C3-04, C3-06 |
| agent_orchestration | partial | Broader approved agent-role/product workflows remain unverified. | C3-02, C3-05, C3-06, C3-08 |
| coding_agent_execution | partial | Retained Codex/Claude CLI capability/context obligations remain open. | C3-05, C3-08 |
| cross_service_integration | partial | Full application-originated discovery-to-release/operations path absent. | C3-06, C3-08 |
| durable_execution_and_recovery | partial | Broader unknown external outcome/adapter classes not generalized. | C3-01, C3-05, C3-06, C3-08 |
| human_intervention | partial | Actual multi-item lifecycle, generalized external-dependency and broader exception classes incomplete. | C3-06, C3-08 |
| acceptance_workflows | partial | Independent criterion adequacy and durable acceptance/release/operations workflows incomplete. | C3-01, C3-02, C3-03, C3-04, C3-08 |

## FPA requirement gaps

| Requirement | Current gap | Work packages | Required evidence |
| --- | --- | --- | --- |
| FPA-REQ-001 | Full three-mode cumulative application lifecycle remains unverified. | C3-06, C3-08 | Mode selected and explicitly authorized; Guided one package, Batch selected limit, Project all eligible; mandatory gates persist |
| FPA-REQ-002 | Complete original discovery and broader source-by-source functional adequacy remains unverified. | C3-07, C3-08 | Incomplete/unapproved prerequisites disable consolidated approval/start; links to source workspaces |
| FPA-REQ-003 | Content adequacy and complete implementation conformance remain separate. | C3-02, C3-07 | Manual review requires artifact note and explicit acknowledgment; open ADRs remain blocking |
| FPA-REQ-004 | Whole-product semantic adequacy is not established by source freshness. | C3-06, C3-07 | Approval records snapshot; changed source or material revision stales execution authority |
| FPA-REQ-005 | All legacy UX behavior and native accessibility are not fully qualified. | C3-07 | Missing approved architecture or incomplete/unknown requirement mappings block bundle; owner may review all current interactive sources at once |
| FPA-REQ-006 | No unrestricted tool, release, deployment or semantic acceptance authority. | C3-06 | Explicit owner scope acknowledgment; immutable design/manifest/policy binding; changes require authorization |
| FPA-REQ-007 | Retained CLI capabilities and complete agent-management product workflow remain incomplete. | C3-05, C3-06 | No protected branch; each package allowed repo and implementation role; reviewer excluded from implementation |
| FPA-REQ-008 | Generalized cost accounting and full policy/resource presentation remain incomplete. | C3-05, C3-06 | Pause before resource ceiling; enforced mandatory CI/test/security/review; protected data/deploy forbidden |
| FPA-REQ-009 | Paid provider evidence remains forbidden/unverified; no zero-cost measurement invented. | C3-05, C3-06 | Local default $0; simulated cloud requires allowed cloud model and positive cap; no real provider request |
| FPA-REQ-010 | Complete original tree interactions and every legacy package need criterion-level qualification. | C3-07 | Original source intact and navigable; new manifest does not replace tree or execute tracking parents |
| FPA-REQ-011 | Generalized external prerequisite decisions are not established by internal ordering. | C3-06 | Approved task per package, graph acyclic, predecessor verified, bounded concurrency/repository lease |
| FPA-REQ-012 | Cross-revision artifact reuse and broader replanning lifecycle remain unverified. | C3-06 | Routine schedule recompute no authority expansion; material approval invalidates affected evidence only |
| FPA-REQ-013 | Tool liveness, CI/repository-wide monitor coverage, cost and ETA remain incomplete or unavailable. | C3-06 | Monitor package, agent, test/CI/security, checkpoint, branch, cost, gate states and timeline |
| FPA-REQ-014 | Revocation does not by itself prove active-tool cessation for every adapter. | C3-05, C3-06 | Start requires current scope; pause checkpoints; resume retains verified work; cancel stops future scheduling |
| FPA-REQ-015 | Broader independent findings/defect-class correction remains incomplete. | C3-02, C3-05, C3-06 | Failed verification retry allowed in scope; uncertain result blocks until reconciliation |
| FPA-REQ-016 | Broader exception classes and actual multi-item whole-lifecycle cases remain unqualified. | C3-06 | Blocked descendants wait; unrelated authorized branches continue; nonblocking issue visible |
| FPA-REQ-017 | Runtime metadata doubles in grouped Source tests; no actual positive multi-item end-to-end proof. | C3-06 | Select multiple compatible exceptions; one explicit rationale recorded individually; incompatible group blocked |
| FPA-REQ-018 | Complete intervention taxonomy is not inferred from the bounded functional-failure case. | C3-06 | Retry cannot bypass rejected blocking decision; new bounded decision or approved change required |
| FPA-REQ-019 | Generalized evidence-backed external-dependency decisions remain incomplete; unresolved prerequisite stays blocked. | C3-06 | No mandatory dependency bypass; evidence-backed decision or unresolved block |
| FPA-REQ-020 | No generalized external-side-effect exactly-once claim; complete application lifecycle remains partial. | C3-05, C3-06, C3-08 | Interrupted work reconstructed from manifest/authority/checkpoint; verified work not repeated |
| FPA-REQ-021 | All required completed/not-applied effect classes and retained CLI behavior remain unqualified. | C3-05, C3-06 | Unknown outcome blocks; not-applied permits retry, completed permits verification-only without duplicate simulated external action |
| FPA-REQ-022 | Global tool liveness, verified cost/ETA and wider original operations lifecycle are not established. | C3-04, C3-06 | Cross-project ledger opens project-scoped state; fixture projects independently scoped |
| FPA-REQ-023 | Formal independent engineering/product acceptance review remains G5; criterion adequacy incomplete. C2 local process restart retains bounded tmpfs and tests synthetic customer identity access decisions. Genuine authenticated customer and durable external storage, authorized QA-only re-verification of a successful attempt, full semantic adequacy and product release/operations remain open. | C3-01, C3-02, C3-06 | Implementer cannot use independent verifier role; review/acceptance distinct |
| FPA-REQ-024 | Retained Codex/Claude CLI/context obligations remain open; local controller is not CLI qualification. | C3-05 | Adapter choices labeled simulated and validation required; inspect repository/branch/workspace/lease and role |
| FPA-REQ-025 | Independent criterion adequacy, full requirement verification, nonfunctional and conformance findings remain incomplete. C1 booking oracle assessment remains unsupported for storage durability/customer authorization. Semantic-only findings do not bypass original complete functional-failure correction authority. General adequacy/nonfunctional/conformance and full release/operations lifecycle remain open. C2 local process restart retains bounded tmpfs and tests synthetic customer identity access decisions. Genuine authenticated customer and durable external storage, authorized QA-only re-verification of a successful attempt, full semantic adequacy and product release/operations remain open. | C3-01, C3-02, C3-07 | All required packages and mapped criteria verified; independent review, owner acceptance and release separate |
| FPA-REQ-026 | Generalized independent finding/defect-management and affected-evidence lifecycle remain incomplete. C1 booking oracle assessment remains unsupported for storage durability/customer authorization. Semantic-only findings do not bypass original complete functional-failure correction authority. General adequacy/nonfunctional/conformance and full release/operations lifecycle remain open. C2 local process restart retains bounded tmpfs and tests synthetic customer identity access decisions. Genuine authenticated customer and durable external storage, authorized QA-only re-verification of a successful attempt, full semantic adequacy and product release/operations remain open. | C3-01, C3-02 | Affected evidence invalidated; eligible in-scope correction automatically scheduled; new independent review required |
| FPA-REQ-027 | Read-only preparation only; durable acceptance/release/rollback/operations workflows remain incomplete. No human acceptance claimed. C1 booking oracle assessment remains unsupported for storage durability/customer authorization. Semantic-only findings do not bypass original complete functional-failure correction authority. General adequacy/nonfunctional/conformance and full release/operations lifecycle remain open. C2 local process restart retains bounded tmpfs and tests synthetic customer identity access decisions. Genuine authenticated customer and durable external storage, authorized QA-only re-verification of a successful attempt, full semantic adequacy and product release/operations remain open. | C3-02, C3-03, C3-04, C3-08 | CI alone insufficient; reviewed reference evidence and explicit owner authorization; no actual merge/deploy |
| FPA-REQ-028 | Exact reviewed-reference manual merge evidence remains a future mandatory decision. | C3-03, C3-08 | No simulated commit when checkpoint authority disabled; manual reviewed reference required |
| FPA-REQ-029 | Positive cross-revision reuse and every controlled-change domain remain unqualified. | C3-06 | Requirements, repos, work, dependents and checkpoints impact; approval stales authority; unaffected evidence retained |
| FPA-REQ-030 | Complete legacy source-by-source behavior and retained identity/accessibility obligations remain open. | C3-07 | Baseline checksum verified and original source retained except additive loader/readme; original routes render |
| FPA-REQ-031 | All new and retained views/native spoken accessibility and full responsive appearance qualification remain incomplete. C1 booking oracle assessment remains unsupported for storage durability/customer authorization. Semantic-only findings do not bypass original complete functional-failure correction authority. General adequacy/nonfunctional/conformance and full release/operations lifecycle remain open. C2 local process restart retains bounded tmpfs and tests synthetic customer identity access decisions. Genuine authenticated customer and durable external storage, authorized QA-only re-verification of a successful attempt, full semantic adequacy and product release/operations remain open. | C3-02, C3-07 | New views render at desktop/mobile, scoped System/Light/Dark preview, labels/focus and accessible controls |
| FPA-REQ-032 | Design archive acceptance does not establish complete implemented application delivery. | C3-07, C3-08 | ZIP contains primary source, original assets, documentation, register, evidence and test harness |
| FPA-REQ-033 | Formal review, protected decisions and historical restrictions remain open and binding. | C3-07, C3-08 | No production repository changes, no actual merge/deployment, paid provider or protected data; pending gates explicitly preserved |
| FPA-REQ-034 | Complete export/history product coverage and every historical obligation remain open. C1 booking oracle assessment remains unsupported for storage durability/customer authorization. Semantic-only findings do not bypass original complete functional-failure correction authority. General adequacy/nonfunctional/conformance and full release/operations lifecycle remain open. C2 local process restart retains bounded tmpfs and tests synthetic customer identity access decisions. Genuine authenticated customer and durable external storage, authorized QA-only re-verification of a successful attempt, full semantic adequacy and product release/operations remain open. | C3-02, C3-04, C3-07 | Superseded policies/design and acceptance evidence remain in history; exceptions and revisions inspectable/exported |
| FPA-REQ-035 | Design acceptance gives no implementation, engineering closure or human product acceptance credit. | C3-08 | All enhanced screens delivered together; final Codex prompt deferred until accepted |

The machine-readable matrix retains all 167 legacy references and their original source lines, all normative source sections, each package criterion, and individual historical obligations. Conformance gaps require source-by-source engineering disposition before qualification. Existing protected actions and formal owner acceptance require their original authority. No unresolved mandatory engineering criteria transfer to G4.
