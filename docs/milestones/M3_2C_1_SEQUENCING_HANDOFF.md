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

### Current acceptance and preservation checkpoint — 2026-11-30 (America/Chicago)

This section supersedes earlier pending-review/setup statements above; historical
observations remain historical. **Independent alternative ChatGPT code review ACCEPT**,
including targeted P1/P2 correction re-review, was supplied by the human in this task:
P1 preserves legacy generic SSO and explicit unavailable expansion; P2 dispatches after
commit with immutable task values and a fresh transaction, including rollback/failure/
cooldown/token/session regressions. Exact-head CI was independently verified PASS.
ChatGPT did not rerun browser suites or perform live/manual acceptance. This is neither
C.1/foundation acceptance, GitHub APPROVE nor merge authorization. No further reviewer
request is needed for unchanged implementation. Any new implementation/security delta
requires focused checks and independent review. This task changes this document only.

#### Merge-readiness checklist

Remote refs were inspected once against clean task worktrees; all six match. No
intervening runtime changes were found. Comments and inline threads were inspected;
there are no inline threads or new actionable findings. Mandatory workflow results
below were fetched for each exact head; unchanged tests were reused. Central publication
checks and its successor head/run are recorded in the existing PR checkpoint after push.

| PR / current delivery head | Independent review applicability | Required CI | Acceptance blocker / dependency | Status |
|---|---|---|---|---|
| Contracts #13 `d6bc2ab39cb0c32d1a2b5a68683803251efc2359` | Supplied C.1 ACCEPT; unchanged additive contract | PASS [46372780328](https://github.com/swapnilpuri/masd-contracts/actions/runs/46372780328) | No contract-specific acceptance blocker; first in order; still draft, human merge only | READY |
| Infrastructure #13 `8ed1155a077b5e49b9158f4616b8b99f6d2b5511` | Supplied ACCEPT includes P2 | PASS [46569701389](https://github.com/swapnilpuri/masd-infrastructure/actions/runs/46569701389) | Corrected live provider update/preservation and actual email/provider acceptance; follows contracts | BLOCKED |
| Project Service #14 `aae32af9e1f3cc4bb4c29760e26eea2fc2987516` | Supplied ACCEPT includes P1 | PASS [46561634106](https://github.com/swapnilpuri/masd-project-service/actions/runs/46561634106) | Corrected running BFF provenance and live session/enrollment acceptance; contracts then infrastructure | BLOCKED |
| Foundation #16 `24214b887ea5a39349b7be6678303923eb53e180` | Existing H4 through `5adb01b`; subsequent documentation only | PASS [46354763812](https://github.com/swapnilpuri/masd-web/actions/runs/46354763812) | H3, ENV-AUTH-01, original 15 corrected-image retained scenarios, provenance/integration and H5 | BLOCKED |
| Login #17 `d586d99b8bac1cba74db1edb116460a724ebb89c` | Supplied ACCEPT; runtime unchanged from `48c093b` | PASS [46569752188](https://github.com/swapnilpuri/masd-web/actions/runs/46569752188) | Live/manual/visual/browser-support gates and foundation #16 prerequisite | BLOCKED |
| Central #33 incoming `01e9c77834ac225b43a75b04622fe19d99f2804f`; successor in stable PR checkpoint | Supplied ACCEPT covers implementation checkpoint; this delta records results/proposal only | Incoming PASS [46570052205](https://github.com/swapnilpuri/MultiAgentSoftwareDelivery/actions/runs/46570052205); successor required | Final disposition of preceding PRs and exact successor publication CI | BLOCKED |

Order remains Contracts → Infrastructure → Project Service → foundation → Login →
Central, conditional on individual gates. READY is technical readiness, not permission
to merge or conversion out of draft. After the human merges #16, retarget #17 to main,
check its intended-only diff and complete required final-head checks; do none of that now.
All 21 design allocations, 15 asset owners and independent repository ownership remain.

#### Read-only live inventory and remaining proposal

The ignored plan is already `applied=true`, `launchStatus=RUNNING`; never rerun the
initialization launcher or refresh it. Effective Admin GET inspection confirms both
brokers enabled with client fields present, SMTP fields present, registration and
verification enabled, private registration/recovery flows, 600-second actions and
administrator-only tenant metadata. Three users were returned, without publishing
identities. No required configuration names are missing. Credential presence is not
delivery/sign-in acceptance. Personal Microsoft audience and callback confirmations
already exist. Do not repeat setup or change external consoles/SMTP.

