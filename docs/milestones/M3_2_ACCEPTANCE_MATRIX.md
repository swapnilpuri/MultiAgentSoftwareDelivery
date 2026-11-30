# M3.2 — Acceptance and evidence matrix

Status: APPROVED PLAN — C.1 PARALLEL IMPLEMENTATION AUTHORIZED ONLY (v1.1). The [narrow C.1 sequencing amendment](M3_2C_1_SEQUENCING_HANDOFF.md) permits parallel Login implementation only. The criteria below are requirements, not execution results. Historical B/B.1 results and still-open gates are distinguished in the [publication handoff](M3_2_ROADMAP_V1_1_HANDOFF.md). No issue is closed.

Source: [UI-01 acceptance and traceability](../04-ui-ux/UI-01/ACCEPTANCE_AND_TRACEABILITY.md) (FC01–14, PW01–12, VC01–06, UI01 requirements); [issue register](../04-ui-ux/UI-01/DESIGN_ISSUE_REGISTER.md). The original tests and controls remain authoritative; this matrix adds delivery ownership and new scenarios, not replacements.

| Milestone | Mandatory observable acceptance | Planned verification |
|---|---|---|
| B / B.1 | Bounded foundation gate below; shared primitives retain functional behavior; theme System default and light/dark; storage denied/invalid fallback; visible keyboard focus and accessible names; contrast in actual rendered states | Component/unit, PW10–12 subsets, V01–07 |
| C | Actual configured sign-in only; same session across studios; safe return rejects external/API/protocol-relative targets; expiry masks private data; identity change clears private state; no auto-replay; route and alias parity, future entries nonexecuting, no bell/search | FC01/04/06/12/14; PW01/02/07/09/10; provider integration if authorized |
| D | Authorized loaded list with pagination; explicit local filter scope; empty vs error; global list independent of selection; guard rejection keeps old route; A→B→A race fenced; URL wins, no old child IDs; 403/404/503 handled; every project route prompts selection | FC02/08/11; PW03/04/09 |
| E | Valid create/edit/archive and model allowlist preserved; one confirmed create, unknown outcome not blindly retried; archived restrictions server-owned; read-only profile; truthful settings, no credentials or invented metrics | FC03/05/09; PW03/08/12 subset |
| F | F1–F8 below, no implicit provisioning or overwrite | Deterministic end-to-end, contract/security tests for additions, controlled live smoke if authorized |
| G | G1–G9 below; existing studio feature and approval regression | Existing integration + new deterministic UI/contract tests; controlled live smoke if authorized |
| H | H1–H6 below; no ungrounded durability/ETA/progress | FC07; PW05/06/07 with slow real service fixture |
| I | Consolidate parity; basic accessibility/dark/responsive checks remain mandatory in every earlier increment. All applicable FC/VC, 320/768/1280/1600 CSS px; 200% text and 400% page zoom where applicable; keyboard-only, focus return, contrast, reduced motion, forced colors, actual light/dark and mobile | PW10/11/12; manual accessibility and visual review; browser policy confirmed before acceptance |
| J | All authorized outcomes and regression; independent builds, compatible API versions, actual cross-service smoke and exact-head CI; all comments resolved; human acceptance | PW01–12 and applicable F/G/H scenarios, affected repo full checks, integration and review evidence |

## Bounded foundation acceptance and DS-01–12

