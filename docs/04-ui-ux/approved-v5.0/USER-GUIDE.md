# MASD v5.0 — Full-Project Autonomous Engineering

**Consolidated user guide and functional review scenarios**  
Design prototype | December 10, 2026 | For consolidated human design acceptance

## 1. What this package contains

This is an additive enhancement of the exact accepted `MASD-wireframes-v4.2-WF024.zip`. Its original SHA-256 was verified as `87377298834d394f23f50112a01a92649db37c9c9dad6d17f818c4ac0e2f8299`. The source HTML/CSS/JavaScript is the primary design authority. Historical screenshots, acceptance records and source files are retained. Four new wireframe identifiers (WF-025–028) extend the original cumulative inventory. Four additional logical views reuse original workspaces rather than duplicating their domains.

**Every new execution, verification, checkpoint, provider request, price, decision and merge reference is simulated.** No live model, coding agent, GitHub repository, production database, secret, authentication provider, or deployment is connected. Browser storage is a prototype convenience, not a security boundary. Approving an example does not approve MASD or another real project.

The existing accepted v4.2 prototype is not a fully implemented copy of every historical UI-01 screen: it contains five HTML entry points and the shared integrated studios. It does not include a standalone login page or a unique mapping of all older WF-001–014 identifiers. The original bytes are preserved; missing historical artifacts have not been recreated from assumptions. See `WIREFRAME-REGISTER.csv` for the evidence-based inventory and `DESIGN-RECONCILIATION.md` for design decisions, architecture implications and open gates.

## 2. Start the prototype on Windows

1. Extract the **entire** ZIP into a new directory, not over the accepted v4.2 archive or a production source checkout.
2. Open the extracted `MASD-wireframes-v5.0-FPA` folder in VS Code or File Explorer.
3. Open `index.html` in Chrome or Edge. Use the local HTTP option below if your browser restricts file-origin storage, downloads or cross-page handoff. The HTTP option is recommended for review.

```powershell
cd C:\Projects\MASD-wireframes-v5.0-FPA
python -m http.server 8080 --bind 127.0.0.1
```

Then open `http://127.0.0.1:8080/index.html` in Chrome or Edge. Stop the server with Ctrl+C when finished. No Node installation, package installation, compilation or network-connected services are required to use the prototype. Do not point the command at your production repository or expose the local server to the network. A different unused port is fine; keep using the same origin to preserve browser-local demo data. Opening another browser profile or port starts with different storage.

The top-level Home / Projects page has the existing project cards, Create Project and Import Project actions. Click **Open Project →** on HRMS Platform or use the project selector. Open **Design readiness** in the new project dashboard strip. All eight new/enhanced autonomous views are accessible through the project-scoped navigation. **Project Dashboard** returns to the original Overview tab. **Review guide** opens this document. The new views have System, Light and Dark appearance previews; the original v4.2 light content canvas and violet shell retain their original styling.

## 3. What changed in the application

