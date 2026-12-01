# M3.2C.1 sequencing amendment

Status: **C.1 PARTIAL**; expanded hosted authentication implemented/tested in isolation; live and mandatory acceptance gates remain open.
Central source/base: `3cfa89795a8d0c03a6c48d45aabe381e715d9968` (merged #32).
Branch: `docs/m3.2c.1-sequencing`. Current delivery SHA/CI: companion PR checkpoint.

The human explicitly approved starting C.1 in parallel with the remaining B.1 foundation work in ChatGPT. This supersedes the v1.1 completed-B/B.1 prerequisite for starting C.1 only. Authorization covers frontend implementation, necessary tests, compact documentation, isolated branch/commit/push, draft PR and in-scope remediation. Merge, deployment, recovery and later increments are excluded. Every acceptance, security, accessibility, CI, independent-review and human gate remains in force. No approval of Login baselines/tolerance or extension of the PR #16 alternative-review authorization is inferred.

Web delivery stacks on verified open/draft #16 head `24214b887ea5a39349b7be6678303923eb53e180`, branch `feat/m3.2c.1-login`; its handoff is `docs/milestones/M3_2C_1_HANDOFF.md`. It cannot merge before foundation disposition. H4 applies only through `5adb01bb5f2bb247330da08ed3c1ca9a1c797c77`; H1 identities and guards remain. H2 Chromium-only approval is foundation-specific. H3 remains incomplete: later human feedback supports busy-dismissal/normal Close only, with no inferred zoom/AT/environment results. ENV-AUTH-01, corrected-image original 15 scenarios, H5 and #16 merge remain open.

Only derived roadmap/acceptance/dependency text changes. Original approved source, historical decisions, all 21 primary allocations (14/6/1), all 15 asset owners and every later scope remain unchanged. No application/identity/service change in this companion branch. No waiting for companion merge is required to implement under the explicit authorization.

Validation: mandatory central checks and exact-head CI are recorded in the companion PR checkpoint. Independent review and human merge remain required. Resume: `git status --short --branch`; `uv run --frozen python -m scripts.check`; inspect companion PR comments/reviews/threads once available. No foundation closure or later task is authorized here.

## Expanded authentication checkpoint

Status: **C.1 PARTIAL**. The human explicitly expanded the earlier frontend/configuration-only scope to Google/Microsoft, hosted email/password, account creation with verification and provider-issued expiring single-use recovery. Necessary implementation/tests/configuration proposals, separate branches, commits/push/draft PRs and in-scope fixes are authorized. No merge, deployment, provider-console/production changes, retained recovery/restart/rebind/reset or C.2. This is the single scope/dependency checkpoint; PR exact-head CI and image IDs will be attached here after publication.

| Owner / branch | Scope / dependency |
|---|---|
| Web #17 `feat/m3.2c.1-login` | Preserve stacked #16 base 24214b8; additive public action consumer and visible registration/recovery links; actual Angular product and screenshots |
| Contracts `feature/m32c1-auth-journeys` | Add immutable Project Service 0.12.0; all 0.1.0â€“0.11.0 snapshots preserved |
| Project Service `feature/m32c1-auth-journeys` | Existing OIDC/BFF only: fixed action IDs, state/nonce/PKCE, verified-email/explicit-tenant boundary, no new password authority |
| Infrastructure `feature/m32c1-auth-journeys` | Review-only realm renderer, hosted theme and ignored-secret instructions; separate ephemeral Keycloak/email fixtures; retained mounted realm untouched |

Installed provider is Keycloak 26.4, public issuer `http://127.0.0.1:4400/auth/realms/masd`, BFF callback `http://127.0.0.1:4400/api/v1/auth/oidc/callback`. Exact Google/Microsoft broker callbacks, server-only names, proposed single-organization Microsoft audience and local secret-store instructions are in infrastructure `keycloak/auth-setup.md`. Configuration presence was read without disclosing values: existing OIDC secret SET; mounted seed has no social providers/SMTP and disables registration/reset. Effective console configuration and live external credentials remain unverified; no console change attempted.

Proposed enrollment is administrator-assigned `masd-user` plus an explicitly authorized tenant, no automatic project grants, approver or shared tenant. Self-registration grants no application access pending approval. Production registration also stays disabled because Keycloak 26.4's default duplicate-registration response distinguishes existing identities. Generic theme copy is insufficient privacy protection; a reviewed provider-side solution is required before enabling `oidc_registration_privacy_reviewed`. Reset/resend throttle and SSO-revocation policy require provider-edge review/verification. Existing BFF renewal observes provider revocation at its configured interval, not instantly. No email-only account merge or retained identity workaround.

Previews: retained product 4203 is not claimed available while retained services remain stopped; isolated actual product `http://127.0.0.1:4213/signin`; one review index `http://127.0.0.1:4206/evidence/m3.2c.1/review.html`. Current isolated policy identity/email resources use project `masd-c1-auth-policy-fixture` and new ports/storage; this is not retained-data acceptance. Fresh screenshots are candidate evidence, not approved baselines. Human native 200%/400% interaction and screen reader remain NOT EXECUTED for the expanded UI.

Required independent review remains BLOCKED by the already-recorded configured Sourcery weekly budget; do not request it again or infer author verification/#16 H4 as substitute. CI, live Google/Microsoft, real email, reviewed enrollment/privacy/throttle/session policy, visual/manual acceptance and foundation disposition remain independent gates. Preserve foundation H3, ENV-AUTH-01, the original 15 corrected-foundation-image scenarios, new-image integration and H5 separately. Original approved source, all 21 allocations and all 15 asset owners unchanged.

### Published dependency heads and final local evidence

| Draft PR | Exact delivery head |
|---|---|
| [Web #17](https://github.com/swapnilpuri/masd-web/pull/17) | `44b6eb92121fdebad3af9176738fc9664c413f04` |
| [Contracts #13](https://github.com/swapnilpuri/masd-contracts/pull/13) | `d6bc2ab39cb0c32d1a2b5a68683803251efc2359` |
| [Project Service #14](https://github.com/swapnilpuri/masd-project-service/pull/14) | `4155ec82544c255bc8c0997acb1b560bb853a415` |
| [Infrastructure #13](https://github.com/swapnilpuri/masd-infrastructure/pull/13) | `a7ac960a4d73f7f52511c3c783a0a1649261fd5f` |
| [Central #33](https://github.com/swapnilpuri/MultiAgentSoftwareDelivery/pull/33) | This branch's final head; exact-head CI in PR checkpoint |

Mandatory local gates PASS: Web 41 Python/341 Angular full gates; affected final 342 Angular + build/lint/types/audits; Project Service 397 PASS/7 SQLite skips, all seven covered in disposable PostgreSQL 64 PASS, affected final auth PostgreSQL 57 PASS; contracts 123 PASS plus final contract validation; infrastructure 92 PASS/1 opt-in skip plus Compose/lint/types/scan; central 46 PASS. Secret scans zero and audits clean. Actual product Chromium: expanded Login 48 PASS plus affected recovery-status captures 4 PASS, foundation 51 PASS; isolated Keycloak/email hosted journeys 5 PASS plus required-field/password-policy/confirmation validation PASS, including signed-action expiry, invalid/used links and least-privilege denial. No live Google/Microsoft or external email PASS. One read-only effective-admin configuration inspection was unavailable (HTTPError); no retry, recovery or console change. Mounted configuration evidence is not represented as a complete effective-console export.

Three local independent image builds PASS, not deployed. Immutable source/image relationships are committed in each owning repo's `docs/milestones/evidence/m3.2c.1/image-provenance.json` (Web: `auth-expansion/image-provenance.json`). Web runtime source `48c093bb53a9d3456aa275c10efe3097bad2dad5`; BFF `9af0e68802bb996ab07d58580fe98200a36261b6`; hosted theme `3773cb9c9e67097aaa2a15bbcd6b32cdf1802a5f`. Those runtime images remain reusable for unchanged Web/BFF application sources. The optional provider policy image is separately rebuilt from the new infrastructure source head; its provenance is in the PR checkpoint. No build/deployment coupling introduced.

The one review index now preserves original candidates and adds 62 current captures with explicit product-transport versus real isolated-provider labels, light/dark and narrow views; one manifest preserves reference/source hashes. None is an approved screenshot baseline. Human native zoom/screen reader and visual acceptance remain NOT EXECUTED/open.


### Approved isolated-live preparation and control verification

The human approved administrator-assigned enrollment, public registration disabled, recovery edge 5 POSTs/min/IP with burst 5, generic 60-second resend cooldown, mandatory sign-in/session revocation after reset and normal BFF renewal within 60 seconds. Approval is limited to isolated live validation. No unresolved public-registration privacy policy is activated. No provider-console, retained environment, recovery, merge or C.2 work is authorized.

Infrastructure's existing `keycloak/auth-setup.md` is the single setup checklist. The separate, unapplied live proposal uses realm `masd-c1-live`, broker edge `http://127.0.0.1:18450/auth/realms/masd-c1-live`, Google callback ending `/broker/google/endpoint`, Microsoft callback ending `/broker/microsoft/endpoint`, and BFF callback `http://127.0.0.1:4214/api/v1/auth/oidc/callback`. Google credentials, Microsoft credentials/explicit organization tenant, and SMTP/sender keys are absent from inspected private files/environment; no values were disclosed. New private client/session secrets and dedicated storage are generated separately. The preparer never starts/applies live resources; all five LIVE cases remain NOT EXECUTED. Registration/verification remains BLOCKED by disabled public registration/privacy; administrator-created accounts are not a substitute PASS.

Implementation is concrete and independently gated: optional Keycloak 26.4 recovery providers use distinct IDs, shared cooldown, generic unknown/credentialless responses, stock credential validation/token authority and mandatory other-session revocation after successful reset. The required-action factory returns the enforcing subclass. Nine native Java unit tests PASS. Three actual isolated Chromium/provider/edge checks PASS: shared generic cooldown with one email; successful recovery issuing no application session and invalidating other sessions at normal renewal; excessive POSTs returning 429. Source-bound evidence is explicitly ISOLATED and cannot count as LIVE delivery. Provider-outage renewal grace remains unchanged; 60 seconds is not an outage-time revocation guarantee.

Affected local final gates PASS: Web 41 Python/342 Angular plus three live-harness guard tests; BFF 404 PASS/7 SQLite skips plus nine launcher tests, reusing prior passing PostgreSQL evidence for unchanged core sources; infrastructure 98 PASS/1 opt-in skip plus nine Java tests, image build, Compose, lint/types, zero secret findings and clean audits. Existing 48 Login/51 foundation browser checks, immutable contracts head, screenshots and Web/BFF runtime images are reused. Definitive new logs live in each owning repository's existing C.1 evidence area under `live-preparation/`; failed prototype logs remain ignored and are not acceptance evidence.

The isolated preview remains `http://127.0.0.1:4213/signin`; the single review index remains `http://127.0.0.1:4206/evidence/m3.2c.1/review.html`. Hosted forms use only separately named policy-fixture containers; retained containers remain stopped. Current private fixture credentials are located through infrastructure `artifacts/auth-policy-current.txt`, never copied into chat/evidence. Human native zoom, assistive technology and visual approval remain NOT EXECUTED/open. Configured independent review remains a separate open gate; no repeated budget-exhausted request or substitute approval is inferred. Exact final heads, CI and optional policy image ID are maintained in the existing PR checkpoint. C.1 remains PARTIAL.

### P1/P2 corrections — author verification

P1 corrected: the BFF omits the already-optional `actions` member only for empty
`oidc_login_choices`; explicit expanded configuration retains all five entries and
unavailable blockers. Web alone could not distinguish the formerly identical
responses. No immutable contract changed. Actual default new BFF response consumed
by actual Angular Login activates generic SSO with state/nonce/PKCE/HttpOnly and
safe return; old-server, enabled expanded and unavailable-choice behavior PASS.

P2 corrected: Keycloak-managed SMTP tasks dispatch only after successful commit,
carry immutable values/factory and load a fresh session/transaction. Official installed
26.4.7 sources checked; stock reset tokens and verified action resumption retained.
Cooldown, forced sign-in, revocation and edge limits preserved. Deterministic blocked,
failed/retry and rollback checks, plus actual received-link reset/reuse/expiry,
unknown/broker-only/cooldown/session/edge cases PASS. These are author results;
targeted ChatGPT re-review under the already granted alternative authorization is
pending. C.1 remains PARTIAL pending independent and required live/manual/human
acceptance. Existing live-validation containers and 4214 preview were observed
running and preserved; corrected integration uses new resources/ports/storage only.

| Changed draft | Final delivery head | Exact-head CI |
|---|---|---|
| Web #17 | `d586d99b8bac1cba74db1edb116460a724ebb89c` | [run](https://github.com/swapnilpuri/masd-web/actions/runs/46569752188) |
| BFF #14 | `aae32af9e1f3cc4bb4c29760e26eea2fc2987516` | [run](https://github.com/swapnilpuri/masd-project-service/actions/runs/46561634106) |
| Infrastructure #13 | `8ed1155a077b5e49b9158f4616b8b99f6d2b5511` | [run](https://github.com/swapnilpuri/masd-infrastructure/actions/runs/46569701389) |
| Central #33 | This branch; final head/check in existing PR checkpoint | Existing checkpoint |

New local checks: BFF 411 PASS/7 SQLite skips, affected PostgreSQL 59 PASS and
final launcher 12 PASS; infrastructure 111 PASS/1 opt-in skip and Java 20 PASS;
Web 41 Python/342 Angular, 49 Login Chromium, six isolated recovery and nine
harness guards PASS. Mandatory affected builds/security gates PASS. Harness guards
use an ephemeral proxy without binding/requesting the occupied live port.
Unchanged contracts `d6bc2ab39cb0c32d1a2b5a68683803251efc2359` and CI reused.

Exact source/image IDs and new/reused evidence:
[BFF provenance](https://github.com/swapnilpuri/masd-project-service/blob/aae32af9e1f3cc4bb4c29760e26eea2fc2987516/docs/milestones/evidence/m3.2c.1/image-provenance.json),
[provider provenance](https://github.com/swapnilpuri/masd-infrastructure/blob/8ed1155a077b5e49b9158f4616b8b99f6d2b5511/docs/milestones/evidence/m3.2c.1/image-provenance.json),
[source-bound recovery record](https://github.com/swapnilpuri/masd-infrastructure/blob/8ed1155a077b5e49b9158f4616b8b99f6d2b5511/docs/milestones/evidence/m3.2c.1/live-preparation/recovery-controls.json),
[Login manifest/capture](https://github.com/swapnilpuri/masd-web/blob/d586d99b8bac1cba74db1edb116460a724ebb89c/docs/milestones/evidence/m3.2c.1/manifest.json).
Historical observation times retained. Web runtime/image bytes and local foundation
evidence reused; BFF/provider images built separately with no correction applied to
an existing environment. Updated actual Login screenshot is a candidate, with no
baseline promotion. Foundation #16 base, H1/approvals/guards/discovery, H3,
ENV-AUTH-01, original 15 scenarios, new-image integration and H5 remain separate;
all 21 allocations and 15 asset owners unchanged. No merge/recovery/deployment/C.2.
