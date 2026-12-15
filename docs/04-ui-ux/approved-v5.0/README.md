# MASD v5.0 — Full-Project Autonomous Engineering

**Cumulative interactive wireframe design prototype; ready for consolidated human review with documented limitations.**

Open `index.html` in Chrome or Edge, or serve the extracted folder with `python -m http.server 8080 --bind 127.0.0.1` and open `http://127.0.0.1:8080/index.html`. Select HRMS Platform → Design readiness → Load isolated engineering example. Follow [USER-GUIDE.html](USER-GUIDE.html) for the full review, 24 functional scenarios, existing-workspace instructions and validation boundary. No real model, repository, authentication, protected data, CI, merge or deployment operation occurs.

New WF-025–028 and enhanced/shared WF-020.1, WF-021, recovery and controlled evolution views are integrated into the original shell. Original source files and acceptance records are preserved, except `index.html` adds loader references and this README adds the new introduction. See `WIREFRAME-REGISTER.csv`, `REQUIREMENTS-TRACEABILITY.csv`, `DESIGN-RECONCILIATION.md`, `FPA-VALIDATION.json` and `BASELINE-INTEGRITY.json`. Direct navigation was blocked in the generation environment; actual Chromium in-memory harness with exact source and mock storage passed 31 checks. Real browser persistence, full historical regression, cross-browser and accessibility review remain manual acceptance items.

The source archive SHA-256 was verified against the accepted baseline. Original package did not include individually named HTML for all older screen IDs; see register. This is not a production implementation or Codex execution prompt.

---

## Original v4.2 cumulative documentation (retained verbatim)

# MASD WF-003 — Create Project, design revision 1
Open create.html in Chrome or Edge, or open index.html (Dashboard 2.1) and select Home / Projects → Create Project. No installation or server required. All data is simulated.

- AI: load the HRMS example or enter an idea, select provider, consent, generate, review editable sections, optionally refine, save a local draft or explicitly confirm creation.
- Manual: enter name and summary, optionally fill the remaining sections, confirm creation.
- Generation can be interrupted or made to fail; retry fills empty sections and retains edits.
- Attachments and HTTPS links are local reference labels only. No content extraction, network calls, real provider catalog, microphone, or live authentication. Limits are illustrative. Refinement appends a proposed change to recommendations only after acceptance.
- Drafts use localStorage; the one-time handoff to Dashboard uses sessionStorage, subject to browser file-origin storage policies. Use a local HTTP server if your browser blocks file-origin storage (python -m http.server 8080 from this folder). A new project shows an empty-state dashboard rather than fabricated execution metrics. No real project is created. Other dashboard screens retain the earlier sample fixtures.
- Proposed design, not an approved contract or implementation. No repository changes.

## Revision 3 — Project onboarding and UX design workflow
Start at index.html (Home / Projects). Create Project opens the existing WF-003 with AI and manual options. Import Project opens a planned capability preview; WF-015 full design and implementation remain deferred. Open HRMS Platform → Delivery Lifecycle → UX Design to try the six-step workflow. Enter a brief, review the supplied image, record feedback, approve the concept, interact with the sample HTML, review again and export the design record. Revisions record feedback and increment labels but do not regenerate pixels or source. State is in memory per project; export before closing. The sample source is ux-preview.html/css/js, not a generated production design. No coding agent is launched.

Production design requirements: screen-by-screen progression, versioned image and HTML/CSS/JS artifacts, feedback records and explicit human approvals against immutable revisions; reopen invalidates downstream approval. Source is primary implementation reference; image is initial visual direction. Preserve responsive and accessibility requirements, test interactions, attach screenshot comparison and acceptance evidence. Imports must preserve provenance and distinguish verified, inferred, conflicting and unknown findings; never infer acceptance from code alone.

Validation: JavaScript syntax checks passed. Chromium file navigation was blocked by administrator policy in the execution environment; browser interactions and visual fidelity remain unverified.

## Revision 3.1 — Compact Home / Projects
Removed the three onboarding cards. Header actions are Import Project, Export Project, and Create Project. Search and name sorting operate on loaded demonstration projects. Export selects a project and downloads its fixture metadata and milestones as JSON only; production export/import is deferred. No other screens changed. Browser verification not performed for this revision.