| Screen or workspace | How to open | Main purpose |
|---|---|---|
| Home / Projects (WF-002, historical mapping) | `index.html` | Shows delivery-mode/readiness metadata on cards; original search, sort, filters, grid/list and Create/Import remain. |
| Project Dashboard / shell (WF-004, historical mapping) | Open a project | Adds the five-stage lifecycle summary and autonomous readiness, control and intervention entry points; retains existing project tabs and overview. |
| Discovery & Requirements (WF-017) | Delivery Lifecycle → Discovery / Requirements | Existing project-scoped discovery, draft PRD, requirements and approval; links to consolidated readiness. |
| Architecture (WF-018) | Delivery Lifecycle → Architecture | Existing architecture, ADRs, contracts and traceability; links to controlled design evolution. |
| UX Design (WF-019) | Delivery Lifecycle → UX Design | Existing concept, HTML/CSS/JS previews and individual review; new **Review consolidated wireframe bundle** permits a single explicit review of all mapped screens against current approved architecture. |
| Planning / roadmap (WF-020 / WF-020.1) | Project Planning → Autonomous roadmap & policy | Original arbitrary nested tree, split/merge, deletion, complexity policy, checkpoints and revision history; new dependency-aware execution manifest, repository assignments and execution waves. |
| Development (WF-021) | Delivery Lifecycle → Development → Autonomous execution control | Project-wide scheduling, active packages, safe controls, failure injection, evidence and resource usage. Original per-milestone studio remains available for Guided Delivery and isolated legacy examples. |
| QA (WF-022) | Delivery Lifecycle → QA → Consolidated product acceptance | Original quality studio retained; project-level acceptance requires all verified packages, independent review and explicit owner decisions. |
| Release & Operations (WF-023 / WF-024) | Delivery Lifecycle → Release & Operations | Original release/environment/approval and operations/incident/remediation workflows; links to controlled evolution. No automatic deployment. |
| Design Readiness Center (WF-025, new) | Dashboard → Design readiness | Mandatory design completeness, approval, review evidence and immutable consolidated snapshot. |
| Project Execution Policy (WF-026, new) | Autonomous Engineering → Execution policy | Delivery mode, allowed scope, repositories, roles, adapters, models, budgets, concurrency, mandatory checks and explicit execution authority. |
| Human Intervention Center (WF-027, new) | Dashboard → Human interventions, or global Approvals | Project-scoped decisions and grouped compatible exceptions; audit history and safe resolution. |
| Product Acceptance Studio (WF-028, new) | Autonomous Engineering → Product acceptance | Consolidated traceability, independent findings/corrections, owner acceptance and exact-reference manual merge authorization. |
| Recovery & checkpoints (shared Background Operations / WF-021 view) | Execution Control → Recovery & checkpoints, or global Background Operations | Durable local execution record, interrupted work, checkpoint ledger, handoff reconstruction and uncertain-outcome reconciliation. |
| Controlled Design Evolution (shared WF-018 / WF-020.1 view) | Autonomous Engineering → Design evolution | Impact analysis, owner decision, revision history, stale approval fencing and selective evidence invalidation. |

The original `create.html`, `import.html`, `export.html` and `ux-preview.html` and their JS/CSS files are unchanged. Existing cross-project navigation remains; Background Operations, Approvals and AI Agents additionally show a local execution ledger across loaded projects, with a link into the affected project. The original shell's placeholder views are not represented as new production capabilities.

## 4. Fastest complete review: the isolated engineering example

This scenario is intentionally separate from your existing workspace's local design drafts. It requires no real provider credentials or network access.

1. Open **HRMS Platform → Design readiness**. Confirm that **Approve consolidated design** is disabled when mandatory evidence is incomplete. Click **Load isolated engineering example**. It starts with all readiness checks incomplete. The banner explicitly identifies the isolated example.
2. Click **Complete example evidence**, check the consolidated review acknowledgment, and click **Approve consolidated design**. Inspect the approved snapshot if desired. This records an illustrative design baseline; it does not approve the original project.
3. Open **Autonomous roadmap** → **Prepare execution manifest**. The seven illustrative packages span contracts, service, orchestration, security, web, infrastructure and integrated verification. Observe execution waves, dependency references and allowed repository mappings. Use **Open original milestone tree** to see the existing WF-020.1 tree/decomposition workflow.
4. Open **Execution policy**. The default draft mode is Project Autonomous Delivery, with local-only model, $0 spending, two concurrent agents, feature-branch checkpoint authority and mandatory tests/CI/security/independent review. Review the scope and controls. Check **I authorize only the displayed scope and simulated execution limits** and select **Authorize execution scope**. Inspect the Execution Authority Envelope. This is explicit authorization, not a consent bypass for real provider requests.
5. Open **Execution control** and select **Start authorized scope**. WP-001 starts. Select **Advance simulated work** once; WP-001 verifies and WP-002 and WP-003 run concurrently. Each package can be inspected. The simulator grants at most one concurrent write lease for the same repository/branch. Verify the evidence and checkpoint ledger.
6. Select **Run to next human gate**. With no injected fault, every remaining eligible package executes in dependency order; the run ends at Completed and requires independent review. This deterministic simulation does not perform real asynchronous work.
7. Open **Product acceptance**. Check the requirement-to-package traceability and verification matrix. Enter independent reviewer findings/evidence and click **Record independent acceptance**. The simulated independent verification role is distinct from implementation roles.
8. Check the human acceptance acknowledgment, enter limitations or notes, and click **Accept complete product (demo)**. Review the simulated exact repository references. Check manual merge acknowledgment and click **Authorize manual merge (demo)**. The application must still say no actual merge or deployment occurred.
9. Select **Export consolidated handoff** to download a JSON record with the design, manifest, authorization, package states, exceptions, evidence, checkpoints, decision log, costs and acceptance state.
10. To repeat a scenario, return to **Design readiness → Reset isolated example** and confirm. **Exit example** restores the pre-example local state. Export the isolated record first if you want to keep it. Do not reset browser storage if you need existing v4.2 draft data.