| Resource | Actual state / ownership |
|---|---|
| Live provider | `masd-c1-live-validation-keycloak-1`; image `528c230e…a9efabb7`, revision `90e8ad4def0b66da441e9fe335dab4d07279e3af`; persistent volume `masd_c1_live_df62305b-97a2-498e-9324-2b41d969ed3c` at `/opt/keycloak/data`, private realm file mounted read-only; no tmpfs |
| Live BFF | Native Python listener PID 52456, wrapper PID 29828; existing `scripts.auth_live_server` and ignored `bff.json`; 18453; created 18:11 Chicago. Loaded source SHA UNKNOWN; current disk source is not proof of loaded code. No BFF container/image is running |
| Live PostgreSQL | `masd-c1-live-validation-postgres-1`, healthy, dedicated volume `masd_c1_live_bff_df62305b-97a2-498e-9324-2b41d969ed3c`, loopback 18456; image `ab20e934…87fb085` |
| Live edge/Web | Edge `masd-c1-live-validation-edge-1`, loopback 18450, unchanged mounted `auth-live-edge.conf`; Web native Angular PID 39208, 4214, same-origin proxy to 18453; no Web image deployed |
| Separate fixtures | Existing 4213 PID 40548; corrected 4223 PID 41468 / BFF 18473 PID 20000, provider project `masd-c1-recovery-correction`, edge/email 18470/18472. Their data/results are not LIVE or retained acceptance |