## Revision 3.2 — WF-015 Import Existing Project

Open `index.html#home` → **Import Project** to launch `import.html`. The `Import Project` entry point now opens a seven-step interactive, responsive HTML/CSS/JavaScript wireframe rather than a dialog placeholder:

1. Select a representative source scenario or custom project (DeepLearningStudio, AgroSphere, Automated Interview Platform, MASD).
2. Record one or more GitHub repository URLs and a baseline branch; scope is read-only/metadata-only design intent.
3. List or choose project documents; local file names are captured for demonstration, file bytes are not read.
4. Record AI conversations, links and exported filenames, including ChatGPT/Claude/Gemini histories.
5. Review a clearly labeled *simulated* AI-assessment proposal with source classifications.
6. Reconcile evidence, retain verified / inferred / conflicting / unknown classifications, decisions and human notes.
7. Explicitly authorize creating a **local demo project shell**, then open the Dashboard. No actual source contents, approvals, completeness, tests or deployments are inferred.

The workflow has Back/Continue navigation, reversible review steps, example scenarios, validation, a local draft, reset and a review acknowledgement gate. No token collection, live GitHub/OAuth, AI calls, PDF extraction, or source mutation occurs. The example findings are demo fixtures and **must not be treated as verified project facts**, even when the sample classification says Verified. The dashboard imports a local empty-state project rather than fabricating delivery metrics.

**Approved global navigation correction:** Home / Projects now shows **Import Project** and **Create Project** only. **Export Project** has moved into **Project actions ▾** on the selected project's Dashboard; the demo export is still metadata-only JSON. Previously approved project tabs, navigation, UX workflow, and visual design are preserved.

**Design decisions to carry to implementation:** actual GitHub App/OAuth permission gates, source snapshots with immutable revision IDs, document extraction and limits, AI-source access/consent, deduplication across repositories, evidence-linked findings, conflicts and approval reconciliation, incremental rescan, human approval provenance, failure/retry, multi-repo linking, explicit project-shell import, and post-import dashboard readiness. No production contracts are declared in this prototype.

**Smoke checks:** JavaScript syntax validated with Node. Browser pixel and interaction automation were not run for this revision.

## Revision 3.3 — WF-016 Project Export & Portability
Export Project is now directly visible on the selected Dashboard, not hidden in a menu. Home retains Create and Import only. WF-016 offers purpose selection, content selection, inventory and exclusion review, and explicit confirmation/download. The JSON manifest includes only local fixture metadata and optional fixture milestones; requested but unavailable source payloads are identified. Production portable ZIP, integrity verification, re-import, access controls and secret scanning are not implemented. The previous theme is retained (dark violet navigation and light content canvas). Syntax checks passed; browser interaction and visual checks not performed.

## Revision 3.4 — WF-017 AI Discovery & Requirements Studio
From a selected dashboard choose Open in Discovery, or choose Discovery / Requirements from Delivery Lifecycle. WF-017 is integrated into the existing app shell, not a separate global navigation item. It has a conversational discovery workspace, editable proposal and assumptions, source URL and document filename references (10 MB per file), consent-gated simulated generation, failure/cancel/retry, revision activity, a requirements editor with stable IDs, priorities and acceptance criteria, and a separate human review / PRD approval gate. Existing project baselines are not overwritten. Drafts are scoped by fixture project name and stored in sessionStorage; download produces demonstration JSON. Architecture handoff is a preview only. Generated text is deliberately generic fixture content, not a live AI assessment. Existing PRD edits remain after a discovery revision and require renewed review. No live document parsing, URL retrieval, AI calls, durable server jobs, security enforcement or version-controlled publication is implemented. Existing v3.3 shell uses dark violet navigation and light content canvas; retained unchanged. JavaScript syntax and ZIP integrity checked; browser acceptance not performed.

---

## v3.5 · WF-018 Architecture Design Studio (cumulative addition)

**Entry**: Open `index.html`, select a project, choose **Delivery Lifecycle → Architecture** (or the Architecture stage from the dashboard). The established `index.html`, create/import/export pages, WF-017, and UX preview remain included. The Architecture Studio uses `architecture.js` and `architecture.css` within the existing violet design system.