## 5. Functional verification scenarios

Use a fresh isolated example for each independent test unless stated otherwise. The initial four actions are the fast-review steps 1–5 above. A single click of **Advance simulated work** executes a deterministic wave; **Run to next human gate** repeatedly advances it while eligible. New state is saved after each operation.

| Scenario | Review steps | Expected result |
|---|---|---|
| S01 — Missing design prerequisites | Start original project or isolated example without marking evidence complete; inspect policy and control. | Design approval and execution are blocked; row status distinguishes incomplete, not approved and human decision. |
| S02 — Consolidated design approval | Complete all example evidence and explicitly acknowledge. Inspect snapshot. | Immutable design fingerprint and revision are recorded; no execution begins. |
| S03 — Delivery-mode choice | Choose Guided, Batched or Project under Execution policy. In Guided select WP-001 only; in Batched select a dependency-valid subset no larger than the batch limit. | Guided stops after one selected package; Batch stops at its authorized scope; Project runs all eligible authorized packages. No mode bypasses mandatory dependencies. |
| S04 — Scope and authorization | Prepare manifest, inspect policy, attempt authorization with missing repository mapping or a protected branch name; then correct it and acknowledge. | Authorization blocked until constraints and dependency-valid scope are satisfied. Current authority is versioned and inspectable. |
| S05 — Parallel scheduling | Start Project mode; verify WP-001. | WP-002 and WP-003 run in parallel, bounded by concurrency and repository/branch lease. |
| S06 — Blocking exception | At the parallel wave choose **Blocking architecture exception** in Next execution outcome and advance. | One package receives a blocking exception; independent package verifies. Downstream work waits. Review the exception, enter evidence/rationale, select **Authorize bounded in-scope alternative** and confirm. The affected package becomes eligible without expanding architecture authority. |
| S07 — Nonblocking exception | Inject **Nonblocking documentation exception**. | Exception remains visible in the intervention queue and does not prevent unrelated verified work. Review and Defer if appropriate; carried-forward limitations appear in product acceptance. |
| S08 — Consolidated human decision | Create two compatible nonblocking documentation exceptions on successive active waves (do not resolve the first immediately). Open Human interventions, select both and choose **Review selected decision package**. | One compatible group can receive a common decision/rationale with individual decision histories. Incompatible classifications must be reviewed separately. |
| S09 — Reject a blocking decision | Inject a blocking exception, choose Reject with rationale, attempt retry. | Rejected blocking exception remains a gate; retry cannot bypass it. Resolve it through a new bounded decision or approved design change. |
| S10 — Safe pause/resume | While packages are active choose **Pause safely**. Inspect checkpoints, then Resume. | Active work reaches a simulated safe boundary; verified packages are not repeated. Resume requires current authorization. |
| S11 — Safe cancellation | Click **Cancel at safe boundary** and confirm. | Future scheduling stops, completed evidence remains, and no rollback or instant termination of an irreversible operation is implied. Reauthorization/resume controls must respect the saved scope. |
| S12 — Agent failure | Choose **Agent failure / process restart** and advance. Open recovery. | A package becomes Interrupted; handoff includes manifest, scope, dependency, checkpoint, role and repository context. Recover only with current authority. |
| S13 — Context exhaustion | Choose **Agent context exhausted**, advance, then inspect the reconstructed agent handoff and Recover from checkpoint. | New simulated agent reconstructs work from persistent records, not a manually written continuation prompt. Previously verified work remains verified. |
| S14 — Process restart | In Recovery choose **Simulate process restart**, confirm, inspect state. | Active agents become Interrupted at a safe simulated boundary, cache reloads from saved storage, and recovery is available. Locally close/reopen the same HTTP origin to manually verify real browser persistence. |
| S15 — Uncertain external operation | Inject **Uncertain external operation**. Open recovery or the intervention queue. | No blind retry. Choose Reconcile: not applied, or Reconcile: completed and verify with supporting rationale; verification-only recovery avoids replaying the simulated external action. Defer/clarification keeps it blocked. |
| S16 — Mandatory dependency gate | Inject **Mandatory dependency gate**; inspect queue and dependent packages. | Dependency remains blocked until evidence-backed human decision; unrelated eligible packages can continue. |
| S17 — Automated verification failure | With automatic correction enabled, inject **Automated verification failure**. | Failed test/CI evidence is recorded and correction automatically queued. A later successful wave verifies the corrected package without repeated approval. With automatic correction disabled, a failed package waits for explicit retry within authority. |
| S18 — Independent-review correction | Complete all packages; at Product acceptance choose affected work package(s), enter finding, select **Record findings / request correction**. | Affected/dependent evidence is invalidated; in-scope routine corrections run without a new authorization if the policy allows. Unaffected evidence remains. New independent acceptance is needed. |
| S19 — Controlled design evolution | Complete or pause execution; select a material Wireframes/Architecture/Requirements change, describe it, choose WP-005, Analyze impact, enter rationale and approve. | WP-005, WP-006 and WP-007 evidence is invalidated; unrelated verified WP-001–004 retained. Design authority becomes stale; owner must reconcile changed sources and reconfirm current design/manifest/policy before resuming. |
| S20 — Resource boundary | Before authorization set duration to one simulated minute; start and advance. Alternatively configure an explicit simulated cloud model and spend cap. | Runtime pauses before exceeding authorized resource limits. Cloud simulation requires positive cap and allowed cloud model; no actual paid request. |
| S21 — Final product acceptance | Complete all packages but do not record independent review. Try owner acceptance. Record reviewer findings/pass and then owner acknowledgment. | Green simulated CI alone is not sufficient; final product acceptance must follow independent acceptance and current evidence. |
| S22 — Manual merge authorization | After acceptance review all simulated current references, acknowledge and authorize manual merge. If automatic checkpoint commits were disabled, supply separately reviewed `manual-demo-...` references first. | No real merge or deployment. Merge authority is tied to current evidence and references; protected branch stays outside autonomous authority. |
| S23 — Project isolation and cross-project monitoring | Load example for HRMS; switch to AgroSphere. Open its readiness. Use global Background Operations / Approvals / AI Agents. | Other fixture project does not inherit HRMS example state. Cross-project ledger identifies each project's scenario and opens the appropriate scoped view. Production isolation requires immutable project IDs and authorization. |
| S24 — Appearance and responsiveness | Change new-view appearance from System to Dark to Light; use browser responsive viewport and keyboard navigation. | New view palette switches; existing violet shell remains. Content stacks and tables scroll on narrow screens. Full manual accessibility and supported-browser acceptance remain required. |

