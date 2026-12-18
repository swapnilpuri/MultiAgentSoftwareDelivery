# R1.1b — Authentication integration and acceptance

2026-12-05, America/Chicago. **CONDITIONALLY ACCEPTED BY THE HUMAN.** The human
authorized both PRs for human merge through the normal GitHub workflow, subject to
mandatory branch protections. ChatGPT Web completed the independent source-code
assessment and verified the accepted exact-head CI. That assessment is reused;
it is not a formal GitHub APPROVED review. This is the single consolidated R1.1b
delivery record. Conditional acceptance does not establish unrestricted production
authentication readiness. Retained-data remediation remains separately gated.

## Finalization and authorized carry-forward

Accepted heads: Web #26 `17f819cc06e2ac9f89fbc2711334e82c92693912` and infrastructure
#14 `16c22fc267064e88681d356bd88af7b57109e0ab`. Both remained unchanged at finalization
entry; the completed independent assessment therefore applies. This handoff update
is documentation-only; its final Web head and successful exact-head mandatory CI
are reported with the PR to avoid a self-referential documentation commit.

All eight obligations remain unresolved and explicitly authorized for carry-forward:

1. Microsoft live authentication — AUTH-06.
2. Fresh registration and actual email verification — AUTH-09.
3. ENV-AUTH-01 historical retained identity compatibility.
4. Retained-user access compatibility.
5. Actual spoken screen-reader verification.
6. Remaining native accessibility coverage.
7. Broader Firefox/WebKit feature regression.
8. Actual old-password rejection verification.

ENV-AUTH-01 R0 preservation and the separately gated recovery proposal below remain
in force. No recovery, identity rebinding or ownership reassignment is authorized.

Merge-policy blocker: both GitHub `main` branches report `protected: false`.
Authenticated protection/rules reads return HTTP 403 requiring GitHub Pro or public
repositories. Thus mandatory branch protections are not established; the human's
merge condition remains unsatisfied despite clean, conflict-free PRs and passing
CI. No settings were changed or protections bypassed. Ready-for-review status is
separate from permission to merge. Human merge must wait for the required
protections to be enabled and satisfied, then recheck current heads and CI.

## Working application and change

- Actual-service application: http://127.0.0.1:4214/projects (sign-in: `/signin`).
- Profile: existing dedicated `masd-c1-live-validation`; actual Keycloak, BFF and
  PostgreSQL. Authentication/project APIs are not intercepted in the accepted journey.
- Google: human authenticated; scoped Admin GET/SELECT-only checks confirmed the
  controlled subject, verified email, expected tenant and no approver role. Created
  the explicitly authorized **R1.1b Authentication Acceptance** project through the
  existing manual UI. Opened Discovery and refreshed successfully. Confirmed logout
  and protected-workspace redirection to sign-in. Reauthenticated with the same Google
  identity, reopened the saved project and refreshed Discovery successfully. Read-only
  checks confirmed unchanged project ownership and subject binding.
- Local gateway: reused existing development backend credential and existing local
  test-model catalog to satisfy the current project form's required model selection.
  Only catalog retrieval occurred; no generation or paid AI call. Authentication,
  sessions and project persistence are real. AI output is not an acceptance result.
- Corrected a demonstrated WebKit keyboard defect: explicit zero tab order on the
  three hosted-provider and two account links. Forward/reverse keyboard regression
  passes in Chromium, Firefox and WebKit. No identity/session/authorization behavior,
  endpoint, contract or schema changed by this Web correction.