The [current roadmap foundation gate](M3_2_IMPLEMENTATION_ROADMAP.md#minimum-remaining-foundation-gate) preserves every DS criterion and is required before C.1. Historical technical results are reusable only for matching source/environment; they do not imply human acceptance.

- DS-01/02/03/08/11: retain reported technical evidence; validate applicability and exact source identity.
- DS-04/05/06/09: shared-primitive tests and approved representative primitive comparisons, actual native 200%/400% zoom and screen-reader checks, focus/announcements/reflow; retain forced-colors/reduced-motion checks.
- DS-07: owner-approved ENV-AUTH-01 disposition and all original 15 scenarios passing on the final corrective frontend image; diagnose post-login failures separately.
- DS-10: exact-final-head mandatory CI/source relationship, independent review of inherited B plus corrections; configured reviewer unavailable means BLOCKED until available or an explicitly approved alternative covers the same scope.
- DS-12: reconcile all evidence, independent Web UI review and explicit human acceptance; separate human merge. No blanket waiver.

Permanent old-page visual regression baselines move to each redesigned-page increment. Preserve old captures as historical diagnostics, primitive tests, existing semantic/security/geometry smoke and already approved unrelated baselines until reviewed successors exist. No repeated unchanged identity failures or unnecessary full-suite reruns; mandatory checks remain mandatory.

## Added AI and operation scenarios

| ID | Observable pass criterion |
|---|---|
| F1 | Natural-language input produces a structured, schema-validated proposal with editable metadata, goals, requirements and technology preferences; malformed output fails safely |
| F2 | User edits survive generation and feedback; diff preview and explicit apply; stale response after edit rejected |
| F3 | Failure, timeout and cancellation keep user input; retry explicitly controlled; no silent provider fallback |
| F4 | Only explicit Create submits validated ProjectInput with current model consent; no implicit project or provisioning |
| F5 | Unknown create outcome reconciles actual state before retry; no unsupported idempotency claim |
| F6 | Character/file counters match server capability and validation; unsupported types rejected; source privacy and no secrets |
| F7 | Dirty cancel/leave guarded; no draft restoration claim absent approved persistence |
| F8 | If durable draft separately approved: owner/tenant isolation, retention/deletion, expiry/reload recovery, version conflicts and cancellation tested; otherwise issue remains partly open |
| G1 | Free-form prompt, detailed response with existing rich rendering, history and follow-ups; no rigid form replacing chat |
| G2 | Supported PDF/text/transcript/source-link imports, actual limits, inaccessible URL fallback; preserve SSRF/untrusted-source safeguards |
| G3 | Selected source content promotes with stored version/hash and lineage to correct owning artifact; no Markdown bypass of typed canonical package |
| G4 | Edit/refine/feedback preserves concurrent edits and version ownership; compare actual persisted revisions; missing functions require design approval |
| G5 | Authorized human approval of exact revision/hash, stale and unauthorized approval refused; generation alone never approves |
| G6 | Approved PRD pins architecture source; drift/rebase and downstream consistency verified; no invented impact figures |
| G7 | Existing stories, traceability, C4, export, review, comparison and artifact routes remain functional |
| G8 | No future UX/plan/agent execution or approval simulated; unsupported workspace capabilities remain open |
| G9 | Correct WF-005 identifier and draft/approval labels in new render evidence; approved historical bytes unchanged |
| H1 | Actual nonterminal Requirements/Architecture operation before navigation; reload/switch retains same authorized operation ID |
| H2 | Drawer follows authorized jobs across projects; history scoped to selected project and bounded result; 403, stale, empty, error, cancelled distinct |
| H3 | Cancel/completion race uses server truth; retry only known failure with appropriate new key; uncertain start reconciles original key |
| H4 | Closing drawer never cancels; expiry masks, same identity reconciles, different identity clears private state |
| H5 | Interrupted restart is truthful failed/interrupted state; Discovery stream-bound limitation disclosed; no fake queue, pause/resume, steps, percent, ETA or logs |
| H6 | New render evidence uses correct IDs and no premature milestone-approval label; original PNGs unchanged |

## Deferred issue verification

M3.3A: disconnect, navigation, restart, partial output, authorization, reattachment, idempotency and cancellation tests. M3.3B: actual event measurements, ordered/versioned stages and unknown indeterminate. M3.3C: authorized sanitized logs, retention, redaction and valid ETA uncertainty; omit when unknown. M3.3D: restart/lease/duplicate/bounded concurrency tests. M3.3E: safe checkpoint recovery, cancellation races and no duplicated side effects. M4+: only implemented authorized agent jobs, no fabricated operations. Exact contracts and acceptance elaboration require later human approval.

## Page and variant evidence contract

1. Before work, identify exact wireframe asset/hash, written reconciliation, controls/routes, issue IDs, API capabilities, required states and exclusions. Resolve unsupported promises and contract conflicts explicitly.
2. Capture actual Angular product browser screenshots beside the approved wireframe. Include intended-vs-actual layout/content comparison and justified deviations. Generated images and primitive-only harness captures cannot stand in for product screenshots.
3. Include reference-size composition, applicable 320/768/1280/1600 CSS widths, light/dark with identical deterministic fixtures, and loading/error/empty/pending/expired variants as relevant. Record source SHA/image, route, fixture, browser/version, OS/fonts, viewport/scale, theme, locale/timezone. Label fixture screenshots versus actual-service evidence; UI fixtures do not establish backend authorization/durability.
4. Human accepts actual page against reference and written specification; only accepted browser captures become regression baselines. Wireframe comparison checks design fidelity; browser-to-browser diffs check subsequent regression. No automatic promotion/update-snapshots.
5. Proposed maxDiffPixelRatio 0.005 requires human approval with environment/baseline identities. Preserve expected/actual/diff; diagnose font/antialiasing differences, never enlarge tolerances or mask controls to hide regressions. Windows/Linux baselines are distinct unless approved otherwise.
6. Per-page functional, keyboard/focus, announcements, contrast, native zoom/reflow and applicable screen-reader testing; preserve forced colors/reduced motion. Preserve session/CSRF, safe return, owner/tenant checks, model consent, stale responses, unknown mutation outcome reconciliation and exact revision/hash human approval wherever applicable. No fake provider fallback or unsupported durability claims.
7. Focused tests during development, mandatory full affected-repository checks at completion, exact-head CI and independent builds; actual service integration distinct from syntax/fixture checks. Existing semantic regressions remain even when selectors need adaptation. Final J consolidates; it does not defer basic per-page correctness.
8. Record issue → control → test → evidence → SHA/image → PR → human decision, with PASS/FAIL/BLOCKED/SKIPPED/NOT EXECUTED. Independent review, actionable comments addressed, applicable threads resolved, human acceptance and separate human merge remain required.

The visible increments and dependency graph are defined once in the [roadmap](M3_2_IMPLEMENTATION_ROADMAP.md#delivery-slices-and-complete-wireframe-ownership). Apply this contract separately at C.1–C.6, D.1–D.3, E, F, G, H.1, H.2 and I; J consolidates integrated acceptance. Manual project CRUD alone does not satisfy F; legacy dashboard restyling alone does not satisfy G.

Browser policy remains an explicit decision gate: recommend blocking Chromium and supported Firefox/WebKit smoke; roadmap approval endorses strategy without approving candidate baseline identities/environments, reviewer substitution or unexecuted checks. Proposed 0.005 tolerance requires explicit baseline/environment approval. Firefox/WebKit NOT EXECUTED in the inspected B.1 evidence.

## Test and delivery evidence

Use deterministic provider/fixtures in CI (two authorized projects, archived project, second identity/tenant, >30 projects, empty account). Use actual services for authorization and durability, not mocked UI alone. Controlled live-model smoke requires available configured provider, cost/privacy consent and explicit quality limitations. Do not assume commercial credentials. Proposed browser policy: Chromium blocking; Firefox/WebKit smoke before acceptance subject to supported-platform confirmation. Proposed deterministic visual diff ratio 0.005, human-approved application screenshot baselines; never auto-update to hide regressions. Generated wireframes are visual references, not browser baselines.

Run focused tests per batch, full affected-repository checks at completion per quality gates (including web lint/types/unit/build/audit; service Docker build; contract/Compose checks as applicable). Record actual integration startup/smoke separately from syntax validation. Record command, environment, repository SHA, fixture, browser/version, viewport/theme, counts, traces, screenshots and PASS/FAIL/SKIPPED/BLOCKED/NOT EXECUTED. Required failures block readiness. Review exact final PR head, address every actionable comment, resolve applicable threads; unavailable reviewer is not pass. Human review/merge and functional acceptance separate. Record issue ID → milestone → test → evidence → SHA → PR → human decision; no closure until evidence and review. No application tests run for this planning package.

## Expanded C.1 acceptance overlay

The explicit human expansion supersedes configuration-only LG01/LG02 for this increment: Google/Microsoft and hosted email/password coexist within Keycloak; registration requires verified email and least-privilege enrollment, recovery uses expiring single-use provider actions and generic responses. Visible Create an account/Forgot password entries lead to configured actions or truthful setup guidance. Keep WF-001 composition, tokens and all existing accessibility/security requirements. Fixture evidence is separate from live handoff, actual email and retained continuity. C.1 is PARTIAL; UI01-001-01 stays allocated to M3.2C and open. [Dependencies, activation policies and gates](M3_2C_1_SEQUENCING_HANDOFF.md#expanded-authentication-checkpoint). Original source, 21 allocations and 15 asset owners unchanged.