**WF-017 small accepted correction**: its breadcrumb is now `Home / Projects → [Selected Project] → Discovery & Requirements`.

**WF-018 workflow**: Review project scope and WF-017 approved requirements, generate an editable illustrative architecture proposal, compare five architecture patterns, edit service/repo boundaries, adjust scenario-specific technology choices, define placeholder API/event artifacts, work with eight diagram types and versionable starter source, progressively document ADRs, link requirements to design artifacts, and locally review/approve an immutable snapshot. Subsequent changes become a proposed revision; an upstream requirements change flags architecture impact assessment. Local draft/session data is stored in `sessionStorage` and survives page reloads within that browser session.

**Important limitations**: This is a **design prototype**, not AI integration or production implementation. AI conversations, recommendations, architecture approvals and artifact generation are deterministic/simulated. Local sample project descriptions, unverified imported designs, and illustrative requirements are **not** certified project baselines. Requirements approval in WF-017 is prerequisite to completing architecture approval in WF-018. Uploaded supporting documents retain filenames only; remote links are not fetched or parsed. Architecture diagrams use a conceptual SVG preview **not parsed from edited Mermaid source**, and editable source is a starter sketch for downstream renderer verification. Contracts are catalog placeholders, not complete validated OpenAPI/AsyncAPI definitions. No code is committed, no backend calls run, and no GitHub changes occur. Browser session data is not durable across session termination.

**Representative scenarios**: HRMS (greenfield modular monolith), DeepLearningStudio (Python single repo), AgroSphere (existing multi-repo), Automated Interview Platform (AI-assisted hybrid), and MASD (multi-service workflow platform). These seed design hypotheses and do not overwrite verified imported architecture.

**Included visual assessment**: `WF-018-architecture-overview.png` is a schematic high-level composition reference. It is a manually rendered schematic and not a screenshot of a live browser; the HTML/CSS/JS is the authoritative interactive wireframe.

**Suggested interaction review**: Architecture stage navigation, proposal generation/retry, conversation with additive revisions, alternatives and ADR updates, service/repository edits, technology choices, contract catalog, diagram type/source download, requirement coverage, approval gating, changed requirement impact and UX handoff. When source is unapproved, approval is intentionally blocked.

## v3.6 — WF-019 UX Design Studio
Open Home / Projects → project → Delivery Lifecycle → UX Design. The Architecture Studio handoff also opens this workspace. The existing six-step UX sample files remain in the package; the lifecycle now uses the expanded multi-screen studio. Review screen inventory, edit briefs and reference IDs, generate a schematic, select layout and accent, accept the concept, inspect an interactive source preview, test search/add, switch viewport, download source, and accept the wireframe. Review all screens and approve a local design baseline only after an approved local architecture exists and mappings are entered. Baseline and working design exports are JSON; screen source downloads are HTML/CSS/JS or self-contained HTML. State is stored locally per project name where supported. Architecture changes are flagged by comparison with the approved snapshot. The included PNG is a manually drawn schematic, not a browser screenshot. AI replies and sample record screens are deterministic illustrative fixtures; no model, image generator, production backend, repository or planning integration is connected. Reference IDs are entered manually and are not validated against requirements. Browser navigation was blocked by administrator policy; mock-DOM state checks and JS syntax checks passed; full browser interaction, visual fidelity and regression checks remain outstanding.

## WF-020 — Project Planning Studio (v3.7)
Open `index.html`, select a project, then Project Planning or Delivery Lifecycle → Planning. UX review and the architecture handoff also link to Planning. Generate a draft, select milestones, expand tasks to edit acceptance criteria, requirement IDs, component and UX references, predecessor IDs, effort and proposed agent roles. Dependency view detects missing IDs and cycles; review shows coverage and upstream baseline readiness. Reconcile context after upstream changes; review mappings manually. Approval requires current approved upstream snapshots, valid task graph, covered requirements and human confirmation. Working and approved plans export as JSON; local revisions preserve approved snapshots. All AI and agent assignments are simulated. No scheduling engine, live repository integration, automatic component mapping validation or agent execution. Existing dashboard milestone metrics remain illustrative, not synchronized to plan tasks. Browser file navigation blocked; Node fixture tests passed, and overview PNG is a static Chromium render of the studio with fixture context and abbreviated shell, not an interactive browser capture.