- Fixed the reported oversized hosted Google/Microsoft artwork in infrastructure:
  restore Keycloak v2 parent layout CSS before MASD overrides and constrain provider
  SVG/images to 1.25rem (20px). Existing MASD light/dark colors and forced-color header
  remain. Applied only the theme image to the existing dedicated development provider.
  PRs: [Web #26](https://github.com/swapnilpuri/masd-web/pull/26) and
  [infrastructure #14](https://github.com/swapnilpuri/masd-infrastructure/pull/14).
- Agent Service is not required for these manual-creation/read-only workspace checks
  and was not started. No AI intake or later milestone implementation occurred.

## Baseline and runtime provenance

PR [#25](https://github.com/swapnilpuri/masd-web/pull/25) is actually merged at
`17efe1c81c354c5d1ea292115acf4f6752a988f2`; its file tree equals accepted head
`735dcd21cb3c5ce8d125b8c63fa71c7d1e78e14c`. This resolves the original discrepancy;
no synthetic test-merge SHA was used. Remote refs were fetched successfully.

| Repository | Verified remote main |
|---|---|
| MultiAgentSoftwareDelivery | `44746d0e6461cf96f90a2bdd71b50529e3209115` |
| masd-web | `17efe1c81c354c5d1ea292115acf4f6752a988f2` |
| masd-project-service | `3f7e345168e2affbd7ebdcf72e8485b14bfd1f27` |
| masd-contracts | `938de047a1d5077030000d7393c2f3a6806401fd` |
| masd-infrastructure | `ab6b5e93a53ab9c595c9f245dc38515e810d3195` |
| masd-agent-service | `82754808dbc9106c78fef5475316bce8d48086cd` |
| masd-llm-gateway | `4704e394eaf16a5b784df9d8a2f497c9f8960ba0` |

Web branch: `fix/r1.1b-authentication-integration`; base is merged main above;
implementation commit `d00c7df6f233672b9c66efd55c369ea28a69f5c3`. Publication head
and exact-head CI belong in the PR/final report; later handoff edits are documentation.
Native Web source is `C:\Projects\msad\r11b-auth`. Native BFF uses existing
`m32f-service` worktree `53138267fe6f76664738a94159514d02af59e52a`; its application,
launcher, migration and dependency inputs equal current owning main. The original
prepared BFF venv is reused with equal dependency lock. No migration launcher ran.

Docker Desktop Linux engine: 29.10.1, amd64. Started the SAME three dedicated
containers; provider command has no import flag and no tmpfs. Existing provider and
BFF volumes retain their `df62305b-97a2-498e-9324-2b41d969ed3c` generation. Ports:
provider edge 18450, BFF 18453, PostgreSQL 18456, Web 4214, local gateway 8001.
PostgreSQL is healthy at existing revision `0011_promotions`, matching source head.
Issuer is `http://127.0.0.1:18450/auth/realms/masd-c1-live`; application callback is
`http://127.0.0.1:4214/api/v1/auth/oidc/callback`.

Immutable image IDs below are ordered eight-character chunks; concatenate after `sha256:`.

| Component | Actual image ID chunks |
|---|---|
| Keycloak | `2df63cd7 fe45e781 c1aa47c7 8f72ddd9 e16fd8b1 14a5e076 cec0b8bc e48ecc37` |
| PostgreSQL | `ab20e934 b27ba3ff 927c1b4c 9ff8cf6c 32f315f7 43efe68d d3441182 a87fb085` |
| Broker edge | `fdfb0ecd 79afbb90 c47e2af4 ba2d9599 b05301c4 956b560b 832c1f1e 3d7c2993` |

Provider theme implementation is `111bb33c2e05441fc69a2df8e4ac9d1dadb7f389`;
infrastructure publication head is `16c22fc267064e88681d356bd88af7b57109e0ab`.
The image reuses the exact installed Keycloak 26.4.7 base digest and byte-identical
authentication/recovery policy JAR. The provider alone was replaced, with identical
mounts/environment/network and the same PostgreSQL container. Before/after scoped
provider fingerprints and every database-table digest matched; measured outage
11.156 seconds. No realm import, migration or identity/configuration change occurred.
Effective GET checks confirm both brokers enabled, trusted linking retained, SMTP
fields populated, private registration enabled, verification/reset enabled and
600-second user actions. Microsoft remains personal-only consumers endpoints with
signature/JWKS validation and scopes `openid profile email`. No console, credential,
SMTP, enrollment or realm configuration was changed.

## Authentication outcomes and work packages

| Journey | Current result | Evidence / blocker |
|---|---|---|
| Google | Real sign-in/project/refresh/logout/re-entry PASS | Actual external provider, UI and scoped PostgreSQL evidence |
| Microsoft | BLOCKED | Provider returned OAuth `access_denied` before code/session; human reports no consent acceptance/decline. No weakening/rebinding attempted |
| Hosted email/password | PASS | Human signed in with the designated verified/enrolled password identity; actual session has expected tenant and no approver |
| Registration | Fresh journey BLOCKED | Human reports no separate authorized destination. Duplicate broker submissions left existing accounts unchanged |
| Email verification | NOT EXECUTED currently | Existing verified status is not new delivery; historical human-reported receipt/expiry/reuse remains historical |
| Password recovery | PASS | Human confirmed receipt, reset and subsequent password sign-in; separate fresh reset invalidated the original application session |
| Logout/session | Logout and post-reset session denial PASS | Actual runtime; expiry/renewal/CSRF negatives covered by automated BFF tests |
| Persistent project access | Creation/workspace/refresh/re-login PASS | Actual PostgreSQL; same Google subject and ownership fingerprint unchanged; password identity denied access |

The two reported mailboxes resolve to already verified Google-only and Microsoft-only
accounts with no local password credentials. The designated password identity is a
different mailbox in ignored `controlled-accounts.json` under `email.email`; it has
one password credential, no broker link, expected enrollment and explicit tenant.
The human received recovery mail, reset the designated password account and signed
in. Its project list was empty, and opening the Google-owned acceptance project
returned Project not found. No password was read or changed by the agent. No second
account, implicit linking, new local password or ownership grant was introduced. Generic duplicate/recovery
responses must not be treated as proof of a newly created account or sent mail.

WP-01: resumed existing resources, reconciled local gateway connection, verified
source/images/schema. WP-02: historical issue understood; retained resources preserved.
WP-03: Google actual journey complete; Microsoft denial investigated. WP-04/05:
privacy/enrollment policy preserved; actual password sign-in and recovery completed;
fresh registration/verification destination unavailable. WP-06: actual session,
cross-identity isolation and recovery revocation plus protocol/PostgreSQL regressions.
WP-07: bounded keyboard and hosted-logo corrections; accepted appearance retained.
WP-08: authorized project saved, reopened and refreshed after reauthentication;
human conditional milestone acceptance is recorded above; the eight obligations remain open.

For the revocation check, the original normal-browser password session was preserved
while the human completed a fresh reset in a separate private window. The original
protected entry then required sign-in; its prior session fingerprint was absent from
PostgreSQL, with zero application sessions at the post-recovery check. The check was
observed about 2m16s after password change: this proves denial on the eligible probe,
not measured live revocation within 60 seconds. Normal renewal is configured at 60s
and covered by automated tests. An earlier expired-link attempt was followed by a
successful fresh request; the precise cause of that earlier expiry was not proven.
Old-password refusal remains pending one human credential submission in a separate
private hosted-login window. Neither password is requested through chat; no further
reset or repeat of the successful recovery journey is necessary.

## ENV-AUTH-01 and preservation

Unresolved. The historical evidence establishes one retained reviewer-fixture subject
mismatch, not a universal user mismatch. Provider tmpfs/recreation is a historical
plausible explanation, not proven account history. The existing recovery proposal
remains authoritative; no broad backup search or incomplete recovery approval was repeated.
The stopped `masd-m2` retained provider/database were not started or modified. Dedicated
live-realm success does not resolve retained-data compatibility. No rebind, merge,
reset, realm recreation, ownership reassignment or volume deletion occurred.

The separate [recovery proposal](evidence/m3.2b.1/ENV_AUTH_01_RECOVERY_PROPOSAL.md)
remains necessary before any retained-data remediation: its executed R0 disposition
preserves the environment; R1 requires trusted compatible original provider state
and a reviewed preservation/rollback procedure; R2 migration requires separate
owner/security approval. No newly verified retained-user failure was established.
R1.1b WP-02 section 9.4 and AUTH-21 explicitly permit accurate unresolved disposition.
Definition of Done section 25 permits that disposition, but requires human acceptance
and authorized disposition of all remaining mandatory blockers for full closure.
Thus explicit carry-forward is permitted; it is not a claim of compatibility or a
waiver of the older retained-data acceptance obligation. No recovery is authorized.

## Verification

| Check | Executed result / boundary |
|---|---|
| Web mandatory `python -m scripts.check` | PASS: 41 Python/governance and 403 Angular tests; lint/type/format; production build; scan 0 findings; clean Python/npm audits |
| Focused BFF auth/session/launcher | 71 PASS with SQLite and separately 71 PASS with dedicated test PostgreSQL |
| Actual-service browser checks | 12 PASS: four per Chromium/Firefox/WebKit; signed-out denial, choices/contrast/reflow, keyboard and hosted email/PKCE. No credentials submitted |
| New focus regression | Three engines PASS, including forward/reverse traversal of all five links; synthetic public-config transport clearly separate from real-service checks |
| Existing focused protocol/browser regressions | 33 PASS across three engines; mocked negative transport, not external-provider acceptance |
| Contract | Published 0.13.0 equals runtime exporter and Angular pinned snapshot |
| Historical provider tests | Accepted unchanged isolated registration/recovery/P2 evidence reused; not newly run or real-email acceptance |
| Published CI | Accepted Web head `17f819cc06e2ac9f89fbc2711334e82c92693912` passed [47591024985](https://github.com/swapnilpuri/masd-web/actions/runs/47591024985), including mandatory quality/security gates, browser suites, focused three-engine traversal and image build. The final handoff-only head is verified in the final delivery report to avoid a self-referential documentation commit. Infrastructure exact head `16c22fc267064e88681d356bd88af7b57109e0ab` passed [47585847483](https://github.com/swapnilpuri/masd-infrastructure/actions/runs/47585847483), including policy image build/test |
| Infrastructure local gates | 111 PASS, one opt-in skip; governance/lint/types/format, Compose validation, scan 0 and clean dependency audit |
| Hosted theme browsers | 12 disposable and 12 actual development-page checks PASS across Chromium/Firefox/WebKit, light/dark, 320/1280 widths: both stylesheets loaded, compact icons, bounded buttons, no horizontal overflow. Empty disposable-page preview visually inspected; no live credentials captured |
| Independent review | ChatGPT Web completed the independent Web/theme source assessment at the accepted heads, as confirmed by the human. Reused without repeating implementation review; existing unchanged auth/P1/P2 review also retained. Both GitHub review lists are empty at finalization entry; the ChatGPT assessment is not a formal GitHub APPROVED review |
| Native accessibility | Chrome 158.0.8127.108; Native 200%/400% observed for MASD sign-in and hosted login, registration and recovery-request forms in an isolated Chrome window (1695x1014). Labels/actions reflow, vertical scrolling reaches controls, visible keyboard focus; no observed horizontal overflow. Prior authenticated Discovery-shell observations retained. Restored 100%. NVDA absent; built-in Narrator is installed, but tools cannot hear speech. Human spoken-label/masking/error announcement check requested; actual spoken verification remains NOT EXECUTED |

Intermediate failures were retained as diagnostics: restricted temp access and unsigned
PowerShell npm shim; resolved with accessible test storage and `npm.cmd`. Initial
Firefox/WebKit binaries were missing and then installed. WebKit focus failed before
the explicit-tab-order correction and passes afterward. One post-restart Chromium
probe raced Web startup; readiness and subsequent actual-service suite passed. No
product assertion, threshold or existing security control was weakened.
Existing build warning budgets remain unchanged. Broader non-Chromium feature
regression and full native/manual accessibility are not established by focused checks.

## Acceptance matrix

| ID | Disposition | Evidence / precise remaining limit |
|---|---|---|
| AUTH-01 | PASS | Actual merged PR and fetched main; accepted tree equality |
| AUTH-02 | PASS | Actual integrated dedicated runtime running |
| AUTH-03 | PASS | Healthy PostgreSQL, existing schema/source head equality |
| AUTH-04 | PASS | Actual issuer discovery/callback/realm and hosted handoff |
| AUTH-05 | PASS | Actual Google sign-in, bound session, project access/refresh/logout |
| AUTH-06 | BLOCKED | Microsoft external OAuth denial before application session |
| AUTH-07 | PASS | Actual controlled password sign-in, expected tenant and no approver |
| AUTH-08 | PASS | Effective approved privacy/enrollment policy; existing isolated proof; duplicate accounts preserved. Fresh registration not executed |
| AUTH-09 | BLOCKED | No fresh authorized verification destination/current delivery test |
| AUTH-10 | PASS | Automated protocol/security tests, including dedicated PostgreSQL |
| AUTH-11 | PASS | Human confirmed real recovery-mail receipt for designated password account |
| AUTH-12 | PASS | Human completed reset and subsequent password sign-in |
| AUTH-13 | PASS | Historical unchanged isolated provider expiry/invalid/reuse evidence; not new external-mail acceptance |
| AUTH-14 | PASS | Current source/image/edge policy plus unchanged isolated generic/cooldown/throttle evidence |
| AUTH-15 | PASS | Separate-window reset; original protected session denied and DB session removed. Probe at about 2m16s; no measured <=60s latency claim or independently observed old-password rejection |
| AUTH-16 | PASS | Protocol/PostgreSQL regressions; actual handoff state/nonce/S256 PKCE |
| AUTH-17 | PASS | Automated BFF cookie/CSRF tests; actual application session/logout |
| AUTH-18 | PASS | Actual protected-route denial; safe-return protocol/browser tests |
| AUTH-19 | PASS | Actual Google logout/refresh/normal renewal; automated expiry/outage/revocation cases |
| AUTH-20 | PASS | Actual password identity has empty project list and denial for Google-owned project; automated owner/tenant negatives PASS |
| AUTH-21 | PASS (disposition only) | Explicit unresolved R0 carry-forward permitted by WP-02/criterion wording; separate recovery proposal retained. No resolution/compatibility claim |
| AUTH-22 | PASS (preservation) | Dedicated identity/ownership fingerprints unchanged; retained resources untouched. Retained-user access compatibility remains unverified under ENV-AUTH-01 |
| AUTH-23 | PASS | Actual save/workspace/refresh/logout/Google re-login/reopen/refresh; subject and ownership unchanged |
| AUTH-24 | PASS | Accepted design preserved; bounded tab-order and hosted-icon/layout fixes |
| AUTH-25 | PASS | Focused actual three-engine keyboard/contrast/reflow plus new forward/reverse regression |
| AUTH-26 | PASS (executed/dispositioned) | Native login/hosted-form 200%/400% checks executed; actual spoken screen-reader verification explicitly outstanding. No complete accessibility audit or accepted waiver claimed |
| AUTH-27 | PASS | Mandatory local and accepted exact-head CI passed; final handoff-only head checked in final report. Independent assessment completed and reused |
| AUTH-28 | PASS (delivery) | Working actual-service URL delivered and acknowledged. Human conditional milestone acceptance recorded; eight obligations remain unresolved |

## Resume and human walkthrough

Existing startup adapter (ignored, local operational tooling):
`C:\Projects\msad\masd-infrastructure\artifacts\r11b\resume.py`.
Run with the existing Project Service venv Python. It starts only the same named
dedicated containers/mounts, refuses changed source/schema and never imports,
migrates, recreates or deletes. Already occupied ports/processes are preserved.
The scoped `check.py` alongside it reads identity/ownership continuity without
printing identities, cookies, passwords or tokens. Operational receipts/fingerprints
remain ignored; no private inputs are committed.

Google re-entry and real password recovery/session checks are complete and were not
repeated in this focused acceptance pass. The runtime readiness adapter confirmed
ready without starting processes, importing realms or running migrations.

### Focused remaining authentication acceptance

- Microsoft: scoped Admin GET reconfirmed the approved personal `consumers`
  authorization/token/JWKS endpoints, fixed consumer issuer, `openid profile email`,
  signature/JWKS validation, no forced prompt and unchanged private configuration.
  A fresh anonymous request followed the actual BFF/broker route through Microsoft
  authorization to `login.live.com` HTTP 200 sign-in, with no OAuth error or AADSTS
  code. No credentials were submitted. The diagnostic HTTP client's initial missing
  Secure loopback cookie was corrected in the diagnostic only, matching native
  browser loopback handling; it was not a product/provider configuration change.
  That diagnostic error is separate from the historical authenticated `access_denied`.
  The earlier denied response has no retained error description/AADSTS detail here;
  its old provider container logs are unavailable after the theme replacement.
  Root cause is therefore unproven, including consent refusal (human denies declining).
  Minimum next action: in a new private tab start MASD's Microsoft choice, use the
  existing authorized personal account, complete credentials/MFA on-provider, and
  leave the final error/consent page open for inspection. Capture only sanitized
  `error`, `error_description`/AADSTS code and last visible step, never credentials,
  authorization codes, state or full callback URLs. Provider documentation explains
  why the specific description is needed: [Microsoft authorization errors](https://learn.microsoft.com/en-us/entra/identity-platform/v2-protocols-oidc).
  Any indicated external-console change needs separate authorization; no audience,
  signature, identity binding or tenant policy will be relaxed.
- Fresh registration/verification: no separately authorized unused destination was
  available at the preceding checkpoint; availability requested again for this
  focused task. Minimum human participation is to authorize one unused mailbox in
  a private local file, complete hosted registration/password entry, receive the
  genuine verification message and open the newest link directly. Do not reuse the
  three already existing controlled identities. The agent can then check scoped
  verified metadata, generic responses and denied pre-enrollment application access.
  Verification must not self-assign tenant, masd-user or approver rights. No administrator
  enrollment is needed merely to prove registration/delivery; any later access grant
  needs the existing separately authorized enrollment procedure. Delivery and token
  handling remain unverified until that real mailbox journey occurs.
- Old password: one submission using the pre-reset password and designated password
  identity is requested from the human in the prepared private hosted form, stopping
  on its result. Do not reset again, collect credentials or repeat successful recovery.
- Accessibility: native login/registration/recovery-request zoom checks are complete;
  password-setting/verification-token pages were not reopened just for zoom. Actual
  Narrator listening verification of labels, password masking, focus and rejection
  announcements remains requested from the human; accessibility-tree inspection is
  not evidence that spoken announcements occurred. No new screen reader was installed.
- Independent review: completed ChatGPT Web assessment at the accepted heads is
  confirmed by the human and reused. It is not a formal GitHub approval.

The human authorized conditional acceptance with all eight obligations carried
forward, including ENV-AUTH-01 with its existing R0 protection and recovery gate.
This does not establish unrestricted production authentication readiness. Keep the
current working application available. Complete only PR finalization and exact-head
CI verification; report merge readiness and stop. No repeated authentication
journeys, implementation review or additional approval packages are required.

No PR was merged, no production deployment occurred, and no later milestone began.
No R1.2a planning or implementation is authorized by this finalization.