## 6. Review using the existing local design studios (not the isolated example)

For an original or newly created demo project, the new Readiness Center reads existing local workspace approval state instead of trusting the old dashboard's illustrative progress metrics.

- Use WF-017 to generate/review the simulated discovery proposal, create requirements with stable IDs and acceptance criteria, and approve the local requirements baseline. Use WF-018 to record architecture decisions and requirement traceability, resolve ADRs (Accepted or Superseded), and approve a local architecture baseline.
- Use WF-019 to fill screen names, briefs and comma-separated requirement IDs. Every requirement must map to a screen for this prototype's conservative readiness rule. In real product design, an explicitly justified non-UI/not-applicable classification may be needed; that contract is not yet approved. Existing individual wireframe review is available. Alternatively open **Review consolidated wireframe bundle**, expand and interact with each embedded source preview, and acknowledge the complete bundle. This records one local consolidated approval of current screen revisions and retains prior snapshots.
- In Design readiness, **Record review evidence** for security, data, integration, ADR review, outstanding decisions and integrated acceptance plan. Enter an artifact reference/review notes and explicitly confirm no blocking issue remains for that item. These are local human attestations, not automated evidence verification. Resolve missing upstream approvals in their workspaces. Approve the consolidated design once all gates are complete.
- In Planning, create or propose a dependency-aware plan, assign tasks with acceptance criteria, predecessor IDs, agents and estimated effort, and approve the plan against current upstream snapshots. Use the existing tree and 50-service complexity example for decomposition. The new Autonomous roadmap prepares an execution package per approved task, preserves dependencies and tracking milestone references, and requires an allowed repository mapping per package. It does not infer repository mappings from unverified architecture text.
- Set the policy to the actual intended scope and repository names (the defaults are MASD demonstration fixtures). Authorize only the current manifest. Any upstream baseline change or policy revision makes current execution authority stale. A material change is handled through Controlled Design Evolution, not by directly expanding agent permission.

