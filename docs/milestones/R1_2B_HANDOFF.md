# R1.2b - Durable AI Intake and Recovery

## Status and authorization

**HUMAN PRODUCT ACCEPTANCE RECORDED.** The human verified and accepted the latest R1.2b corrective functionality, including DEF-003, DEF-004 and UX-004. The [transition verification record](#final-publication-and-transition-verification) tracks exact-head publication, mandatory CI and remaining review requirements. Earlier statuses below document the candidate at the time of each check.

The remaining live second-account isolation journey is unverified: Google refused sign-in in the isolated test browser. The human explicitly directed recording this limitation and continuing. Automated owner/account/tenant negative tests passed; they do not substitute for that retained-identity live journey. Exact-head CI and configured automated-review status are in the PR table below; implementation CI passed at every final implementation head; the documented live limitations still prevent a complete integrated-acceptance claim.

## Baselines, worktrees and design

All seven remotes were refreshed. Accepted R1.2a implementation heads have zero file differences from their merged main baselines. Original checkouts were preserved, including regenerated historical web captures and central untracked planning/reference/output files. Work used isolated `C:/Projects/msad/r12b-*` worktrees.

| Repository | Verified main/base | Implementation branch/head |
|---|---|---|
| Contracts | `7b38baef16351dc47a25bc99532492c8b743b272` | `feature/r12b-durable-intake` / `ebaf12eac8a9732f91e2a8ec0f0737cc2b057972` |
| Project Service | `d9d7e30577ced51d2276b662362e5eec89791475` | `feature/r12b-durable-intake` / `6f906218cfbd8eced3b539cb386f272867da06c7` |
| Web | `2ad6e70bdac66d4cd9ceea352aacd36becaca96e` | `feature/r12b-durable-intake` / `4f12bfbd8a5222c385ce02a0614dcbff466832dd` (consolidated acceptance corrections) |
| Central | `44746d0e6461cf96f90a2bdd71b50529e3209115` | `docs/r12b-durable-intake`; exact publication head is the PR head containing this handoff |
| Agent Service | `82754808dbc9106c78fef5475316bce8d48086cd` | unchanged; detached runtime worktree at this head |
| Gateway | `4704e394eaf16a5b784df9d8a2f497c9f8960ba0` | unchanged |
| Infrastructure | `e2436ef55edcda0c03dd2354ddff6250934b1671` | unchanged |

Inspected the cumulative v4.2 package at `C:/Users/Owner/Downloads/MASD-wireframes-v4.2-WF024.zip` and extracted `r12a-reference/MASD-wireframes-v3.8-WF020.1`: cumulative README, WF-024 acceptance record, Create Project HTML/CSS/JS and Home/Background Operations sources. The older internal directory name does not determine the package version. Existing three-step creation, violet components, themes, listing controls, keyboard behavior and all twelve production icon identifiers are retained. No new proposal schema fields, document ingestion or conversation-link extraction were added.

## Delivered functionality and architectural decisions

- **WP1:** incomplete manual/AI drafts, idempotent creation, original-input snapshots, serialized debounced autosave and explicit Save Draft, truthful save/conflict states, direct authenticated draft URLs, secondary Unfinished drafts access, rename/discard, icon/model restoration and immutable meaningful revision history. Successful server saves are recoverable; unsent edits are not claimed recoverable after device loss.
- **WP2:** durable generation/refinement reservations before dispatch, exact input snapshots, per-attempt consent, shared legacy/durable admission controls, same-key replay without resend, separate candidate revisions, field comparison and explicit reconciliation, cancellation, conservative uncertain-outcome reporting, startup reconciliation and server-discovered Background Operations.
- **WP3:** exact persisted-version review, short row-locked finalization transaction, project validation reuse, model discovery outside the transaction, durable project association, same/different-key replay returning the existing project and automatic lost-response recovery by actual project ID.

Project Service owns all domain records. Existing application-owned task registry and PostgreSQL advisory-lock single-executor guard are reused; a healthy executor cannot be displaced by another process starting recovery. Ownership is checked before commits and dispatch. No queue, placeholder project, separate Intake Service, new orchestration platform or distributed transaction was introduced. Agent/Gateway protocol and provider routing remain unchanged. External provider execution is not claimed exactly once; MASD does not automatically resend an accepted attempt.

## Working application and data

**Preview: http://127.0.0.1:4214/projects**. Runtime: actual Angular, Project Service/BFF, retained PostgreSQL and Keycloak (`masd-c1-live-validation`), actual Agent Service, Gateway and local Ollama. Use an existing development identity. Local inference was actual, not mocked; no paid provider was invoked. The existing private profile/configuration remains outside Git and is not included in this handoff.

Migration: **`0013_project_intake`**, after unchanged `0012_project_icon`. Contract: **Project Service 0.15.0** in Contracts, Service and Web. All prior contract snapshots remain unchanged. New tables are drafts/revisions/operations, with owner indexes, creation/operation idempotency, active-draft operation uniqueness, lifecycle/version constraints, project association and PostgreSQL revision immutability (discard redaction only).

Before the retained development upgrade, a private local database backup was created. Hashes/counts for all **24 existing tables**, including **3 projects**, icons, ownership, identities, sessions and workflow records, were unchanged immediately after migration. Do not publish the backup. Disposable PostgreSQL on loopback port 18466 was used for locking, concurrency and acknowledgement-loss tests; retained volumes/realms were not reset.

Rollback: retain additive tables and data; drain/cancel intake before application rollback. The icon-compatible rollback bridge now accepts schema 0011/0012/0013 and preserves new tables and icon data. Downgrade refuses any retained intake rows. The original pre-icon image remains invalid after 0012. Full deployment/rollback rehearsal is still a separate deployment gate.

## Human product acceptance guide

1. Open Home / Projects and select **Unfinished drafts**, immediately above the listing. Header actions remain Import and Create.
2. Create manually, enter only a name, select an icon, and Save Draft. Verify saving does not create a project.
3. Open AI creation, enter an idea and choose a configured local Ollama model. Save as another draft.
4. Edit a draft and wait approximately one second. Confirm Saving then All changes saved. Only server-confirmed saves count.
5. Resume both drafts and verify their distinct text, icon and model choices.
6. Refresh, leave/reopen the browser, or return through an authenticated draft URL. Successfully saved content remains. Ordinary unsent edits are not guaranteed after browser loss.
7. Review the selected model/provider disclosure and click Generate Proposal using local Ollama. That click authorizes only this operation; there is no separate provider checkbox.
8. Navigate Home while generating. Open Background Operations, inspect actual stage/status, then Open Draft / Review Proposal.
9. Apply selected suggestions, make a human edit, enter refinement feedback, review the disclosure and click Revise Proposal to authorize the refinement. Human-edited fields are not selected for replacement by default.
10. Open Revision history and inspect historical content without replacing current working content.
11. Compare candidate/current fields. If edits occurred after dispatch, explicit conflict confirmation is required to replace them.
12. Cancel a running operation, check its terminal status and read the external-termination uncertainty. Retry is a new explicitly consented attempt. Discard is blocked while a draft operation is active.
13. Explicitly allow the project default model, review the persisted version, then Confirm Create Project. Changes invalidate the review.
14. Use the opt-in actual-service runner for a safely dropped creation response. It forwards finalization to the real service, then aborts only the test browser's response. The UI retrieves authoritative draft state and opens the actual resulting project. No simulation control was added to product UI.
15. Open existing projects and settings; check icons, listing controls, Light/Dark/System appearance, keyboard navigation and narrow layout. Keep the second-account live check marked unverified until an existing second identity can sign in normally.

Do not run fault injection against retained data. PostgreSQL fault tests use a disposable database via `MASD_TEST_DATABASE_URL`. The opt-in live runner is `node e2e/r12b-live-acceptance.mjs` in the Web worktree; it asks for normal manual sign-in, selects only Ollama, creates clearly named validation data, and never writes authentication state or credentials to evidence files.

## Verification evidence

Counts describe distinct overlapping runs; do not add them together.

| Area | Executed result |
|---|---|
| Contracts full gate | 127 passed; 21 OpenAPI documents independently validated; compatibility test preserves 0.14 paths/schemas; governance/lint/format/types/secret scan/audit passed |
| Project Service full local gate | 451 passed, 11 environment-dependent skips; governance/lint/format/types/secret scan/audit passed. This full run precedes the final acknowledgement-loss test additions; final exact-head PostgreSQL CI is authoritative. |
| PostgreSQL intake + existing studio operations | 38 passed, including concurrent same/different-key finalization, tenant authorization, revision immutability and restart reconciliation |
| Final PostgreSQL intake + contract | 12 passed after original-input checkpoints |
| PostgreSQL commit-acknowledgement fault tests + operations | 10 passed; actual commit followed by lost acknowledgement recovers one project; uncertain claim dispatches zero provider requests and reconciles to NOT_DISPATCHED |
| Final service exact-head CI | 471 PostgreSQL tests passed, zero secret findings, no known dependency vulnerabilities, Docker build passed. Push and PR workflows passed at `6f906218cfbd8eced3b539cb386f272867da06c7`. |
| Final affected PostgreSQL regression | 48 passed across intake, history-kind isolation, acknowledgement loss, authentication/consent/logout and existing studio operations. |
| Web full local gate | 41 Python governance tests and 421 Angular tests passed, production build/lint/types/format/secret scan/audits passed; final consent-preservation regression rerun: 421 Angular tests passed |
| Chromium intake fixture regression | 16 passed in final exact-head CI, 1 opt-in standalone-preview skip in the normal suite; the standalone smoke passed separately; includes fresh consent, explicit cancellation, late-result fencing, field preservation, recovery and keyboard focus |
| Project/icon fixture regression | 15 passed across Chromium/Firefox/WebKit, including narrow dark and keyboard selection |
| Settings/manual-creation fixture regression | 10 passed |
| Unchanged Agent Service | 20 intake regression tests passed at verified main |
| Unchanged Gateway | 68 execution/correlation/cancellation/provider regressions passed |
| Actual retained runtime | Final implementation heads reverified after fresh sign-in: manual draft persistence; full browser close/reopen; authenticated resume; local generation/refinement; navigation during work; Background Operations; revisions; human edit/icon preservation; lost creation response; exactly one project per draft; retained projects accessible |
| Focused actual Firefox/WebKit | Both passed finalized-draft recovery, icon, narrow dark rendering and keyboard focus |
| Accessibility | Angular template accessibility lint and exercised keyboard/focus journeys passed. Actual spoken screen-reader and remaining native coverage were not performed. |

Live testing and CI found and corrected JSON property ordering incorrectly invalidating review, saving-state navigation fencing, a draft-URL timer cancelling confirmed project navigation, candidate visibility when fresh consent changes, and late private responses after identity changes. Long-history inspection is paginated; accepted proposal restoration uses owner-scoped revision-kind lookup and operation/result identities rather than assuming it is in the latest page. Finalization revalidates authentication after model discovery. Unresolved R1.2a creation markers remain intact and block durable review/finalization, including markers written by another tab after review. Their legacy direct-creation guarantee is not extended by the new path. Deterministic tests are labelled fixtures and are not used as evidence of actual inference.

## Draft PRs and governance

| Repository / PR | Base / exact head | Contract / dependencies | Mandatory CI / independent review |
|---|---|---|---|
| [Contracts #16](https://github.com/swapnilpuri/masd-contracts/pull/16) | base `7b38baef16351dc47a25bc99532492c8b743b272`; head `ebaf12eac8a9732f91e2a8ec0f0737cc2b057972` | 0.15.0; first | Exact-head push and PR validation passed; independent review pending |
| [Project Service #17](https://github.com/swapnilpuri/masd-project-service/pull/17) | base `d9d7e30577ced51d2276b662362e5eec89791475`; head `6f906218cfbd8eced3b539cb386f272867da06c7` | 0.15.0; Contracts #16 | Exact-head PostgreSQL CI passed (471 tests) and Docker build passed; independent review pending |
| [Web #28](https://github.com/swapnilpuri/masd-web/pull/28) | base `2ad6e70bdac66d4cd9ceea352aacd36becaca96e`; head `4f12bfbd8a5222c385ce02a0614dcbff466832dd` | 0.15.0; Contracts #16 and Service #17 | Corrective exact-head workflow links below; final verified status is recorded in Central #35. Independent review pending |
| [Central #35](https://github.com/swapnilpuri/MultiAgentSoftwareDelivery/pull/35) | base `44746d0e6461cf96f90a2bdd71b50529e3209115`; exact head is the PR head containing this file | after implementation repositories | Exact-head CI and independent review pending at publication |

Configured automated review has not been suppressed or bypassed. Sourcery supplied summaries/reviewer guides; no formal review or actionable review findings were posted at the final check. This is not independent approval. No independent reviewer approval was supplied by Codex. Recommended eventual merge order: Contracts, Project Service, Web, central record. Human authorization and the established acceptance/review sequence remain required. No R1.2a branch-protection exception extends to R1.2b.

## Preserved limitations and next action

New/remaining R1.2b acceptance evidence: the final-head actual-service journeys passed after fresh sign-in. Refinement rendering exceeded the runner's initial five-second assertion; the same authenticated session was inspected and continued without resending AI work, completing history and lost-response finalization successfully. The earlier actual-service journeys and focused regressions remain separately recorded. Second retained-account live isolation is explicitly deferred due to Google test-browser sign-in refusal. Live sign-out/re-sign-in recovery and every service-interruption permutation were not comprehensively exercised in the retained environment; deterministic/disposable recovery tests are recorded separately. Do not characterize this as complete integrated acceptance.

All eight R1.1b obligations remain open: AUTH-06 Microsoft OAuth access_denied; AUTH-09 fresh registration/actual email verification; ENV-AUTH-01 historical retained identity compatibility with R0 protection and separately gated recovery; retained-user compatibility; actual spoken screen-reader; remaining native accessibility; broader Firefox/WebKit feature regression; and actual old-password rejection. No identity reset/rebind, realm recreation or ownership reassignment was performed.

R1.2a limitations remain: paid OpenAI inference unverified/non-blocking; deployment/rollback rehearsal separately gated; original pre-icon image invalid after 0012; historical regenerated captures outside implementation PRs; automated branch protection still outstanding. Draft-based server creation reconciliation is implemented and verified by PostgreSQL finalization/replay/concurrency and actual lost-response recovery; that bounded prior limitation is addressed for the new durable-draft path.

Next: verify the central publication check, review these limitations with the human, perform the remaining live acceptance checks when normal identity access is available, then conduct one consolidated product acceptance and independent ChatGPT Web review. Do not grant conditional acceptance, merge, deploy or proceed to R1.3 automatically.


Web CI budget correction: both workflows at product-source head `ff962da540db5afdf8bcf70a099761b4d9121fc5` reached the existing 15-minute job limit after intake and project/icon regressions passed; the existing final regression was cancelled and Docker build skipped. The sole subsequent change raises the job budget to 30 minutes. No test, scan or mandatory check was removed or weakened; actual-service product sources are identical.

Final-head CI evidence: [Contracts PR run](https://github.com/swapnilpuri/masd-contracts/actions/runs/47771725403), [Service PostgreSQL PR run](https://github.com/swapnilpuri/masd-project-service/actions/runs/47771731456). Web head `8b98b8be624ceac5b5f6d8471165990293eba718` passed both mandatory full workflows: [PR run](https://github.com/swapnilpuri/masd-web/actions/runs/47861116481) and [push run](https://github.com/swapnilpuri/masd-web/actions/runs/47861099847). Earlier web heads are not substituted for this final head. The actual preview listener was refreshed and its served revision-kind recovery API and readiness were verified. Task-owned disposable PostgreSQL data and retained volumes remain preserved.

Final Web CI browser results (separate suites): foundation 51; login 49 passed/1 skipped; retained-auth smoke 3; shell 11 passed/1 skipped; rail 11 passed/1 skipped; workspace 11; Home 14; settings 10; intake 16 passed/1 skipped; project/icons 15; R1.1a Chromium 13 passed/1 skipped. Standalone intake preview smoke passed separately. Final Web governance tests 41 and Angular tests 421 passed, with zero secret findings and no known dependency vulnerabilities. Docker build passed.

## Consolidated human acceptance corrections — DEF-001, DEF-002, UX-001 (2026-12-07)

Corrective Web head: `4f12bfbd8a5222c385ce02a0614dcbff466832dd`, updating existing Web #28; this consolidated handoff updates Central #35. All earlier Web heads/results above are historical. Project Service #17, Contracts #16 and other implementation repositories are unchanged.

**Verified causes:** DEF-001 reproduced against actual services: Background Review could restore a finalized draft into a busy creation editor, disabling Cancel; query-only Home navigation reused that editor without closing it, and its timer could restore an open draft URL. DEF-002 partly shares that finalized/busy state. It also exposed unexplained refinement prerequisites: a restored pending candidate has no applied baseline and fresh consent is intentionally absent, but the feedback/Revise controls offered no explanation. Restoration did not comprehensively reset transient proposal state. A failed early refinement test had also left before Apply completed; final verification waits for server-confirmed application and does not count that interrupted attempt as a pass.

**Corrections:** finalized links resolve the persisted project; editor entry/exit follows guarded route state for Cancel/Home/Back and same-buffer URL publication; timer and delayed restores cannot undo departure. Read-only finalized fields are separate from navigation busy state, including status recovery after another tab finalizes. Proposal restoration resets transient candidate/operation/context state and fences old responses; saved fields hydrate after child rendering. Revision feedback can be entered before reconciliation, and an accessible explanation identifies pending candidate, missing baseline, model, feedback, form, active-operation, busy or fresh-consent prerequisites. Pending suggestions still require explicit application/dismissal. Consent, authorization, validation, stale-version, concurrency, finalization uncertainty, legacy markers and durable execution remain enforced.

**UX-001:** removed “Create manually instead”, its unused output binding and spacing. The initial Creation mode control retains manual creation, saving/recovery, icons and final review. Affected existing tests now use that entry point. No page redesign.

**Automated:** final mandatory local Web gate passed: 427 Angular and 41 governance tests; lint, strict types, format, production build, secret scan and audits passed. Full intake: 22 passed / 1 existing opt-in preview skip; settings/manual: 10 passed. Six new browser and six new unit regressions cover the reported navigation/refinement paths, status recovery, delayed restoration, guard/consent prerequisites and manual recovery. Existing stale-input, history, consent, legacy-marker and lost-response tests passed. Existing non-fatal budget and unused DecimalPipe warnings remain. Central local mandatory gate: 46 passed, governance/lint/format/types/security/audit passed.

**Actual service:** fresh retained OIDC; actual PostgreSQL/Project Service/Agent/Gateway/Ollama generation and refinement. Verified generation continues after navigation; both draft entry points; Cancel/Home/Back/Forward; unsaved refusal and confirmed discard with failed save; finalized destination and other-tab status recovery; proposal/history/human edit/icon/model restoration; exactly one durable local refinement on double-click with fresh consent; Background visibility/status, completed candidate and explicit dismissal; navigate/resume again; removed-link absence; initial manual save/resume/icon/model/final creation; AI final review with a lost successful response, recovery and replay returning the same single project. Separate named validation data was used after concurrent human editing interrupted an earlier attempt. No authentication state/credentials were written to evidence. No paid inference.

**Exact-head CI:** Web [PR run 47947777508](https://github.com/swapnilpuri/masd-web/actions/runs/47947777508) and [push run 47947771322](https://github.com/swapnilpuri/masd-web/actions/runs/47947771322), both at `4f12bfbd8a5222c385ce02a0614dcbff466832dd`, are the authoritative corrective runs. Product sources are identical to verified source head `a8736c8`; subsequent commits normalize handoff encoding/line endings and update the shell assertion for the canonical creation URL. Intermediate encoding and old-URL assertion failures were corrected; the shell suite passed locally (11 passed / 1 existing skip). Additional local Home (14), rail (11 / 1 existing skip) and workspace (11) suites passed. Central's exact publication head is the PR head containing this file. The final verified Web/Central CI outcomes and run links are recorded in the Central #35 publication description before human retesting.

**Human retest:** refresh http://127.0.0.1:4214/projects. Generate with local Ollama, navigate away, open Background Review, then test Cancel/Home/Back and Unfinished resume. For pending suggestions, explicitly apply selected fields and wait for confirmation; enter feedback, grant fresh provider consent and Revise. Inspect Background status, candidate/history and retained human edits/icon; apply or dismiss, leave and resume. Finalized operation links must open their existing project. Confirm the redundant link is absent and manual creation remains in the initial workflow. All eight R1.1b obligations and remaining R1.2a/R1.2b limitations above remain open. Stop at human retesting: no merge, production deployment, paid inference or R1.3 work.


## Additional consolidated human corrections — UX-002 and UX-003 (2026-12-07)

Scope remains the single R1.2b corrective handoff: DEF-001, DEF-002, UX-001, UX-002 and UX-003. Human acceptance and independent review remain pending. The earlier corrective-head statements above are historical; Contracts #16, Project Service #17 and Web #28 now receive this coordinated extension.

**UX-002:** “Allowed project models” explains use during the software delivery lifecycle, the default in the absence of an explicit authorized override, and that multiple selections do not invoke every model or create extra provider requests. Existing persisted default/allowlist authorization and eligibility checks remain intact. The selected next-operation model/provider is disclosed; current/latest operation identity comes from persisted evidence rather than a later selection. Missing older provenance is explicitly identified. The allowed-choice list scrolls independently of the explanation. No intelligent routing, collaboration or agent-level assignment.

**UX-003:** removed the redundant provider checkbox. The context identifies configured local Ollama processing or the actual selected cloud provider, transmission of relevant project details and possible charges. Generate Proposal, Revise Proposal, Refresh Feedback and Retry authorize only their individual disclosed operation. Before any async save the handler captures identity, action, selected model/provider and exact buffer and reserves the UI. Dispatch requires the same authenticated identity, selection/provider and exact saved input; changes during saving consume the click and require another explicit action. Model/mode changes, manual editing, autosave, manual Save Draft, restoration and polling do not invoke AI or restore a grant. Definite backend refusals are distinguished from uncertain outcomes. Uncertain outcomes warn about potentially duplicated charges; rejected confirmation sends zero starts, accepted Retry sends one new start. Existing same-key replay, active-operation uniqueness and backend admission remain intact.

**Versioned contract/evidence:** publish Project Service 0.16.0 in Contracts/Service/Web, retaining all historical snapshots. Optional disclosed_provider preserves old request compatibility and old replay fingerprints; the new consumer always sends it and the server refuses mismatches at reservation and before dispatch. Added operation response model_id/provider identifies the authorized selection independently of current settings; strict response consumers migrate with this coordinated PR set. No schema migration or Agent/Gateway protocol change. The existing immutable input revision is populated before insertion/dispatch with provider, model and operation identity. Together with its operation it binds exact input/version, authenticated user/tenant, consent_at, operation ID and idempotency key durably. Backend affirmative-consent validation, authentication/CSRF, eligibility, cancellation and uncertainty safeguards remain. The provider is the authorized catalog identity, not independent downstream billing attestation. The historical stateless endpoint remains compatible; new application operations use the existing durable path. No inspected governing policy requires a separate checkbox; existing affirmative provider authorization is preserved through the disclosed explicit action.

**Executed verification:** Web 434/434 Angular tests (JSON success asserted), 41 governance tests and the full engineering/security gate. Intake browser suite: 23 passed/1 existing opt-in preview skip, including DEF-001/DEF-002/UX-001, model/disclosure checks, no inference on save/edit/model selection, explicit refinement and uncertain Retry refusal/approval. Actual Agent/Gateway/Ollama generation and refinement passed in an isolated authenticated test database; two operations, distinct immutable input snapshots, provider/identity/time evidence, and replay without a new operation were checked. Cloud-provider tests are deterministic doubles, with no paid calls. This actual local-provider test is separate from historical retained-OIDC browser acceptance and does not substitute for its remaining limitations. Full Contracts gate: 128 tests and 22 independently validated OpenAPI documents, lint/types/format/secrets/audit passed. Full Project Service gate passed: 475 PostgreSQL tests, one opt-in local-provider skip; lint/types/format/governance/secrets/audit passed. The skipped local-provider test passed separately when explicitly enabled. Exact-head CI outcomes follow below.

Retest the same manual and AI draft journeys using the model/provider disclosure and explicit buttons. Do not look for the removed checkbox. Apply/dismiss the saved candidate before revising, enter feedback and review the provider; finalized links still open their actual project. All eight R1.1b obligations and other historical limitations above remain open. No merge, deployment, paid provider calls or subsequent milestone work is authorized.


### UX-002/UX-003 exact implementation heads and mandatory CI

| Draft PR | Exact implementation head | Mandatory workflows |
|---|---|---|
| Contracts #16 | `f9308318d36b43221172ed721216818ec347ab52` | [push](https://github.com/swapnilpuri/masd-contracts/actions/runs/47961768414), [PR](https://github.com/swapnilpuri/masd-contracts/actions/runs/47961773559) |
| Service #17 | `7c60744b3af1821a14ec416ffc6e8f7452c10022` | [push PostgreSQL](https://github.com/swapnilpuri/masd-project-service/actions/runs/47961814967), [PR PostgreSQL](https://github.com/swapnilpuri/masd-project-service/actions/runs/47961824193) |
| Web #28 | `7eafeab75635a744b44b211b2bef869859d8f6ab` | [push](https://github.com/swapnilpuri/masd-web/actions/runs/48000198766), [PR](https://github.com/swapnilpuri/masd-web/actions/runs/48000204737) |

The PRs remain drafts and their metadata now covers all five consolidated corrections. Central #35 is the documentation-only publication of this record; its own exact PR head must pass its mandatory validation. No earlier head substitutes for the heads above. No independent approval is implied by automated summaries or author verification.


### Requested regression coverage

| Check | Executed evidence |
|---|---|
| 1. Redundant checkbox removed | Angular disclosure test and UX-002/003 browser assertion find no authorization checkbox. |
| 2. Explicit Generate Proposal | UI click captures consent/model/provider; actual local generation completed with its own durable input revision. |
| 3. Explicit Revise Proposal | Restored-proposal/double-click browser regression and actual local refinement completed; missing backend consent still returns 422. |
| 4. Explicit Retry | Uncertain cancellation warns about duplicated charges; rejecting confirmation sends zero starts and accepting Retry sends one. |
| 5. Accurate local/cloud disclosure | UI checks Ollama local processing and selected OpenAI transmission/charges; deterministic backend rejects mismatched or changed providers without inference. |
| 6. No inference on model changes | Browser request counter stays zero through local/cloud selection and the provider-change notice. |
| 7. No inference on saving/manual editing | Same browser counter stays zero through Save Draft, edits and autosave; isolated local draft creation/inspection has no operations. |
| 8. Unauthorized models blocked | Existing backend missing/false consent, unavailable/unauthorized model and stale-version regressions pass; unavailable UI option stays disabled. |
| 9. Durable authorization evidence | PostgreSQL tests inspect owner/tenant, consent timestamp, operation/key, model/provider and immutable exact input after reopening a session; actual Ollama records two distinct snapshots. |
| 10. Duplicate prevention | Same-key cloud-double replay executes once; existing PostgreSQL uniqueness/concurrency/recovery suite passes; real local replay returns the original operation. |
| 11. Background/restored drafts | Full intake browser suite retains Background Operations, restore/apply/history, navigation, manual draft recovery and finalization/lost-response checks. |

New repeatable service evidence lives in tests/test_intake_click_authorization.py and tests/test_intake_local_acceptance.py; UI evidence extends project-intake.spec.ts and e2e/m32f-intake.spec.ts. Opt-in actual inference is skipped in ordinary CI and was explicitly enabled locally; CI uses deterministic doubles and performs no paid inference.


Cross-browser CI follow-up (2026-12-08): the full Web matrix found two obsolete checkbox steps in the existing R1.2a project/icon AI journey, producing the same failure in Chromium, Firefox and WebKit. The steps now assert the disclosure/checkbox absence and use explicit Generate/Revise actions. A local WebKit manual-mode timing race was corrected by waiting for the manual editor before entering data. All 15 project/icon tests then passed across the three browsers. No test or mandatory check was removed or weakened. The final Web head above contains only this regression update after the refusal/uncertainty correction; prior-head workflow failures are historical and do not substitute for final-head CI. Human acceptance and all earlier limitations remain pending.


### Final implementation CI disposition (2026-12-08)

All six mandatory implementation workflows linked in the exact-head table above completed successfully: Contracts push/PR at f9308318d36b43221172ed721216818ec347ab52; PostgreSQL Service push/PR at 7c60744b3af1821a14ec416ffc6e8f7452c10022; Web push/PR at 7eafeab75635a744b44b211b2bef869859d8f6ab. Both Service and Web Docker builds passed. Web includes the complete engineering/security gate, 434 Angular tests, the 23-pass/one opt-in-skip intake suite, all 15 project/icon tests across three browsers, and the existing mandatory regression matrix. No failed or older head is substituted, no check was removed or weakened, and no paid provider inference was executed. The central publication's own final-head validation is recorded on Central #35 after this documentation commit. Human acceptance and independent review remain pending; all preserved limitations above remain open.

### Local preview startup

The existing development profile uses http://127.0.0.1:4214/projects. Application processes may need restarting after the machine or terminal session stops. Start Docker Desktop, then run from C:/Projects/msad:

```powershell
docker compose -f .\masd-infrastructure\artifacts\auth-live-proposal\compose.json up -d
```

Run each application command in its own PowerShell terminal from C:/Projects/msad:

```powershell
# Gateway
& .\masd-llm-gateway\.venv\Scripts\python.exe .\r12b-runtime.py gateway
# Agent service
& .\masd-agent-service\.venv\Scripts\python.exe .\r12b-runtime.py agent
# Project Service / BFF
& .\masd-project-service\.venv\Scripts\python.exe .\r12b-runtime.py bff
```

In another PowerShell terminal:

```powershell
Set-Location C:\Projects\msad\r12b-masd-web
npm.cmd run architect -- control-center:serve --host=127.0.0.1 --port=4214 --proxy-config=artifacts-r12b-proxy.json
```

Use the existing private development profiles and normal sign-in. The commands start the local preview, not a deployment. Ollama must be running separately for actual local inference. No paid inference, merge, deployment or subsequent milestone work was performed by this correction.


## Human follow-up: collection counts, resumed generation and finalized drafts (2026-12-08)

The reported listing count always came from the saved-project total, even when the unfinished-draft view was selected. The current collection now has its own heading: project totals appear only with projects, and unfinished drafts report their loaded page count explicitly. The draft list is outside the heading/toolbar markup and does not display project-only empty states.

The reported completed draft was already finalized and linked to the existing project. The unfinished view now requests open drafts, with a defensive client filter excluding finalized/linked records. Project Service 0.17.0 adds an optional status=open|finalized query filter before pagination; omission preserves the old non-discarded listing. Direct owner-scoped draft lookup, completed-operation recovery, project links and idempotent finalization remain available. All historical contracts are preserved; no database migration or retained-data correction is needed.

Read-only development inspection found the remaining unfinished draft's saved idea and default model empty. The human confirmed these fields had been cleared intentionally. Those values remain cleared. Generate Proposal now gives an accessible, live explanation beside the button for missing idea/model, invalid applied-proposal fields, missing refinement feedback, pending suggestions, running operations and finalized state. Refresh Feedback also requires a valid idea; failed saves report that no operation started. Entering valid input or restoring a draft never invokes AI; the explicit disclosed click remains required and all provider/consent/idempotency safeguards stay intact.

Focused verification passed: 436 Angular tests; 129 contract tests and 23 independently validated OpenAPI documents; seven focused service/draft-contract tests; full intake browser suite 25 passed/one existing opt-in preview skip, including both new human-report journeys. Actual Agent/Gateway/Ollama generation/refinement passed separately in an isolated authenticated database. The browser tests prove valid saved input resumes and generates, intentionally cleared fields remain cleared with actionable help, the draft count is separate, and a finalized project remains in projects but is absent from unfinished drafts. Final PostgreSQL, mandatory exact-head CI and publication outcomes are maintained in the consolidated central handoff and the existing draft PRs.

All earlier R1.2b corrections and historical limitations remain in this same consolidated corrective scope. Human acceptance/independent review remain pending. No paid provider requests, merge, deployment, schema migration or subsequent milestone work.


### Latest human follow-up exact heads and mandatory CI

All earlier implementation heads and CI dispositions above are historical for the latest three human reports.

| Draft PR | Exact head | Mandatory workflows |
|---|---|---|
| Contracts #16 | `86f6eb701a1d954e60c14a350e1937329ef991af` | [push](https://github.com/swapnilpuri/masd-contracts/actions/runs/48114841972), [PR](https://github.com/swapnilpuri/masd-contracts/actions/runs/48114854507) |
| Service #17 | `4d771dd1b72a382c6fadc0832d161a9dbeeaae9c` | [push PostgreSQL](https://github.com/swapnilpuri/masd-project-service/actions/runs/48114950026), [PR PostgreSQL](https://github.com/swapnilpuri/masd-project-service/actions/runs/48114968546) |
| Web #28 | `73825046794c1bf5c3004ee185c1b13556a8d56e` | [push](https://github.com/swapnilpuri/masd-web/actions/runs/48119839799), [PR](https://github.com/swapnilpuri/masd-web/actions/runs/48119857846) |

Local Web full gate and Home browser (14 tests) passed. The full PostgreSQL run was initially blocked by the stopped disposable test container; that attempt is not a pass. The container was started and the full gate rerun. Actual local Ollama passed separately. Final workflow and PostgreSQL outcomes are recorded below once complete. The local development backend was refreshed only after confirming zero running retained intake operations; its new status-filter schema, generation-help bundle and readiness HTTP 200 were checked. Existing user project/draft data was not repaired, deleted or reset. Browser access to the human's live tab was unavailable; live diagnosis used read-only scoped database metadata and application readiness, with authenticated browser regression fixtures recorded separately.


## Additional human follow-up: fresh Generate and grouped inspection toggles (2026-12-08)

The human reported a clickable Generate Proposal that did not start work and requested the three inspection controls together on one line with independent display toggles. Read-only metadata showed no new inference and an idea but no saved model. Code inspection also found that Generate selected refinement whenever an older applied baseline existed, incorrectly requiring cleared proposal fields/refinement feedback for a fresh generation.

Generate Proposal now explicitly requests action=generate from the idea and selected available model, independent of an old baseline, with no refinement feedback/current-fields payload. Revise proposal and Refresh Feedback explicitly request action=refine and retain their context validation. Retry retains its previous action while requiring fresh authorization and uncertain-charge confirmation as appropriate. Choose model focuses the existing selector without selecting a model or invoking AI. Missing state, failed saving and input/provider changes produce visible status. Cleared working fields remain cleared until explicit candidate review/application; prior authorization is never restored.

Revision history, Check creation status and Status Check share one horizontal toolbar; narrow layouts scroll this group without widening the page. Each button exposes aria-expanded/aria-controls and toggles only its history, creation-state or operation-state panel. Checks are read-only and never invoke inference/finalization. Closing loading history fences its late response; inspection state resets on identity/draft/editor-mode changes. Finalized recovery and safe navigation remain intact. The embedded duplicate Check status control is suppressed.

Verification: full local Web quality/security gate passed; 440 Angular tests passed with JSON success asserted; full intake browser suite 26 passed/one existing opt-in preview skip; all 15 project/icon tests passed across Chromium, Firefox and WebKit. New tests reproduce a historical baseline with cleared proposal fields, select a model and start one fresh generation, and verify independent one-row toggles, no page overflow and no inference from inspection. A separate durable Revise test proves action=refine. The 476-test PostgreSQL gate, 129-test Contracts gate, 14-test Home run and actual isolated Ollama generation/refinement acceptance apply to the unchanged producer/API. Contract remains 0.17.0; no further wire change or migration.

The local preview's fresh-generation help, grouped toolbar and readiness HTTP 200 were verified. Final exact-head CI and publication results belong to the central consolidated handoff; older Web heads do not substitute. Human acceptance/independent review and historical limitations remain open. No paid provider inference, merge, deployment or subsequent milestone work.


Latest consumer head includes the additional fresh-Generate/inspection-toggle follow-up: Web 73825046794c1bf5c3004ee185c1b13556a8d56e (product-source correction bb66bd7 plus its handoff). Contracts and Service heads in the latest table remain unchanged and both mandatory workflows passed for each. The rerun local service gate passed 476 PostgreSQL tests/one opt-in skip, secret scan and dependency audit; the enabled actual Ollama acceptance passed separately. Latest local Web evidence is 440 JSON-asserted Angular tests, full engineering/security gate, 26 intake browser passes/one existing preview skip, and 15 project/icon passes across three browsers. Final Web and central exact-head outcomes follow after completion; no prior-head success substitutes.

### Final latest-head disposition

All six mandatory implementation workflows in the latest exact-head table passed on their listed heads. This includes the complete Web browser regression matrix, engineering/security checks and Docker build on 73825046794c1bf5c3004ee185c1b13556a8d56e, and PostgreSQL Service/Docker validation on 4d771dd1b72a382c6fadc0832d161a9dbeeaae9c. Earlier-head results do not substitute. The final central documentation publication is validated separately on its exact commit; its resulting SHA and workflow are recorded in Central #35 metadata without creating a self-referential documentation commit.

The local preview is available at http://127.0.0.1:4214/projects. Hard-refresh with Ctrl+F5, resume the draft, enter an idea, use Choose model to select the available local Ollama model, then explicitly click Generate Proposal. An older applied proposal no longer imposes refinement requirements on fresh generation. The three inspection buttons toggle their own displays independently. Existing user data remains intact. Human acceptance and independent review remain pending; all historical limitations remain open. No paid provider requests, merge, deployment or subsequent milestone work.

## Human follow-up: visible AI activity (2026-12-08)

Web now displays an animated spinner and prominent "AI is working on your proposal" panel directly below generation controls while the existing pending operation state is active. It covers preparation, generation/refinement and restored running operations, uses no fabricated percentage or ETA, and disappears when pending ends. Current-model/status disclosures remain available. The decorative spinner has an accessible status label and stops rotating for reduced-motion preferences; visible text remains. This replaces the text-only loading card without changing inference, authorization, polling, cancellation, eligibility, persistence or contracts.

The latest Web head is `4ae2c2df63f1b1f55eec819017caa3abfd3e6ea4`, superseding 7382504 for this additional presentation correction. Contracts and Service heads and their successful CI remain unchanged. The full Web engineering/security gate passed, including 41 governance tests and 440 Angular tests. Browser verification passed 26 enabled intake cases across an initial 22-pass run and corrected four-case rerun; the existing opt-in preview check is skipped. Four initial theme-test failures came from expecting an unprefixed animation name despite Angular keyframe scoping; the assertion now checks the suffix. Checks cover activity visibility, reduced motion, light/dark desktop/narrow layouts, no document overflow and clearing after completion, failure and cancellation. Four generating-state captures are committed under Web docs/milestones/evidence/r1.2b-ai-progress; desktop light and narrow dark were visually inspected.

The preview's main bundle returned HTTP 200 and contains the activity indicator. No user draft or provider operation was invoked for this presentation verification. Existing actual Ollama and deterministic cloud-provider acceptance evidence remains applicable to the unchanged inference path; no new provider request or paid call was made. Exact-head Web push/PR and central documentation CI are mandatory for this final correction; final run links and results are recorded in existing Web #28 and Central #35 metadata, without self-referential documentation commits. Human acceptance/independent review and historical limitations remain open. No merge, deployment or subsequent milestone work.

## Bounded dependency security remediation — latest R1.2b candidate (2026-12-12)

Status: remediated; local engineering/security, affected browser verification and both mandatory exact-head Web workflows passed. Ready for independent verification and consolidated R1.2b acceptance; human acceptance remains pending. Existing draft [Web #28](https://github.com/swapnilpuri/masd-web/pull/28) now points to **`4b34134f6b63ed2a0890dc272f1eadee1713eaca`** on `feature/r12b-durable-intake`. The requested starting head was `4f61680df2a6fa1d9f16b635dce49066102e4375`; while validation ran, the human merged main at `a9ac191058bd8076e9ead91ffb8fd1e372de1a47`. The correction preserves that merge as its parent. Earlier Web heads and CI results above are historical and do not substitute for this candidate. Contracts #16 and Project Service #17 remain unchanged by this remediation.

### Cause, correction and compatibility

Fresh npm audit JSON reproduced four moderate package findings through `@angular/build@21.2.30 -> beasties@0.4.1 -> css-select@6.0.0 -> css-what@7.0.0`; Beasties also directly consumes css-what. The root parser advisories are [GHSA-4x64-245j-54h4](https://github.com/advisories/GHSA-4x64-245j-54h4) (selector delimiter injection), [GHSA-2xp8-p559-r942](https://github.com/advisories/GHSA-2xp8-p559-r942) (parser stack exhaustion), and [GHSA-9j36-46c5-8qff](https://github.com/advisories/GHSA-9j36-46c5-8qff) (serializer stack exhaustion). The other findings represent exposure propagated through the dependency graph.

Available Angular 21 build patches through 21.2.33 still pin Beasties 0.4.1. A narrowly scoped `@angular/build` override replaces Beasties **0.4.1 -> 0.5.7**, whose declared ranges support css-select **6.0.0 -> 7.0.0** and fixed css-what **7.0.0 -> 8.1.0**. Required DOM/parser dependencies update together through native npm resolution. Angular build/compiler/runtime versions remain unchanged at major 21; unrelated dependency versions and existing overrides are preserved. This is a tested application override of Angular's upstream pin, not a claim that upstream Angular 21 has adopted Beasties 0.5.7. No individual parser is forced outside its consumer's range, no forced audit fix is used, and auditing/CI remain mandatory and unsuppressed.

Compatibility was checked before changing the manifest in an ignored isolated install. Beasties retains the CommonJS constructor and process/embedLinkedStylesheet hooks Angular's subclass uses. Its [0.5 release notes](https://github.com/made-in-common/beasties/releases/tag/v0.5.0) identify Node >=20.19 and ESM DOM/CSS dependencies; local Node 24.13.1, Node 24 CI and node:24-alpine satisfy that requirement. Three committed tests exercise Angular's actual critical-CSS subclass with ordinary, ngCspNonce and autoCsp processing: retained critical rules, removed unused rules, noscript fallback, nonce placement and CSP-safe loading behavior all pass. The mandatory workflow runs these tests explicitly. `npm ls --all --json` validates the complete installed tree without dependency errors.

The lockfile was generated with npm 11.8.0 using `npm install --package-lock-only --ignore-scripts`, then installed cleanly with `npm ci`. Regenerating it again is byte-identical. Fresh full npm audit reports **zero vulnerabilities**, replacing the four moderate findings. No Angular major upgrade, architectural change or security exception was required.

### Necessary gate and concurrent-merge repairs

The full mandatory browser matrix exposed two stale fixture assumptions: the accepted page heading is Background Operations, and the project activity endpoint returns an array rather than a paginated object. The old object caused summary rendering to throw in the production shell test. The heading assertion and fixture shape now match accepted UI/API behavior; application rendering and the selector assertion were not weakened.

The concurrent human merge introduced a nested duplicate generate method, duplicate template click/disabled bindings and an unimported standalone UiStatus component. Routine integration repairs preserve its pending-suggestion review explanation, guard and quick-suggestion behavior while retaining explicit generate/refine actions, durable-draft routing, provider authorization and uncertain-retry confirmation. All four incoming unit cases pass. The updated DEF-002 browser test verifies that the pending-review alert starts no operation, preserves feedback/candidate state, and permits exactly one explicit authorized refinement after applying suggestions.

### Local verification

The combined candidate passes the complete `uv run --frozen python -m scripts.check` gate: **41 governance tests, 448 Angular tests, lint, strict TypeScript, formatting, secret scan, Python dependency audit, production build and full npm audit**. Three Angular critical-CSS/CSP Node tests and nine authentication Node tests pass separately. Existing compiler and style/initial-bundle warning budgets remain; error budgets pass. Docker builds the combined source successfully. A private loopback Docker static smoke returns HTTP 200 for /healthz and /projects with Angular root markup; nginx's expected project-service hostname is supplied without making backend requests. Earlier smoke attempts without the expected hostname could not start nginx and are not counted as successful runtime verification.

| Browser suite | Verified result |
|---|---|
| Foundation/design system/hardening/accessibility | 51 passed on combined source |
| Login | 49 passed / 1 existing skip |
| Hosted-provider keyboard order | 3 passed across Chromium, Firefox, WebKit |
| Shell | 11 passed / 1 existing capture skip |
| Rail | 11 passed / 1 existing capture skip |
| Workspace/Dashboard | 11 passed |
| Home | 14 passed on combined source |
| Settings/manual creation | 10 passed on combined source |
| Intake and all R1.2b corrections | 30 passed / 1 existing opt-in preview skip across combined run and focused updated DEF-002 rerun |
| Project/icon regressions | 15 enabled cases passed across Chromium, Firefox, WebKit; all five Firefox cases rerun successfully in isolated output |
| Production-bundle R1.1a shell | 13 passed / 1 existing reference-capture skip on combined source |
| Extended production-bundle regression | 138 passed / 3 existing capture/preview skips on combined source |
| Additional intake regression configuration | 105 passed before the concurrent source merge |

These are separate runs, not a count of distinct tests. The first combined intake run retained an obsolete disabled-button expectation after the human's review-alert change; its updated focused rerun passed. The first combined Firefox run had an artifact-directory cleanup collision caused by an overlapping local focused run; no application assertion failed, and all five Firefox cases passed with independent output. Earlier source-mismatched, compile-failing, fixture-failing or interrupted attempts are not counted as passes. Full affected verification was repeated after integrating the human merge; the earlier 444-test gate alone does not establish this candidate's readiness.

Local Web logs are retained in ignored `artifacts/security-*.log`, `artifacts/security-combined-*.log`, audit JSON, installed-tree JSON, dependency-tree text and lock/evidence verification artifacts. Historical screenshot/manifest bytes and all pre-existing unstaged evidence/proxy changes remain outside the remediation commit; the evidence runner restores regenerated captures and verifies the original bytes. A separate final hash check verifies **622 historical evidence files with zero mismatches** against the pre-remediation snapshot. No unrelated historical evidence is committed. The central handoff's own complete local engineering/security gate passes, including 46 governance tests, secret scanning and the dependency audit.

### Mandatory exact-head GitHub verification

| Event | Exact source head | Mandatory workflow | Result |
|---|---|---|---|
| Push | `4b34134f6b63ed2a0890dc272f1eadee1713eaca` | [M1 independent quality gates](https://github.com/swapnilpuri/masd-web/actions/runs/49075609346) | Passed |
| Pull request | `4b34134f6b63ed2a0890dc272f1eadee1713eaca` | [M1 independent quality gates](https://github.com/swapnilpuri/masd-web/actions/runs/49075612752) | Passed |

Both workflows completed all 20 mandatory Run steps successfully on this exact source head, including engineering/security, the new Angular critical-CSS/CSP compatibility tests, authentication, the complete browser/accessibility/regression matrix and Docker. Event, source SHA, every mandatory step conclusion and the open draft PR's matching head were machine-checked; no mandatory step was skipped. CI snapshots are retained in Web's ignored `artifacts/security-ci-49075609346.json` and `artifacts/security-ci-49075612752.json`. The existing central draft #35 publishes this consolidated record; its own exact documentation head and mandatory CI are verified separately and recorded in PR metadata to avoid a self-referential documentation commit. No remediation blocker remains; prior acceptance limitations and independent review remain open.

### Preserved behavior, limitations and next action

The candidate retains local operation timestamps, fixed dismissible error pop-ups, durable draft recovery, explicit operation-specific provider authorization, idempotent finalization, project ownership/account isolation, Background Operations, and accepted UI/accessibility behavior, including the pending-suggestion correction merged by the human. No provider/API contract or database migration changed. Tests use transport fixtures; they do not establish new retained-service/provider acceptance. Actual second-account identity acceptance, native assistive-technology checks and every previous acceptance limitation remain open. No paid provider requests, live user-data changes, deployment, PR merge by this remediation, or subsequent milestone work occurred.

Next action after green exact-head CI: independent verification and consolidated R1.2b acceptance; retain both PRs as drafts. Resume from Web with `npm ci`, `node --test scripts/critical-css.test.cjs`, `uv run --frozen python -m scripts.check`, and `F_EVIDENCE_DIR=artifacts/security-intake npx playwright test --config playwright.intake.config.ts`. No merge/deployment authorization is implied.

## Consolidated DEF-003, DEF-004 and UX-004 correction — 2026-12-13

The starting open draft heads matched the local checkouts. Web #28 was `4b34134f6b63ed2a0890dc272f1eadee1713eaca`, Project Service #17 was `4d771dd1b72a382c6fadc0832d161a9dbeeaae9c`, Contracts #16 was `86f6eb701a1d954e60c14a350e1937329ef991af`, and Central #35 was `ba301d9200135832f0f9ada838ebc5abf9733fa6`. The corrections continue on the existing branches. Pre-existing Web evidence and proxy edits were excluded from both commits and capture output.

### Model eligibility and authorization

The baseline Project Service returned HTTP 422 with “Select configured available streaming models” when a disposable authenticated draft used Qwen as its default and allowed the three reported models. Its allowlist validator required enabled, available, streaming models. Web's allowlist checkboxes omitted the streaming check. The live Gateway catalog returned the following metadata during reproduction, and Ollama identified Nomic's capability as embedding.

| Catalog ID | Enabled | Availability | Streaming | Result |
|---|---|---|---|---|
| `ollama/qwen2.5:7b` | Yes | Available | Yes | Eligible |
| `openai/gpt-4.1-mini` | Yes | Available | Yes | Eligible metadata |
| `ollama/nomic-embed-text:latest` | Yes | Available | No | Rejected |

The corrected service returned HTTP 422 with an actionable message naming `ollama/nomic-embed-text:latest` and its lack of streaming text generation. Both runs verified an unchanged draft response after refusal and zero operations. Eligibility uses the catalog's capability, availability and enabled metadata. Current Gateway metadata was accurate, so the Gateway and its OpenAPI snapshot required no changes.

Web keeps historical selections visible, supplies a reason per unavailable model, and blocks AI and project creation while the relevant selections are invalid. An eligible allowed model must be the default. The default's checkbox is locked while that model is assigned. An operation override draws from eligible allowed models and leaves the default field alone. Refreshing the catalog clears stale eligibility during the request. Authoritative validation checks the saved draft version, membership, every allowed model and the disclosed provider before reserving the operation. Dispatch rechecks the selected model and provider. Draft saving still accepts incomplete selections and preserves edit content. Existing idempotent replays still return their recorded outcome, and each new attempt requires an explicit operation click. Error notifications track a distinct failure occurrence so the same text can reappear after dismissal.

The PostgreSQL live acceptance used the actual loopback Gateway, Agent and Ollama for explicit Qwen generation and refinement, checked persisted operation and provider evidence, and verified replay without a new call. GPT-4.1 mini was inspected for catalog metadata only. Cloud authorization, stale eligibility, an override outside the allowlist, invalid defaults, previously saved invalid models and provider changes were exercised using deterministic fixtures. The existing Project Service 0.17.0 wire shapes, error envelope and storage schema are compatible. Contracts #16 retains its verified head.

### Draft context and creation UI

The shell previously carried the last finalized project across the global Projects route, including create and resume queries. Home now clears the active project. A draft route clears the project ID, stored selection, staged result and pending lookup epoch before exposing its own name. Draft names are updated from the active edit buffer and draft IDs never populate the selected project ID. Project workspaces still select their authorized project from the route, and confirmed creation or idempotent recovery navigates to the returned finalized project. Existing leave guards and saved-draft recovery remain in use. Background Operations is reachable from the draft with global context.

The violet AI Model Configuration panel groups the default, expandable allowed models, operation override, provider disclosure, and Generate, Revise, Refresh and Retry controls. Idea entry, icon selection, details, suggestion review and explicit project creation remain in the existing responsive workspace. Browser coverage verifies default locking, keyboard expansion and selection, local/cloud disclosure, invalid selection recovery, live draft labels, refresh, zero unrelated project-scoped requests in draft context, and zero starts from configuring or saving models. The broader regression suite exercises pending suggestions, unsaved navigation, failure, canceled generation, recovered finalization and successful creation.

### Exact heads and verification

| Draft PR | Source head | Verification |
|---|---|---|
| [Web #28](https://github.com/swapnilpuri/masd-web/pull/28) | `ec73dddaedd1ab7341c827c17c13598bef5c7102` | Both [push](https://github.com/swapnilpuri/masd-web/actions/runs/49172885663) and [pull request](https://github.com/swapnilpuri/masd-web/actions/runs/49172889254) passed on the exact head. All 24 run steps, including the 20 workflow commands, passed in both runs. |
| [Project Service #17](https://github.com/swapnilpuri/masd-project-service/pull/17) | `3b076c16822c9fd3544ff1b1f6b60c5f62397a40` | Both [push](https://github.com/swapnilpuri/masd-project-service/actions/runs/49152229848) and [pull request](https://github.com/swapnilpuri/masd-project-service/actions/runs/49152234597) passed on the exact head. All six mandatory run steps succeeded in both workflows. |
| [Contracts #16](https://github.com/swapnilpuri/masd-contracts/pull/16) | `86f6eb701a1d954e60c14a350e1937329ef991af` | 129 local checks and 23 independently validated OpenAPI documents. Exact-head [push](https://github.com/swapnilpuri/masd-contracts/actions/runs/48114841972) and [pull request](https://github.com/swapnilpuri/masd-contracts/actions/runs/48114854507) passed. |
| [Central #35](https://github.com/swapnilpuri/MultiAgentSoftwareDelivery/pull/35) | The PR head containing this transition record | Central's local governance gate covers 46 tests, secret scanning and dependency auditing. The exact documentation head and its pull-request check are reported on the PR after publication. |

Web passed the full local engineering and security gate with **449 Angular tests**, 41 governance tests, a clean dependency audit and a production build. The nine authentication tests and three Angular critical-CSS/CSP tests passed. The exact Web head passed 34 intake browser tests, with one pre-existing opt-in preview skip. Local browser verification also passed Home, settings/manual creation, the Chromium/Firefox/WebKit project and icon matrix, keyboard and accessibility regressions, shell, rail, workspace and the production-bundle shell. The disposable browser matrix wrote captures outside the tracked historical evidence directories. The final local Web Docker build passed.

Project Service passed the full local engineering and security gate with PostgreSQL, **477 passed and two opt-in skips**. Both opt-in live tests passed separately with PostgreSQL, along with the Project Service 0.17.0 compatibility test. The finalized project and model eligibility checks passed without modifying retained project data. The Service Docker build and dependency audit passed.

The four captures use deterministic browser fixtures and show the draft header, eligible and ineligible models, a temporary cloud override and the operation disclosure. [Desktop Light](https://github.com/swapnilpuri/masd-web/blob/ec73dddaedd1ab7341c827c17c13598bef5c7102/docs/milestones/evidence/r1.2b-model-configuration/model-configuration-light-1440.png), [Desktop Dark](https://github.com/swapnilpuri/masd-web/blob/ec73dddaedd1ab7341c827c17c13598bef5c7102/docs/milestones/evidence/r1.2b-model-configuration/model-configuration-dark-1440.png), [Phone Light](https://github.com/swapnilpuri/masd-web/blob/ec73dddaedd1ab7341c827c17c13598bef5c7102/docs/milestones/evidence/r1.2b-model-configuration/model-configuration-light-390.png), [Phone Dark](https://github.com/swapnilpuri/masd-web/blob/ec73dddaedd1ab7341c827c17c13598bef5c7102/docs/milestones/evidence/r1.2b-model-configuration/model-configuration-dark-390.png).

The private preview is available with the existing development identity. The prior retained-account and assistive-technology limitations carry forward. [MASD Projects](http://127.0.0.1:4214/projects).

## Final publication and transition verification

The human confirmed product acceptance of the latest R1.2b functionality on December 13, 2026. This closes routine product retesting of the accepted corrections. Independent verification, branch-protection disposition and eventual manual merge authorization remain separate.

The implementation heads above passed all mandatory workflows. The documentation PR's successful check on the head containing this record completes publication preparation for `READY_FOR_FINAL_TRANSITION_VERIFICATION`. Central's `docs/**` branch receives its mandatory workflow through the pull-request trigger. GitHub annotated the Web CI run with a Node 20 action-runtime deprecation warning. The runner used Node 24 for those actions, and every mandatory step passed.

The published contract, the Project Service vendored copy and the Web vendored copy of Project Service OpenAPI 0.17.0 have the same SHA-256, `deafeba5299ee262a6e16625f707e52949aa33d46f5e8d8cd00c2a124300a9c9`. The Service compatibility test compares the published intake paths with runtime OpenAPI and validates a saved draft against the schema. Web uses the 0.17.0 `status=open` draft collection filter and the existing operation, error and finalization wire shapes. The eligibility changes tighten validation within those shapes.

The corrective commits add four fixture captures. The Web evidence diff contains only those additions, and all 46 pre-existing unrelated working-tree files matched their SHA-256 snapshot after publication. The local preview readiness endpoint returned HTTP 200.

GitHub reports `main` as unprotected in all four repositories. The private implementation repositories' protection endpoints returned a plan or visibility restriction. Central reports no applicable rules and an unprotected branch. Automated enforcement of required checks and approvals remains outstanding. The R1.2a branch-protection exception does not extend to this milestone. Obtain the authorized protection disposition before manual merge.

Independent exact-head approval remains outstanding on all four draft PRs. At preparation, none had a formal review or inline review thread. The independent reviewer should use the accepted product evidence, exact-head workflow results, cross-repository contract checks and the preserved limitations above. Resolve actionable findings and rerun mandatory CI on any successor head.

The eight R1.1b obligations, remaining R1.2a limitations and retained-environment R1.2b gaps remain recorded under [Preserved limitations and next action](#preserved-limitations-and-next-action). Retain the separately gated identity recovery and deployment/rollback work, native accessibility and cross-browser coverage gaps, second retained-account verification, and retained-environment sign-out/re-sign-in and service-interruption gaps for the transition package.

Recommended manual merge order after independent review, branch-protection disposition and human authorization:

1. **Contracts #16** publishes Project Service 0.17.0.
2. **Project Service #17** adds the compatible producer and durable intake behavior.
3. **Web #28** integrates the consumer against the published contract and producer.
4. **Central #35** records the coordinated implementation and closure evidence.

Check the current base, approved head and required checks immediately before each manual merge. The separate Full-Project Autonomous Engineering package governs the next implementation phase.
