# R1.2a — Home / Projects and persistent icons

Status: corrective implementation and focused live verification completed on December 6, 2026; ready for human product acceptance and focused independent assessment. Exact-head CI and formal review results are authoritative on the existing PRs. Human merge authorization remains gated. No merge or production deployment authorized. R1.2b has not started.

## Source and dependencies

Branch in each owning repository: `feature/r12a-projects`.

| Repository | Verified base | Candidate / PR |
|---|---|---|
| masd-contracts | `938de047a1d5077030000d7393c2f3a6806401fd` | `d1ffc3130ade87c76a74a1260336a00c312fed59`, [PR 15](https://github.com/swapnilpuri/masd-contracts/pull/15) |
| masd-project-service | `3f7e345168e2affbd7ebdcf72e8485b14bfd1f27` | `15ba28b291d74e2bb871192efe1d6bf249802788`, [PR 16](https://github.com/swapnilpuri/masd-project-service/pull/16) |
| masd-web | `a7a09685b90db9ab7161ff8a36540b836ea0db38` | [PR 27](https://github.com/swapnilpuri/masd-web/pull/27); exact final head in PR |

Dependency order: contracts 0.14.0, additive migration/service, Web, integrated acceptance. This is coordination, not merge authorization. The other repositories were not changed.

Design authority: actual `Downloads/MASD-wireframes-v4.2-WF024.zip`, extracted outside repositories to `C:/Projects/msad/r12a-reference`. Its earlier internal directory name is retained; WF024 and v3.8.4/v3.8.5 acceptance records were inspected. Home and WF003 were rendered and inspected in native Chrome. The twelve `create.js` identifiers match the approved catalog exactly.


## December 6 corrective verification (supersedes historical gaps below)

All ten original Sourcery findings were valid and corrected; thread closure alone
was not treated as verification. Contract candidate remains 0.14.0 (not remotely
published); migration revision remains 0012_project_icon. Historical snapshots stay
unchanged, and the corrected candidate is byte-identical in all three repositories.

| Original finding | Correction and evidence |
|---|---|
| 1. Contract create/update defaults | PUT uses ProjectUpdate without an advertised icon default; creation retains Folder. Contract validation and service schema tests pass. |
| 2. Required response icon | ProjectView requires icon_key and has no fallback response default. |
| 3. Concurrent downgrade mutation | PostgreSQL ACCESS EXCLUSIVE lock precedes the value check and survives through DDL; SQLite takes its writer lock first. Actual concurrent PostgreSQL update test confirms downgrade waits, sees the committed plant selection and refuses loss. |
| 4. 0011/0012 rollout/rollback | Service README specifies a pinned, reproducible pre-icon bridge build deployed before migration. Bridge accepts both revisions, preserves icon data through legacy CRUD and omits automatic old-tree migrations on restart. Disposable bridge subprocess test passes. Original 0011 image is explicitly prohibited after 0012; retain additive schema on application rollback. No production rollout performed. |
| 5. Service generated update defaults | Update route consumes ProjectUpdate; omitted icon is skipped while unrelated full-update semantics remain. Null/invalid icons remain rejected. |
| 6. Web fallback overwrites | Untouched edit icons are omitted from PUT. Tests cover absent and future stored keys, unrelated edits and explicit human icon selection. |
| 7. Uncertain creation duplicates | Account/tenant-scoped local marker is written before POST and survives reload/in-flight navigation. Closing a draft retains the block. Pending, failed or stale list refresh cannot unlock it. A successful authorized list refresh plus explicit human acknowledgement is required before another creation. No project content or credentials are stored. Storage failure blocks creation. This is bounded recovery, not durable intake or server-side exactly-once creation. |
| 8. README versions | M0 0.1.0 text is explicitly historical; 0.14.0 is the current review candidate. |
| 9. Grid assertion | Browser test verifies grid container active and Grid aria-pressed=true after switching from List. |
| 10. Clear filters assertion | Browser test verifies no-matches disappears and all 30 fixture cards return. |

Local mandatory gates: contracts **126 passed** with 20 OpenAPI documents validated;
service **450 passed** against separate disposable PostgreSQL 17, plus lint, format,
mypy, governance, secret scan and dependency audit; Web **413 Angular + 41 governance
passed**, lint/typecheck/format/production build, secret scan and dependency audits.
Service secret scan initially flagged the public pinned bridge commit SHA; it is
explicitly annotated as nonsecret metadata and the unchanged scanner passes.
Focused browser suite: **12 passed**, then the three Home cases passed after fixing
the new assertion to match the actual 30-card fixture. Combined coverage: all 15
cases across Chromium/Firefox/WebKit. New recovery unit tests exercise pending and
failed refresh, draft discard, reload during POST, repeat-submit suppression and
tenant fencing. Existing advisory build warnings remain below error thresholds.

Actual native Chrome verification at http://127.0.0.1:4214/projects:

- Settings shows OpenAI Available (2 of 2), GPT-4.1 mini and GPT-4.1 available;
  Qwen 2.5 7B and other installed Ollama catalog models remain available. The
  embedding model is correctly unavailable for streaming in the default selector.
- Existing AI project's Response model dropdown contains only its authorized Qwen;
  OpenAI cannot be selected there. No existing model authorization was changed.
- New-project default/allowed selectors expose both OpenAI models and Ollama;
  provider consent is explicit. Synthetic manual draft review displayed GPT-4.1
  mini as default and authorized model. Final creation was not confirmed; draft
  discarded and the first account's three projects remained listed.
- No credentials were visible in inspected application UI. Source response models
  restrict the catalog/provider responses to metadata; no credential file or API
  key page was inspected. No raw authenticated response capture was retained.
- Human explicitly declined paid inference: no OpenAI generation, streaming, usage
  or actual inference success is claimed. Availability means catalog/configuration.
- Human signed into a separate existing account. It listed zero projects; first
  account's known project settings returned Project not found. A temporary local
  probe checked the second tenant and stable session before GET/PUT, both **404**.
  It attempted only synthetic icon/project metadata, never provider inference.
  The probe file was removed afterward. Accounts/tenants/ownership were unchanged.

Only local Web and BFF were restarted using their existing approved launchers;
BFF readiness and Web returned 200. Gateway/Agent/Ollama, Keycloak/PostgreSQL and
persistent volumes were retained. No development migration, downgrade or reset
was repeated. Previously verified data-preservation evidence remains applicable.
The session ends signed into the second account; the owner can sign back in for
product acceptance. Historical screenshot working-tree changes remain excluded.

Contracts exact-head CI passed and Sourcery submitted APPROVED on the corrected
candidate. Service/Web final CI and renewed reviews must be read on PR 16/27 for
their exact final heads; no older green result substitutes for those results.
Independent product/architecture assessment and human merge authorization remain
separate from automated checks. All eight R1.1b obligations, ENV-AUTH-01 R0 and the
separately gated recovery, plus branch-protection improvement remain open. The
R1.1b PR-specific exception does not extend to R1.2a. No R1.2b or Intelligent Model
Management work was started, and no merge or production deployment was performed.

## Implemented behavior

- Home welcome banner, engineering illustration, four informational capability highlights, violet description rule and semibold typography. Uses theme tokens and local vector paths. No lifecycle percentages, fabricated activity or agent counts were added.
- Existing authorized paginated listing, loaded-page filtering/sorting, grid/list view, retries, stale-response protection and selection guidance retained. Import opens a truthful deferred notice. No Home export action.
- Shared native-radio icon picker, visible selection preview, keyboard/focus behavior, safe Folder fallback. Same registry on cards, settings, project picker, Dashboard context and shared breadcrumb header. Icon edits participate in existing unsaved-change checks.
- Existing manual and AI creation APIs reused. New-project UI requires name and summary; backend old-client requirements remain unchanged. AI generation/refinement cannot overwrite or transmit icon metadata.
- Both creation modes require a review modal with name, summary, icon and authorized model configuration. Duplicate pending submission and uncertain-outcome safeguards retained. Success opens the returned ID; navigation failure provides an existing-project recovery link.
- PostgreSQL `0012_project_icon`: non-null bounded string, Folder server default and CHECK catalog. Full updates skip only an omitted icon; unrelated fields keep full-update semantics. Explicit null/invalid icons rejected. Archive and ownership/tenant authorization retained.
- Contract 0.14.0 is identically vendored in all three repositories. Historical snapshots and intake schemas remain unchanged. Strict response-schema consumers must consume the new contract to accept its additive response property.

## Verification

| Check | Disposition / evidence |
|---|---|
| Contracts mandatory gates | PASS: 126 tests, OpenAPI (20 documents), lint/format/mypy, secret scan, dependency audit |
| Contracts exact-head CI | PASS: [PR run](https://github.com/swapnilpuri/masd-contracts/actions/runs/47611787049), [push run](https://github.com/swapnilpuri/masd-contracts/actions/runs/47611760774) |
| Service mandatory local gates | PASS: 440 tests, 7 skipped; lint/format/mypy, governance, secret scan, dependency audit |
| Service exact-head CI | PASS: [PR run](https://github.com/swapnilpuri/masd-project-service/actions/runs/47612128842), [push run](https://github.com/swapnilpuri/masd-project-service/actions/runs/47612121973) |
| Focused disposable PostgreSQL 17 | PASS: 62 tests; migration preserves IDs, owners, tenants, all original fields/timestamps and conversations; defaults, constraints, guarded downgrade, old-client updates, archive, restart, readiness and cross-owner access |
| Angular mandatory gates | PASS: 408 unit tests; 41 Python governance tests, lint, typecheck, format, production build, secret scan and both dependency audits. Final exact-head CI recorded in PR |
| R1.2a browser transport tests | PASS: 15 tests across Chromium/Firefox/WebKit; desktop light and narrow dark, keyboard radio selection, creation confirmation/navigation, AI revisions and uncertain mutation. These use explicit fixtures, not live services |
| Existing affected browser regressions | Home 14 PASS; settings 10 PASS across suite plus corrected capture rerun; intake 11 PASS / 1 standalone-preview skip across suite plus corrected capture rerun; foundation 51 PASS across suite plus corrected heading/contrast reruns |
| Actual development migration | PASS, separately human approved. Private pg_dump backup at `masd-project-service/artifacts/r12a-development/before-0012.dump`; evidence `migration.json`. Every existing table count and content digest identical before/after; one project receives Folder |
| Actual BFF/Web readiness | PASS: BFF `/api/v1/ready` and Web `/signin` return 200; dedicated ports 18453/4214 |
| Actual authenticated manual/icon journeys | PASS in existing regular Chrome session: create Agriculture, explicit review, returned-ID Dashboard/header, PostgreSQL plant retrieval, refresh, owner settings change to Innovation, PostgreSQL rocket retrieval and settings refresh |
| Actual AI generation | PASS: human-approved dedicated loopback Gateway/Agent and real local Ollama qwen2.5:7b. Explicit browser consent, generation, apply, revision, apply, Agriculture retained, review and creation through the existing APIs. No paid calls |
| Logout/sign-in icon persistence | PASS: signed-out state observed; human reauthenticated in the same regular Chrome profile. Home shows all three persisted icons; manual project reopened successfully |
| Second-account live isolation | PASS December 6: human signed into the existing second account; its list had zero projects, first-account settings were unavailable, and same-origin authenticated GET and PUT (including icon) both returned 404. Temporary guarded probe removed; no identity or project changes |
| Human product acceptance / independent review | NOT EXECUTED |

Initial full service regression exposed one immutable-contract test that rejected the new additive field. It now validates the projected original payload against M1 and the complete payload against 0.14.0. Final mandatory suite passed. SQLite migration preserves original unnamed constraints when batch recreation is required; PostgreSQL alters in place.

Build emits advisory bundle/style warnings below existing error thresholds. Gates were not relaxed. Historical screenshot captures regenerated by existing browser suites remain unstaged: automatic review rejected directory-wide cleanup; no unrelated changes were discarded. Use the product, not old evidence screenshots, for acceptance.

## Runtime and recovery

Actual application: http://127.0.0.1:4214/projects. Sign-in: `/signin`. Human credentials are entered only into the provider browser flow, never chat. The actual acceptance used the existing signed-in regular Chrome session through native UI controls. The separate test Chromium remained unauthenticated and supplied no live PASS evidence. Private operational receipts are under ignored `masd-project-service/artifacts/r12a-development/`; three representative product screenshots are under `masd-web/artifacts/r12a-live/`.

Dedicated target `masd-c1-live-validation`: existing Keycloak/edge/PostgreSQL containers and volumes retained. Historical protected environment was not started or modified. Migration backup contains private data and must remain outside Git. Application rollback should retain the additive schema and icon values; do not downgrade automatically. A selected non-Folder icon prevents downgrade unless explicitly overridden after backup.

Local operational entry points are `C:/Projects/msad/r12a-live-bff.py` and the current Web Architect server using `artifacts/r12a-proxy.json`. These reuse the existing approved private OIDC profile. Separately human-approved local adapters use loopback Gateway 18561, Agent 18563 and installed Ollama 11434. Private generated service credentials are in ignored `artifacts/r12a-development/adapters.json`; launcher `C:/Projects/msad/r12a-local-model.py` reuses existing owning Gateway source and the byte-identical accepted Agent implementation from `m32f-agent`. Existing Gateway 8001 remains unchanged. No realm imports, identity rebinding, ownership changes or authentication-policy changes were made.

## Acceptance walkthrough

1. Sign in at the application URL. Inspect welcome banner, descriptions, count and Import notice.
2. Exercise search/filter/sort on loaded results, pagination and grid/list.
3. Create manually, enter name/summary, select Agriculture and authorize a configured model. Review, return/edit, then confirm.
4. Refresh the created Dashboard; open settings, change the icon, save and refresh.
5. Sign out/in and reopen; use a second account to verify denial.
6. With an approved provider/local adapter, explicitly consent and generate an AI proposal. Select an icon, revise/apply/dismiss suggestions and verify it remains selected. Review and confirm creation.
7. Exercise System/Light/Dark and a narrow viewport. Confirm no global Export and no simulated successful import.

HOME-01/02/03 and UX-01/02 have source reconciliation and rendered automated evidence; final visual acceptance remains human-owned. HOME-04–10, ICON-01/04/05/06/07 and CREATE-03–06 have automated coverage; actual-service criteria remain separately gated. ICON-02 has PostgreSQL evidence. CREATE-01/02 and ICON-03 now have actual authenticated product evidence, including human sign-out/sign-in. ICON-06 has disposable ownership/tenant tests; live second-account verification subsequently passed. ENG-01 remains pending final Web exact-head CI and independent review. REG-01 is bounded to executed regressions and prior unchanged auth evidence.

## Carry-forward obligations and next task

Preserve all eight R1.1b obligations: Microsoft AUTH-06 access_denied; fresh registration/actual email verification AUTH-09; ENV-AUTH-01 historical identity compatibility; retained-user access; spoken screen-reader verification; remaining native accessibility; broader Firefox/WebKit feature regression; actual old-password rejection. Preserve R0 protection and separately gated recovery. Automated GitHub branch protection remains an outstanding governance improvement; the R1.1b PR-specific exception does not apply here.

Actual projects: manual `0b9da88c-1734-431c-836e-e4d8a7e87467` (plant at creation, rocket after authorized edit); AI `0c985e68-23f1-4b8c-9441-4dc3b578c19b` (plant). Read-only PostgreSQL verification confirmed the original development project remains byte-identical for all original fields, ownership and timestamps. Private receipts: `live-journeys.json`, `migration.json` and `actual-local-proposal.json`.

Next: inspect final exact-head CI and reviews on the existing PRs, then human product acceptance and merge authorization. Second-account live isolation subsequently passed; see the corrective verification below. Do not merge or begin R1.2b.

Resume checks: `uv run --frozen python -m scripts.check` in each owning repository; service PostgreSQL tests use `MASD_TEST_DATABASE_URL` pointing only to disposable PostgreSQL. Web: `npx playwright test --config playwright.r12a.config.ts` and existing home/settings/intake/foundation configs. Query exact candidate SHAs with `git rev-parse HEAD` and CI with `gh run list --branch feature/r12a-projects`.

Representative actual screenshots (local private artifacts, not fixture evidence): `artifacts/r12a-live/home-after-signin.jpg`, `creation-review.jpg`, and `settings-refreshed.jpg`. Compare Home against the approved package `app.js`/`polish.css` and v3.8.5 acceptance, and creation against `create.html`/`create.css`/`create.js`. The shared workspace title icon was corrected after actual-service inspection and is covered by a browser assertion.