The existing individual-per-milestone execution UI is a historical Guided Delivery workflow. In an authorized Project/Batched run, use the new Control Center. Legacy standalone examples remain independent and their evidence cannot satisfy consolidated acceptance. Likewise the original QA and release prototypes retain their own sample state; the new acceptance screen does not assert real QA/release integration.

## 7. Original workflow regression checks

Open the retained original studios from the Dashboard and use the existing `README.md` and historical `WF-020.1-...-ACCEPTANCE.md`, `WF-022-ACCEPTANCE.md`, `WF-023-ACCEPTANCE.md`, and `WF-024-ACCEPTANCE.md` instructions. Specifically verify:

- Home search, sorting, filters, grid/list, project icon selection during creation, and project-scoped export. The Home page should still offer Create and Import, not global Export Project.
- Original Discovery, Architecture, UX, Planning, QA, Release and Operations tabs; collapsed sidebar and project selector; project-scoped navigation and Back/Continue where applicable.
- WF-020.1: nested roadmap expand/collapse, selected state, scroll, Execution Package, Request Replanning, deletion confirmation, complexity policy, and revision history. The new Autonomous roadmap does not replace that tree.
- WF-024: use its isolated operations scenario to observe a breach, triage, approve simulated remediation, verify recovery only after a new healthy observation, create an improvement and preview its Planning handoff. No change is automatically imported or deployed.

## 8. Evidence and package navigation

| File | Purpose |
|---|---|
| `index.html` | Executable application entry point. |
| `autonomous.js`, `autonomous.css` | New additive project-scoped views, state machine and styling. |
| `README.md` | New quick-start at top; original cumulative documentation retained below. |
| `USER-GUIDE.html`, `USER-GUIDE.md` | This consolidated guide in browser and editable Markdown formats. |
| `DESIGN-RECONCILIATION.md` | Product requirements, architecture impacts, proposed decisions, governance, readiness and limitations. |
| `WIREFRAME-REGISTER.csv` | Existing and new screen mapping, change status, backend implications and scenario links. |
| `REQUIREMENTS-TRACEABILITY.csv` | Requirement IDs mapped to master-prompt sections, workspaces, acceptance criteria and verification status. |
| `FPA-VALIDATION.json`, `test-autonomous.py` | Actual new browser harness results and reproducible test script. |
| `BASELINE-INTEGRITY.json` | Exact baseline checksum and file-by-file retention/changes. |
| `MASTER-PROMPT.md` | The complete revised design-phase master prompt with Section 22. Not a Codex execution prompt. |
| `screenshots/FPA-*.png` | New browser-harness captures; original screenshots retained. |
| `WF-*-ACCEPTANCE.md` | Historical original acceptance records. They remain historical and do not certify the new revision. |

## 9. Validation boundary and consolidated acceptance

The source ZIP checksum was verified. All original JavaScript, CSS, standalone HTML and historical evidence files are preserved byte-for-byte; only the original `index.html` (additive loader references) and `README.md` (new quick-start, historical text retained) are changed. The new behavior is in separate files. JavaScript syntax, ZIP integrity, source references, browser-harness flows and representative desktop/mobile visual layouts were checked. The test record reports **31 passed checks** and zero observed JavaScript page errors in the tested flows.

Direct file and loopback HTTP navigation was blocked by the browser administrator policy of the generation environment. The Chromium harness therefore injects the exact package HTML/CSS/JS and uses mock browser storage; real disk/HTTP navigation, real cross-session storage persistence, cross-browser regression and full accessibility audit remain **manual acceptance items**. The harness verifies simulated reload/rehydration, not actual OS process recovery or server durability. The legacy prototype's production placeholders and limitations remain unchanged. No actual production repository, independent review, CI, model, cloud, secret, data migration, external adapter or security boundary was exercised.

After reviewing the complete package, provide one consolidated list of design feedback or accept the complete revised prototype. No individual wireframe approvals are needed. The next phase is consolidated design/architecture reconciliation and authorization for implementation. **Do not start production implementation or generate the final Codex implementation prompt before consolidated human design acceptance.**