HTTP 200 observed at [live Login](http://127.0.0.1:4214/signin),
[corrected isolated Login](http://127.0.0.1:4223/signin),
[earlier isolated Login](http://127.0.0.1:4213/signin),
[single candidate review](http://127.0.0.1:4206/evidence/m3.2c.1/review.html),
both BFF readiness endpoints and live issuer discovery. Live public config exposes all
five actions without blockers; no sign-in/email request was performed. Foundation
fixture 4202 is currently unavailable; no launcher was run to replace it.

Selected update artifacts are the existing independently built corrected BFF/provider
and unchanged Web images linked in the provenance records above. Full IDs can be
reconstructed from their `imageIdChunks`; verified OCI revisions respectively
`18091a367317bd1264f108d42d47af7cd76cffb2`,
`b534487a151ee14ea725035250be416b634c85dc`, and
`48c093bb53a9d3456aa275c10efe3097bad2dad5`. Runtime-input diffs to delivery heads
are empty. Provider old/new images share five of six layers; only the extension layer
differs. That supports a same-base update but does not prove rollback. Smallest proposal
keeps native Web and BFF topology, restarts BFF on pinned corrected source, and replaces
only the provider image. BFF image is a matching immutable build artifact, not an image
claimed to be running. Do not introduce an unreviewed container/network adapter.

**Update is not yet executable:** compatible cold preservation/restore has not been
rehearsed, and exact loaded BFF source is unknown. Proposed rollback BFF source is
`1e80a24` (the existing pre-P1 PostgreSQL launcher); migrations/dependency files have no
P1 delta. This is a named rollback candidate, not proven current-process provenance.
No reset/reimport/rebind or guessed credential reconstruction is an acceptable fallback.

**One owner input bundle:** identify the protected backup/rehearsal destination and
custody, and supply known live BFF startup provenance or decide whether the named
pre-P1 source is an acceptable rollback candidate. These are missing inputs, not a
request for general implementation/reviewer confirmation. **No execution approval is
requested on the incomplete preservation/rollback plan.** Once those inputs permit
a complete reviewed restore rehearsal, request its specific maintenance approval;
actual update approval must wait for demonstrated compatibility. Controlled external
provider/email tests require explicit authorization to the destinations in ignored
`controlled-accounts.json`, plus human credentials/consent/MFA. No operational backup,
stop, restart or test email has been performed in this task. Reserve 30 minutes for
rehearsal, an estimate rather than a measured outage; actual duration is UNKNOWN.

Concrete gated sequence (commands below are **PROPOSAL ONLY**, from infrastructure):
set `$providerId = 'sha256:' + ((Get-Content docs/milestones/evidence/m3.2c.1/image-provenance.json -Raw | ConvertFrom-Json).p2Correction.imageIdChunks -join '')`;
set `$postgresId = 'sha256:' + (@('ab20e934','b27ba3ff','927c1b4c','9ff8cf6c','32f315f7','43efe68d','d3441182','a87fb085') -join '')`;
set `$oldProviderId = (Get-Content artifacts/auth-live-proposal/plan.json -Raw | ConvertFrom-Json).image`.
Assert each image exists and its ID/revision matches this checkpoint before any stop.
The only unresolved path is the owner's protected backup/rehearsal destination; it
must not be guessed. Rehearsal resource names/ports and a verified restore command
set must be enumerated there before authorizing execution of step 4, not invented
during live downtime. Until those are reviewed, this is a preparation blocker.

1. Recheck exact PIDs/command lines, mounts/images, ports and plan generation; coordinate
   no controlled sign-ins, registrations, password changes or admin writes. Preserve
   private profile/realm/compose/controlled-account inputs and source archives in an
   owner-approved encrypted, access-controlled destination outside tracked files.
   Use `git -C ../masd-project-service archive --format=tar --output=<protected-new-source.tar> 18091a367317bd1264f108d42d47af7cd76cffb2`
   and the same command for full resolved `1e80a24` into `<protected-rollback-source.tar>`.
   Resolve/verify the full commit before execution. Keep both dependency locks.
2. Only after maintenance approval, stop the *verified* BFF listener/wrapper via
   `Stop-Process -Id 52456,29828`, then
   `docker stop --time 60 masd-c1-live-validation-keycloak-1`.
   Keep Web/edge/PostgreSQL and all unrelated/retained resources unchanged. Abort if
   graceful provider shutdown fails. The persistent volume remains attached/preserved.
3. With Keycloak stopped, archive its entire data volume using the already-present
   immutable PostgreSQL image as an offline helper: `docker run --rm --network none --user 0 --entrypoint tar --mount type=volume,src=masd_c1_live_df62305b-97a2-498e-9324-2b41d969ed3c,dst=/source,readonly --mount type=bind,src=<approved-backup-directory>,dst=/backup $postgresId -C /source -cpf /backup/provider.tar .`.
   Take `docker exec masd-c1-live-validation-postgres-1 pg_dump -U masd_c1_live -d masd_c1_live -Fc`
   to a new binary file using Python `subprocess.run(..., stdout=file, check=True)`;
   never PowerShell text redirection. Hash/validate both archives privately, record
   custody, and verify `pg_restore --list` using the same PostgreSQL image. Preserve
   old provider image and both source archives; no pruning or volume removal.
4. Restore archives into *new rehearsal volumes*, with network disabled except an
   isolated rehearsal network; no attachment of live/retained volumes and no outbound
   SMTP/provider access. Rehearse old/new provider startup on separate restored copies
   at the pinned IDs, plus BFF old/new source using matching PostgreSQL restore and
   existing profile secrets in memory. Compare scoped subjects, broker links, keys,
   credentials/configuration, role/tenant assignments, BFF bindings/data and schema
   privately; publish booleans/counts only. Demonstrate return to old image/source on
   a fresh restored copy. Session survival/invalidation must be explicitly observed;
   do not promise preservation of transient authentication sessions across restart.
   Failure leaves update BLOCKED; resume old services only under the maintenance
   decision's explicit rollback/resumption scope, preserving originals.
5. Only after successful rehearsal **and separate concrete update approval**, generate
   an ignored Compose override with just `services.keycloak.image` set to the corrected
   full immutable ID, preserving all volumes/private inputs. Run
   `docker compose --project-name masd-c1-live-validation --file artifacts/auth-live-proposal/compose.json --file artifacts/auth-live-proposal/update-image.json up -d --no-deps --pull never keycloak`.
   No `down`, import, refresh, initialization or volume/database deletion. Restart the
   existing BFF launcher from verified corrected source with a hidden process and raw
   output suppressed: `Start-Process -WindowStyle Hidden -FilePath <existing-venv-python> -WorkingDirectory <verified-source-root> -ArgumentList '-m','scripts.auth_live_server','C:/Projects/msad/masd-infrastructure/artifacts/auth-live-proposal/bff.json'`.
   No schema delta is expected; check the database revision before this launcher, which
   invokes Alembic. Rollback must use the rehearsed old image/source and coordinated
   snapshot pair in *new* restore volumes, preserving failed-state originals, under
   its separately enumerated approval. No restore commands are authorized now.
6. Verify provider exact image/revision, BFF exact startup source/lock, unchanged Web
   runtime, readiness, issuer, public choices and existing scoped identity/data equality.
   Expect authentication unavailable during provider/BFF maintenance; duration is not
   measured. No correction is live until these checks pass. No successful authentication
   is inferred from health checks. Do not repeatedly retry the recorded Google
   `invalid_client` failure unchanged; preserve it and diagnose if it recurs.

This uses full cold database state, not realm export as a backup. Official
[Keycloak export limits](https://www.keycloak.org/server/importExport) omit sessions and
other state, and [database guidance](https://www.keycloak.org/server/db) identifies
development file persistence. Neither document proves this environment's restore;
the proposed rehearsal is still required. No retained ENV-AUTH-01 recovery is included.

#### Remaining acceptance observations — request together, never prefill

| Checklist | Current evidence / genuinely missing result |
|---|---|
| Browser/environment | Automated Chromium binary 159.0.8154.6 verified; host NT 10.0.26300.0. Actual human browser/version, display scaling, window size, date/tester and AT/version UNKNOWN. These host observations do not backfill old human sessions |
| Light/Dark; native 200%/400% | On working 4223 isolated Login/hosted forms now, and corrected 4214 after approved update: record actual menu zoom, reflow/scrolling, labels/buttons without loss, keyboard/Shift+Tab/focus, required-field/status/error and screen-reader announcements. Complete interactions and hosted forms NOT EXECUTED; old partial 200% unavailable-state observation is not full acceptance |
| Visual candidates/support | Review actual candidates in the one review index; exact candidate identities/tolerance need explicit acceptance before baselines. C.1 Chromium-only vs additional-browser support decision outstanding; foundation H2 does not extend |
| Controlled LIVE tests | Google and Microsoft success/cancel; valid/invalid email sign-in, logout; actual registration/received verification/expiry/reuse/denial before enrollment; administrator least-privilege enrollment; received recovery/600-second expiry/single use/old-password rejection/forced sign-in/other-session rejection at normal 60-second renewal. NOT EXECUTED on corrected live versions; provider outage is not a 60-second revocation guarantee |
| Security/continuity | Reuse existing automated safe-return, tenant/owner isolation, no email-only linking and identity-conflict refusal. Verify controlled live access/session outcomes without rerunning unchanged negatives or treating fixture results as retained continuity. Human handles credentials/consent/MFA only on provider pages; no chat secrets, HAR/traces or automatic credential screenshots |
| Foundation | H1/H2/H4 reused unchanged. H3 still incomplete; general positive and loading/Close feedback does not complete rows. ENV-AUTH-01 reviewer subject mismatch remains; original 15 scenarios on corrected image `0f952e23…f9943c90` remain BLOCKED. Current retained provider is stopped with tmpfs storage; retained Web still old image `0d6fb813…ece7c1935`, stopped. No restart attempted. Full backend provenance remains unproven. H5 remains pending |

ENV-AUTH-01 requires the infrastructure/auth/data owners' custodied original-state
artifact and demonstrated compatible preservation/rollback plan; existing
`masd-web/docs/milestones/evidence/m3.2b.1/ENV_AUTH_01_RECOVERY_PROPOSAL.md` remains
R0 unchanged. Do not restart a broad backup search or request recovery execution
approval on the incomplete plan. This exact DS-07 gate prevents foundation closure;
live C.1 in a different realm cannot satisfy it. All unperformed scenarios remain
NOT EXECUTED and unknown human metadata UNKNOWN. Record new exact human observations
in existing owning evidence files when supplied; no observation was supplied here.

Publication validation: mandatory central `uv run --frozen python -m scripts.check`
PASS (46 tests; governance/lint/format/types, scan zero, dependency audit clean).
Initial restricted attempts failed on cache/test-temp access; the same full command
passed with the required filesystem/network access. `git diff --check` PASS.
No unchanged repository suites or browser suites were rerun. Final successor SHA/CI
belongs only in the stable PR checkpoint, avoiding a self-referential commit loop.