## WF-020.1 — Intelligent Milestone Decomposition & Dynamic Replanning

Open Project Dashboard → Delivery Lifecycle → Planning → Complexity & replanning. On an empty planning draft choose **Load 50-service example**, then **Preview split** and **Apply to working revision**. The deterministic example groups tasks by domain and recursively splits oversized groups. Parent nodes aggregate verified task counts; only leaves are executable. Manual split allows editing task group membership; merge works on immediate leaf children. Task IDs and task-level dependencies survive both operations. Policy is project-scoped and stored locally; non-advisory modes block approval for oversized leaves without a current documented exception. Exceptions become stale if relevant task inputs or policy change. The automatic mode preselects recursive decomposition in the preview, not unattended execution. Scores are illustrative heuristics; absent service/repository estimates are flagged, not inferred. Existing plan approval requirements remain in force. A simulated replanning request requires checkpoint evidence, records before/after snapshots, and retains work references. Execution package JSON is a draft preview, not launch authorization. Exact repository branches and standards must be supplied in production. The sample contains 50 services, eight repositories and 118 agent-days. Default recursive split yields 23 total nodes (including tracking parents) with no policy-blocked leaves. No real AI calls, agent runs, PR operations, or production changes occur. Cross-project dashboard progress remains fixture-based.

Validation: all JS files passed Node syntax checks. Chromium in-memory HTML/CSS/JS harness with mocked localStorage passed loading the example, recursive split (50 retained tasks, valid hierarchy, no blocked leaves), recording a checkpoint, and editing policy. Direct file navigation was blocked by browser policy; normal disk-based navigation, persistence across sessions, full regression, and remaining interactions were not browser-tested. Screenshot is from the in-memory harness, not a production application. 

## v3.8.1 — WF-020.1 corrective pass
Select any milestone in Delivery roadmap. Actions above the tree identify the selected milestone. Delete milestone opens an impact preview; deleting a draft subtree removes its tasks, but is blocked by external task dependencies or checkpoint/evidence references. Approved snapshots remain unchanged. Select an executable leaf to access Execution package and Request replanning directly. Use illustrative evidence to populate the simulated checkpoint, then record it and use Preview split if multiple tasks remain. Policy and revision history use structured cards, summaries and optional raw technical details. Browser tests used in-memory Chromium with simulated storage; real file navigation, persistence and full regression remain unverified.

## v3.8.2 corrective revision
See [WF-020.1-v3.8.2-ACCEPTANCE.md](WF-020.1-v3.8.2-ACCEPTANCE.md) for the updated scrollable milestone tree, inline row actions, safeguarded deletion, Revision History modal, browser screenshots and validation limitations.

## v3.8.3 visual polish
See WF-020.1-v3.8.3-ACCEPTANCE.md for changes, screenshots, and validation limits.

### v3.8.4 typography refinement
See `WF-020.1-v3.8.4-ACCEPTANCE.md` and `screenshots/v3.8.4-*.png`.

## v3.9 — WF-021 Development & Agent Execution Studio
Open HRMS Platform → Delivery Lifecycle → Development. Load illustrative example to explore start, pause, resume, simulated evidence, independent review, changes and human acceptance. Approved planning leaves are listed separately; draft or upstream divergence, complexity blocks and unverified external dependencies prevent starting. The demo has independent local state. No live execution, PRs, real review, CI or deployment. Replanning opens Planning rather than mutating a baseline. JavaScript syntax checked; browser interaction and screenshots not verified for this revision.

## v4.0 — WF-022
Open QA from Delivery Lifecycle. See WF-022-ACCEPTANCE.md for walkthrough, validation and limitations.

## v4.1 — WF-023
Open Release & Operations from Delivery Lifecycle. See WF-023-ACCEPTANCE.md.

## v4.2 — WF-024
Open Release & Operations, then select Operations & Continuous Improvement. See WF-024-ACCEPTANCE.md for the walkthrough, validation and limitations. The six-tab operations prototype includes sample service health, incident response, approval-gated simulated remediation, verified recovery and an improvement proposal handoff. Planning proposals are not applied automatically.
