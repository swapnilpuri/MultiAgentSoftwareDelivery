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
| Central #33 incoming `32b97246b233f4e5d51265defe4e5dafdbcdb4dc`; successor in stable PR checkpoint | Supplied ACCEPT covers implementation checkpoint; this delta records results/proposal only | Incoming PASS [46582002388](https://github.com/swapnilpuri/MultiAgentSoftwareDelivery/actions/runs/46582002388); successor required | Final disposition of preceding PRs and exact successor publication CI | BLOCKED |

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

#### R1 execution result — 2026-12-01, America/Chicago — COMPLETE

This result supersedes the preceding staging blocker for R1 only. The human accepted
temporary plaintext staging/rehearsal data on this development machine, without any
claim of secure erasure or protection from disk recovery, and confirmed local
presence/readiness for Pinentry. No drive encryption was enabled/changed. The
emergency-only BFF source decision remains as recorded below; it was NOT used live.

Window began 00:24:25 CST and execution/final verification completed by 00:42:30 CST,
within the single 60-minute window. Measured authentication outage was **13.015 seconds**,
00:28:32.739–00:28:45.753 CST. Only the SAME task-owned edge/provider containers stopped
and resumed; their IDs/images/mounts were verified unchanged. Original native BFF
listener 52456 / wrapper 29828 and Web 39208 retained their creation times/process
identities; PostgreSQL remained running. No corrected live image/source was deployed.

| Executed check | Actual result |
|---|---|
| Resource/ownership/storage preflight | PASS: fixed live project/images/volumes/processes revalidated, no active application DB transaction; backup/staging directories outside Git and reparse paths, protected Owner/SYSTEM/local Administrators ACLs |
| Owner Pinentry | PASS: public marker encryption/decryption, then real preservation-bundle encryption and authenticated decryption; no passphrase in arguments/logs/files/chat, caching disabled and dedicated agent stopped |
| Preservation | PASS: clean stopped-provider archive plus transactional PostgreSQL custom dump; original-service resumption/health/public config and scoped provider identity/config inventory matched before/resumed/final |
| Encrypted artifact | PASS: C:\MASD-PrivateBackups\C1\masd-c1-maint-r1\r1-preserved.tar.gpg (1,523,328 bytes); ciphertext hash rechecked; no extra plaintext outer bundle created during encryption |
| Real backup restore | PASS: actual encrypted bundle authenticated/decrypted into restricted R1 staging; original provider/database/source archive hashes matched |
| Old / corrected / fresh rollback lanes | All 3 PASS: archive byte/metadata equality, internal-network/mount/image checks, scoped provider inventories equal original, restored PostgreSQL inventories equal across lanes, BFF readiness/public actions and no database-inventory changes after startup |
| Completion | All 9 rehearsal containers STOPPED; six task volumes and three internal networks retained; original live services RUNNING and original provider image unchanged |

Operational-tool failures were diagnosed without identity reset or repeated data
restore: BusyBox tar lacks comparison mode and omitted directory mtimes. All file
bytes/ownership/modes were verified first; recorded directory mtimes were restored
on clone copies, then strict read-only byte/metadata comparison passed. The initial
failed result and prior directory metadata were preserved privately. A continuation
preflight was corrected to reuse its existing empty report directory. Docker Desktop's
equivalent /run/desktop/mnt/host/c bind-source spelling was normalized; the same
stopped old-lane containers resumed without database/provider reinitialization.
No isolation/data/security gate was waived.

Plaintext staging/diagnostics and restored copies remain at
C:\MASD-R1-Staging\masd-c1-maint-r1 under the explicit R1 exception and restrictive
ACLs. Rehearsal copies remain in the stopped task-owned volumes. No deletion/pruning,
secure-erasure guarantee or disk-recovery protection is claimed. Passphrase remains
solely under human custody; backup directory contains ciphertext and a nonsecret
ciphertext manifest/readiness artifact, not plaintext private inputs.

This is preservation/startup/data/rollback-mechanics evidence only. No external
Google/Microsoft/email tests, password/session/verification/recovery acceptance,
retained ENV-AUTH-01 recovery, corrected live deployment, merge or C.2 occurred.
Provider/BFF session survival is not inferred from metadata/readiness. Existing C.1,
foundation/H3/original-15/H5 and merge gates remain distinct and open. Existing
accepted code review and unchanged application/browser evidence are reused.
Exact result-publication head/CI belongs in the existing stable PR checkpoint.

#### R1 encrypted-artifact amendment — preparation BLOCKED

The human amended storage policy: whole-drive BitLocker is NOT required and no drive
encryption may be enabled/changed. Encrypted artifacts plus restrictive filesystem
permissions replace that requirement. The previous 60-minute window is no longer
active. No maintenance, operational backup, folder provisioning or live update was
performed under this amendment. The emergency-only BFF rollback decision below and
all other R1 preservation/isolation/resumption restrictions remain unchanged.

**This section supersedes the BitLocker preflight AND plaintext-on-C: commands in
the historical R1 procedure below. Do not execute those legacy commands as written.**
No execution approval is requested while the plaintext-workspace prerequisite is
unresolved; a new single consolidated request must follow demonstrated secure staging.

Local tooling inspected: Git-bundled GnuPG 2.4.8 / libgcrypt 1.11.2, OpenSSL 3.5.4,
and Python cryptography 50.0.2 are present. Select supported GnuPG OpenPGP symmetric
AES-256 encryption, not a custom cryptographic file format. Git's gpg requires MSYS
paths such as /c/MASD-PrivateBackups/C1; native Windows C:\ or C:/ argument paths were
rejected by this build. [GnuPG's operational documentation](https://www.gnupg.org/documentation/manuals/gnupg/Operational-GPG-Commands.html)
documents symmetric encryption, decryption exit checking and --no-symkey-cache.

Verification actually executed with PUBLIC SYNTHETIC data only: AES-256 encryption
PASS, byte-identical decryption PASS, wrong-key rejection PASS, modified-ciphertext
rejection PASS, tar restore/content hash in a new network-disabled/read-only/log-disabled
container PASS. Docker stdin must be explicitly enabled (-i). Test passphrase existed
only in process memory/stdin; no real backup key was generated/stored/disclosed.
Dedicated test GnuPG agent was stopped afterward; the user's normal keyring was not used.
The synthetic tar contains only a public marker; it is not provider/PostgreSQL restore
or retained-data evidence. Earlier path/agent/stdin failures were diagnosed; only the
successful final result is evidence. No operational plaintext was used for these tests.

**Single missing prerequisite: a verified secure plaintext staging/rehearsal filesystem.**
Ordinary Docker tmpfs cannot currently satisfy it: VM kernel 6.6.87.2 has an active
8-GiB swap partition, and an isolated --tmpfs ... noswap probe was rejected with
invalid tmpfs option "noswap". [Linux tmpfs documentation](https://docs.kernel.org/filesystems/tmpfs.html)
confirms swap is enabled by default unless disabled. Host edition is Windows Core/Home,
with no EFS service observed; [Microsoft documents that file encryption is unavailable
on Home](https://support.microsoft.com/en-gb/windows/security/encryption/how-to-encrypt-a-file-or-folder).
No RAM-disk/encrypted-container utility or additional secure filesystem was found in
the bounded tool/drive inventory. This is not a claim that no other solution exists.

Provide a verified encrypted staging/rehearsal filesystem, or a memory workspace with
swapping demonstrably disabled, under owner control. Do not change VM swap, privileges,
host drive encryption, install tools or repurpose another stack's storage implicitly.
The existing Docker overlay/volumes and Windows Temp/C: are NOT approved plaintext
staging. Do not perform actual provider/database decryption/restore into them.

Revised workflow once that prerequisite is available: retain restrictive Owner/SYSTEM/
Administrators ACL policy on C:\MASD-PrivateBackups\C1, which stores ciphertext only.
Put EVERY sensitive temporary artifact inside the verified secure workspace: cold
provider archive, database dump, private realm/profile/Compose/accounts/env inputs,
source copies with secrets, HMAC key, inventories, receipts, GnuPG home/agent files,
decrypted archives, clone databases/provider state and rehearsal inputs/reports.
Clone writable roots, /tmp and /dev/shm must also have verified secure backing; no
plaintext copies in Docker Config.Env, command lines, logs, host bind scratch or overlay.
Use files inside the secure workspace instead of secret-bearing Docker env definitions.
No sensitive raw file is copied to the backup folder, even briefly.

Key handling: the owner generates/retains a high-entropy passphrase separately in their
own custody, outside Git, logs, command-line arguments and backup directory. Enter it
only through local GnuPG Pinentry; never in chat, environment variables, shell history
or passphrase files. Production commands omit --batch, loopback and --passphrase-*;
--no-symkey-cache disables symmetric caching. Secure GnuPG home is separate from the
ciphertext backup directory. Confirm owner can re-enter the key before maintenance.
Synthetic-only loopback testing does not certify human Pinentry interaction; that
interaction remains to be checked after secure storage is available.

Prepared command forms (NOT executable approval; SECURE values remain deliberately
unbound until storage backing/capacity and container mappings are verified):

    $gpg = 'C:\myprograms\Git\usr\bin\gpg.exe'
    # All three path arguments below use verified MSYS paths.
    # SECURE-BUNDLE-TAR contains all sensitive inputs/backups; never create it on C:.
    & $gpg --no-options --homedir $secureGpgHome --no-random-seed-file --no-symkey-cache --cipher-algo AES256 --output /c/MASD-PrivateBackups/C1/r1-bundle.tar.gpg --symmetric $secureBundleTar
    if ($LASTEXITCODE -ne 0) { throw 'Encryption failed; partial ciphertext INVALID' }
    & $gpg --no-options --homedir $secureGpgHome --no-random-seed-file --no-symkey-cache --output $secureRestoreTar --decrypt /c/MASD-PrivateBackups/C1/r1-bundle.tar.gpg
    if ($LASTEXITCODE -ne 0) { throw 'Authentication/decryption failed; no extraction' }

Check ciphertext hash, decrypt successfully into secure storage BEFORE parsing/extracting,
validate archive paths, and rehearse only on fresh secure-backed copies. Reject tampered/
wrong-key/partial output; do not promote it or restore live volumes. Encrypt sensitive
final reports as a separate artifact; publish only sanitized outcomes/ciphertext hashes.
Original edge/provider resumption still occurs even after snapshot/encryption failure;
BFF/Web and original data remain preserved. Rehearsal session limits, failure retention,
no external calls/emails, no corrected live deployment/retained recovery/merges/C.2 remain.
Exact secure paths/mounts and a NEW 60-minute window cannot be finalized before the
missing workspace is supplied and verified. No second approval packet/PR is created.

#### Exact maintenance procedure R1 — proposal, NOT EXECUTED

This replaces the earlier incomplete maintenance steps. Scope is preservation and
isolated rehearsal ONLY; no corrected image/source is applied to live resources.
Owner decisions supplied after the previous checkpoint: backup destination is
C:\MASD-PrivateBackups\C1 under the human's custody. The human explicitly accepts
commit 1e80a24840779b9fcca25e8fd1bef958bd1d542b as an EMERGENCY BFF rollback
candidate only, acknowledging its known P1 generic-SSO limitation. This acceptance
is recorded here once; it does not establish currently loaded BFF provenance,
approve normal delivery or authorize maintenance. Do not request that decision again.

Read-only destination inspection found both C:\MASD-PrivateBackups and its C1 child
ABSENT. C:\ is a normal directory, not a reparse point, with no .git marker found;
the prospective destination is outside the workspace/repositories. Final physical-path/
Git checks still run after provisioning. Restrictive permissions are NOT VERIFIED
because the folders do not exist. Encryption is UNKNOWN: both Get-BitLockerVolume
and manage-bde -status C: returned access denied without Windows administrative
rights. No folder, ACL, encryption setting or backup material was created/changed.

One consolidated approval is now for the R1 maintenance below, including creation
of these EMPTY folders with the restrictive ACL policy below, only after an
administrator verifies full C: BitLocker encryption/protection. No encryption-setting
change is included. If protection cannot be verified, stop before writing backup
material or stopping services; report the storage gate BLOCKED. A start window
remains to be supplied. Accepted code review/runtime evidence are reused unchanged.

Normal resumption preserves the ORIGINAL running native BFF (52456 / wrapper 29828)
and Web (39208). Do not stop either, change their inputs, or run a second BFF against
the live database. Only the live edge and provider are stopped, then the SAME containers
are started with their unchanged image/mounts. No Compose up/down, import or launch
initializer. If the original BFF exits, normal resumption is BLOCKED. Only supplied
startup provenance or explicit emergency-only acceptance permits its restart, using
the exact archived source and existing profile/dependencies. That exceptional restart
does not prove the previously loaded source or approve correction deployment.

Allow a 60-minute supervised window: target less than 10 minutes of authentication
outage for quiescence/snapshot/resumption; rehearsal runs after original services resume.
These are reservations, not measured durations. At minute 10 prioritize original-service
resumption; at minute 60 stop rehearsal containers without deleting them. A failed health
check does not justify reset, repeated retries or expansion into retained resources.

Fixed resource inventory (all new rehearsal resources must be absent at preflight):

| Lane | Internal network | Provider volume/container | PostgreSQL volume/container | BFF container |
|---|---|---|---|---|
| old | masd-c1-maint-r1-old-net | masd-c1-maint-r1-old-provider | masd-c1-maint-r1-old-db | masd-c1-maint-r1-old-bff |
| new | masd-c1-maint-r1-new-net | masd-c1-maint-r1-new-provider | masd-c1-maint-r1-new-db | masd-c1-maint-r1-new-bff |
| rollback | masd-c1-maint-r1-rollback-net | masd-c1-maint-r1-rollback-provider | masd-c1-maint-r1-rollback-db | masd-c1-maint-r1-rollback-bff |

A volume and its container intentionally share a name in different Docker namespaces.
All new objects carry label masd.task=auth-maint-r1. No published ports, host networking,
Docker socket mount, live volume attachment, realm import or outbound SMTP/provider
access is allowed. Internal networks contain only their three named containers.
Offline archive helpers use --network none, explicit immutable image and --rm; they
never run a database against the live provider volume. Do not remove rehearsal volumes,
networks, backups, images or failed-state containers in this authorization.

Preparation commands are PROPOSAL ONLY and run AFTER the single maintenance approval.
The named destination is fixed; no backup write or outage occurs before encryption,
ACL and physical-path/Git checks pass. The following storage preflight requires a
Windows administrative token for the read-only BitLocker check; sandbox permission
alone did not provide that token. The human may supply the sanitized fields from
this same command in an administrative PowerShell session. Do not send recovery keys.

    $ErrorActionPreference = 'Stop'
    $encryption = Get-BitLockerVolume -MountPoint 'C:' -ErrorAction Stop
    $encryption | Select-Object MountPoint,VolumeStatus,ProtectionStatus,EncryptionPercentage,EncryptionMethod
    if ([string]$encryption.VolumeStatus -ne 'FullyEncrypted' -or [string]$encryption.ProtectionStatus -ne 'On' -or $encryption.EncryptionPercentage -ne 100) { throw 'Storage encryption gate BLOCKED; no backup/outage' }

After that check, the approved EMPTY-folder provisioning uses only Owner, SYSTEM and
local Administrators FullControl, protected DACLs, no inherited/broad grants, and Owner
ownership. Reuse existing folders only if they already meet the policy; never change
permissions or ownership of an existing folder implicitly. No secret is present while
new-folder permissions are applied. This exact folder provisioning is included in the
requested maintenance scope; it has NOT been performed.

    $ownerSid = [Security.Principal.SecurityIdentifier]::new('S-1-5-21-1295115365-4060518610-348779417-1001')
    $allowedSids = @($ownerSid.Value,'S-1-5-18','S-1-5-32-544')
    function Assert-BackupAcl([string]$path) {
        $item = Get-Item -LiteralPath $path -Force
        if (-not $item.PSIsContainer -or $item.Attributes -band [IO.FileAttributes]::ReparsePoint) { throw 'Unsafe backup path' }
        $acl = Get-Acl -LiteralPath $path
        if (-not $acl.AreAccessRulesProtected -or $acl.GetOwner([Security.Principal.SecurityIdentifier]).Value -ne $ownerSid.Value) { throw 'Backup ownership/inheritance gate BLOCKED' }
        $rules = @($acl.GetAccessRules($true,$true,[Security.Principal.SecurityIdentifier]))
        if ($rules.Count -ne 3) { throw 'Unexpected backup ACL entries' }
        foreach ($rule in $rules) {
            if ($rule.IdentityReference.Value -notin $allowedSids -or $rule.IsInherited -or $rule.AccessControlType -ne 'Allow' -or $rule.FileSystemRights -ne [Security.AccessControl.FileSystemRights]::FullControl) { throw 'Backup ACL gate BLOCKED' }
        }
        $principals = @($rules | ForEach-Object { $_.IdentityReference.Value } | Sort-Object -Unique)
        if (@(Compare-Object ($allowedSids | Sort-Object) $principals).Count) { throw 'Backup principals differ' }
    }
    # Confirm root C:\ has no .git marker/reparse substitution before creating children.
    if ((Get-Item -LiteralPath 'C:\' -Force).Attributes -band [IO.FileAttributes]::ReparsePoint) { throw 'Root reparse rejected' }
    if (Test-Path -LiteralPath 'C:\.git') { throw 'Git ancestor rejected' }
    foreach ($path in @('C:\MASD-PrivateBackups','C:\MASD-PrivateBackups\C1')) {
        if (-not (Test-Path -LiteralPath $path)) {
            New-Item -ItemType Directory -Path $path | Out-Null
            $acl = [Security.AccessControl.DirectorySecurity]::new()
            $acl.SetOwner($ownerSid)
            $acl.SetAccessRuleProtection($true,$false)
            foreach ($sid in $allowedSids) {
                $rule = [Security.AccessControl.FileSystemAccessRule]::new([Security.Principal.SecurityIdentifier]::new($sid),[Security.AccessControl.FileSystemRights]::FullControl,([Security.AccessControl.InheritanceFlags]::ContainerInherit -bor [Security.AccessControl.InheritanceFlags]::ObjectInherit),[Security.AccessControl.PropagationFlags]::None,[Security.AccessControl.AccessControlType]::Allow)
                $acl.AddAccessRule($rule)
            }
            Set-Acl -LiteralPath $path -AclObject $acl
        }
        Assert-BackupAcl $path
    }

Continue from infrastructure in PowerShell 7. Inheritance into the new run directory
must retain only those same three principals; recheck effective ACLs before the first
archive/config copy. No existing r1 directory is overwritten.

    $ErrorActionPreference = 'Stop'
    $PSNativeCommandUseErrorActionPreference = $true
    $backupRoot = 'C:\MASD-PrivateBackups\C1'
    if ($backupRoot -match '[<>]' -or -not [IO.Path]::IsPathFullyQualified($backupRoot)) { throw 'Actual absolute protected path required' }
    $backupRoot = (Resolve-Path -LiteralPath $backupRoot).Path
    $ancestor = Get-Item -LiteralPath $backupRoot
    while ($null -ne $ancestor) {
        if ($ancestor.Attributes -band [IO.FileAttributes]::ReparsePoint) { throw 'Reparse point rejected' }
        if (Test-Path -LiteralPath (Join-Path $ancestor.FullName '.git')) { throw 'Backup inside Git worktree rejected' }
        $ancestor = $ancestor.Parent
    }
    Get-Acl -LiteralPath $backupRoot | Format-List Owner,AccessToString
    Assert-BackupAcl $backupRoot
    # Owner custody is supplied; actual encryption/ACL verification must pass above.
    $run = Join-Path $backupRoot 'masd-c1-maint-r1'
    if (Test-Path -LiteralPath $run) { throw 'Existing run preserved; choose a separately reviewed run identity' }
    New-Item -ItemType Directory -Path $run | Out-Null
    $runAcl = Get-Acl -LiteralPath $run
    $runRules = @($runAcl.GetAccessRules($true,$true,[Security.Principal.SecurityIdentifier]))
    if ($runAcl.GetOwner([Security.Principal.SecurityIdentifier]).Value -ne $ownerSid.Value -or $runRules.Count -ne 3) { throw 'Run ACL gate BLOCKED' }
    foreach ($rule in $runRules) {
        if ($rule.IdentityReference.Value -notin $allowedSids -or $rule.AccessControlType -ne 'Allow' -or $rule.FileSystemRights -ne [Security.AccessControl.FileSystemRights]::FullControl) { throw 'Unexpected run access' }
    }
    $private = (Resolve-Path artifacts/auth-live-proposal).Path
    $service = (Resolve-Path ../masd-project-service).Path
    $oldSource = @('1e80a248','40779b9f','cca25e8f','d1bef958','bd1d542b') -join ''
    $newSource = @('18091a36','7317bd12','64f108d4','2d47af7c','d76cffb2') -join ''
    $providerId = 'sha256:' + ((Get-Content docs/milestones/evidence/m3.2c.1/image-provenance.json -Raw | ConvertFrom-Json).p2Correction.imageIdChunks -join '')
    $bffId = 'sha256:' + ((Get-Content ../masd-project-service/docs/milestones/evidence/m3.2c.1/image-provenance.json -Raw | ConvertFrom-Json).p1Correction.imageIdChunks -join '')
    $postgresId = 'sha256:' + (@('ab20e934','b27ba3ff','927c1b4c','9ff8cf6c','32f315f7','43efe68d','d3441182','a87fb085') -join '')
    $oldProviderId = (Get-Content "$private/plan.json" -Raw | ConvertFrom-Json).image
    $liveProvider = 'masd-c1-live-validation-keycloak-1'
    $liveEdge = 'masd-c1-live-validation-edge-1'
    $liveDb = 'masd-c1-live-validation-postgres-1'
    $providerVolume = 'masd_c1_live_df62305b-97a2-498e-9324-2b41d969ed3c'
    $dbVolume = 'masd_c1_live_bff_df62305b-97a2-498e-9324-2b41d969ed3c'
    docker version --format '{{.Server.Version}}'
    docker image inspect $oldProviderId $providerId $bffId $postgresId --format '{{.Id}} {{index .Config.Labels "org.opencontainers.image.revision"}}'
    git -C $service diff --exit-code $oldSource $newSource -- migrations pyproject.toml uv.lock scripts/auth_live_server.py
    git -C $service archive --format=tar --output="$run/source-old.tar" $oldSource
    git -C $service archive --format=tar --output="$run/source-new.tar" $newSource
    New-Item -ItemType Directory -Path "$run/source-old","$run/source-new","$run/reports" | Out-Null
    & "$service/.venv/Scripts/python.exe" -c "import sys,tarfile; from pathlib import PurePosixPath; archives=[tarfile.open(p) for p in sys.argv[1:]]; assert all(not PurePosixPath(m.name).is_absolute() and '..' not in PurePosixPath(m.name).parts and not m.issym() and not m.islnk() and not m.isdev() for a in archives for m in a.getmembers())" "$run/source-old.tar" "$run/source-new.tar"
    tar -xf "$run/source-old.tar" -C "$run/source-old"
    tar -xf "$run/source-new.tar" -C "$run/source-new"
    Copy-Item -LiteralPath "$private/bff.json","$private/realm.json","$private/compose.json","$private/plan.json","$private/controlled-accounts.json","$private/bff.pid","$private/web.pid" -Destination $run

Expected old provider revision is 90e8ad4def0b66da441e9fe335dab4d07279e3af;
corrected provider revision b534487a151ee14ea725035250be416b634c85dc; BFF build
revision equals newSource. Compare the old provider ID to its previously observed
528c230e…a9efabb7, not merely the current private plan. Inspect only selected metadata
from docker inspect (never raw environment): exact project label
masd-c1-live-validation, provider/data and database mounts listed above, no provider
tmpfs, and unchanged edge/Web topology. Verify source extraction stays under the
resolved run directory, with no archive links outside it. The two source archives
are small Git source snapshots, not new branches, worktrees or replacement PRs.

Inventory native process executable, full command line, parent and creation time:
BFF listener 52456 / wrapper 29828 must still match scripts.auth_live_server with
the exact private bff.json; Web 39208 must match Angular 4214/proxy. Re-resolve from
ports if PIDs changed; do not kill a recycled PID. Verify 4214→39208, 18453→52456,
18456→task Docker mapping and no other actor using the controlled accounts.
Privately retain metadata/inputs; do not publish raw command/environment dumps.

For each of old/new/rollback, inspect all four Docker names (network, two volumes,
three containers as listed). Any existing name aborts before mutation; an inspection
failure due to daemon/access error is not evidence of absence. Check Docker availability
first and enumerate exact names with docker network/volume/container ls --format.
Also reject any run directory under a Git root or containing reparse-point components.
All these checks occur before stopping services.

Save the following block as verify.py inside the protected run directory. It performs
read-only Admin GET inventory (token grant in memory only), stores HMACs rather than
identities/secrets, and measures PostgreSQL rows on CLONES only. Do not print exceptions
with HTTP bodies/URLs. Generate hmac.key once using secrets.token_bytes(32), create-only,
in that protected directory. The master admin token is never written.

    import hashlib
    import hmac
    import json
    import sys
    import urllib.parse
    import urllib.request
    from pathlib import Path

    def main():
        folder = Path(sys.argv[1])
        mode, target, output = sys.argv[2:5]
        profile = json.loads((folder / "bff.json").read_text())
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        key = (folder / "hmac.key").read_bytes()

        def digest(value):
            wire = json.dumps(value, sort_keys=True, default=str, separators=(",", ":")).encode()
            return hmac.new(key, wire, hashlib.sha256).hexdigest()

        if mode == "provider":
            base = target + "/auth"
            data = urllib.parse.urlencode({
                "grant_type": "password", "client_id": "admin-cli",
                "username": "c1-live-operator", "password": profile["admin_secret"],
            }).encode()
            with opener.open(urllib.request.Request(
                base + "/realms/master/protocol/openid-connect/token", data=data
            ), timeout=10) as response:
                token = json.load(response)["access_token"]

            def get(path):
                url = base + "/admin/realms/masd-c1-live" + path
                with opener.open(urllib.request.Request(
                    url, headers={"Authorization": "Bearer " + token}
                ), timeout=10) as response:
                    return json.load(response)

            users = sorted(get("/users?max=100"), key=lambda user: user["id"])
            assert get("/users/count") == len(users), "Inventory pagination required"
            stable = {
                "realm": get(""), "brokers": get("/identity-provider/instances"),
                "keys": get("/keys"), "clients": get("/clients"),
                "roles": get("/roles"), "profile": get("/users/profile"),
                "users": users,
                "mappings": {user["id"]: get("/users/" + user["id"] + "/role-mappings") for user in users},
                "groups": {user["id"]: get("/users/" + user["id"] + "/groups") for user in users},
                "credentials": {user["id"]: get("/users/" + user["id"] + "/credentials") for user in users},
            }
            # Canonicalize list ordering recursively; compare settings and membership.
            def canonical(value):
                if isinstance(value, dict):
                    return {key: canonical(item) for key, item in value.items()}
                if isinstance(value, list):
                    return sorted((canonical(item) for item in value), key=lambda item: json.dumps(item, sort_keys=True))
                return value

            result = {"users": len(users), "stable": digest(canonical(stable))}
        elif mode == "db":
            import psycopg
            from psycopg import sql
            with psycopg.connect(
                host=target, dbname="masd_c1_live", user="masd_c1_live",
                password=profile["database_password"],
                options="-c default_transaction_read_only=on",
            ) as connection:
                tables = connection.execute(
                    "SELECT tablename FROM pg_tables WHERE schemaname='public' ORDER BY tablename"
                ).fetchall()
                result = {}
                for (table,) in tables:
                    rows = connection.execute(
                        sql.SQL("SELECT row_to_json(t)::text FROM {} t").format(sql.Identifier("public", table))
                    ).fetchall()
                    result[table] = {"rows": len(rows), "digest": digest(sorted(row[0] for row in rows))}
        else:
            raise ValueError("Unknown read-only inventory mode")
        with (folder / output).open("x") as stream:
            json.dump(result, stream, sort_keys=True)

    if __name__ == "__main__":
        try:
            main()
        except Exception:
            print("Inventory FAILED; preserve state; raw details suppressed", file=sys.stderr)
            sys.exit(1)

Before outage, save the exact baseline and key privately using the existing BFF venv:

    & "$service/.venv/Scripts/python.exe" -c "import secrets,sys; from pathlib import Path; p=Path(sys.argv[1]); p.joinpath('hmac.key').open('xb').write(secrets.token_bytes(32))" $run
    & "$service/.venv/Scripts/python.exe" "$run/verify.py" $run provider http://127.0.0.1:18450 provider-before.json

Save wait.py in the protected directory; use this exact bounded, body-suppressing
probe for host and clone readiness. No sign-in or mail request is made.

    import json
    import sys
    import time
    import urllib.request

    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    mode, url = sys.argv[1:3]
    for attempt in range(24):
        try:
            with opener.open(url, timeout=3) as response:
                assert response.status == 200
                if mode == "issuer":
                    assert json.load(response)["issuer"] == "http://127.0.0.1:18450/auth/realms/masd-c1-live"
                elif mode == "config":
                    config = json.load(response)
                    assert config["mode"] == "oidc"
                    assert {item["id"] for item in config["actions"]} == {"google", "microsoft", "email", "register", "reset"}
                    assert all(item.get("blocker") is None for item in config["actions"])
                elif mode != "http":
                    raise ValueError("Unsupported probe")
            sys.exit(0)
        except Exception:
            if attempt < 23:
                time.sleep(5)
    print("Readiness FAILED; response suppressed", file=sys.stderr)
    sys.exit(1)

Preflight native images must already exist: no pull/build/update is authorized. The
following PowerShell functions make readiness, namespace and isolation checks concrete:

    function Read-PrivateJson([string]$file) {
        Get-Content -LiteralPath $file -Raw | ConvertFrom-Json
    }
    function Assert-PrivateEqual([string]$left,[string]$right) {
        $a = Read-PrivateJson $left | ConvertTo-Json -Depth 20 -Compress
        $b = Read-PrivateJson $right | ConvertTo-Json -Depth 20 -Compress
        if ($a -cne $b) { throw 'Private state comparison differs; preserve and diagnose' }
    }
    function Wait-Pg([string]$container) {
        $PSNativeCommandUseErrorActionPreference = $false
        for ($attempt = 0; $attempt -lt 30; $attempt++) {
            & docker exec $container pg_isready -U masd_c1_live -d masd_c1_live *> $null
            if ($LASTEXITCODE -eq 0) { return }
            Start-Sleep -Seconds 2
        }
        throw 'Rehearsal PostgreSQL readiness failed'
    }
    function Assert-Isolation([string]$prefix) {
        $network = @(docker network inspect "$prefix-net" | ConvertFrom-Json)[0]
        if (-not $network.Internal) { throw 'Noninternal rehearsal network' }
        $expected = @("$prefix-db","$prefix-provider","$prefix-bff") | Sort-Object
        $members = @($network.Containers.PSObject.Properties.Value.Name) | Sort-Object
        if (@(Compare-Object $expected $members).Count) { throw 'Unexpected network member' }
        foreach ($name in $expected) {
            $container = @(docker inspect $name | ConvertFrom-Json)[0]
            if ($container.HostConfig.Privileged -or $container.HostConfig.PidMode -eq 'host') { throw 'Unsafe namespace' }
            if ($null -ne $container.HostConfig.PortBindings -and @($container.HostConfig.PortBindings.PSObject.Properties).Count) { throw 'Published rehearsal port' }
            if ($container.HostConfig.NetworkMode -ne "$prefix-net") { throw 'Wrong network mode' }
            if (@($container.NetworkSettings.Networks.PSObject.Properties.Name).Count -ne 1) { throw 'Additional network' }
            if ($container.Config.Labels.'masd.task' -ne 'auth-maint-r1') { throw 'Wrong owner label' }
            $actual = @($container.Mounts | ForEach-Object {
                if ($_.Type -eq 'volume') { "volume:$($_.Name):$($_.Destination):$($_.RW)" }
                else { "bind:$($_.Destination):$($_.RW)" }
            }) | Sort-Object
            $wanted = if ($name -eq "$prefix-provider") {
                @("volume:$($prefix)-provider:/opt/keycloak/data:True")
            } elseif ($name -eq "$prefix-db") {
                @("volume:$($prefix)-db:/var/lib/postgresql/data:True",'bind:/private:False')
            } else {
                @('bind:/source:False','bind:/private:False','bind:/reports:True')
            }
            if (@(Compare-Object ($wanted | Sort-Object) $actual).Count) { throw 'Unexpected rehearsal mounts' }
            $expectedImage = if ($name -eq "$prefix-provider") { $laneProvider } elseif ($name -eq "$prefix-db") { $postgresId } else { $bffId }
            if ($container.Image -ne $expectedImage) { throw 'Image mismatch' }
            foreach ($mount in @($container.Mounts | Where-Object Type -eq 'bind')) {
                $wantedPath = switch ($mount.Destination) {
                    '/private' { $run }
                    '/source' { $sourceFolder }
                    '/reports' { "$run/reports" }
                    default { throw 'Unexpected bind destination' }
                }
                if ($mount.Source.Replace('\','/').TrimEnd('/') -ne $wantedPath.Replace('\','/').TrimEnd('/')) { throw 'Wrong bind source' }
            }
        }
    }
    $expectedOldProviderId = 'sha256:' + (@('528c230e','9058525a','7b3647f6','89093415','6dbcc89e','308cd031','897501ce','a9efabb7') -join '')
    if ($oldProviderId -ne $expectedOldProviderId) { throw 'Unexpected applied provider image' }
    $providerMeta = @(docker inspect $liveProvider | ConvertFrom-Json)[0]
    $databaseMeta = @(docker inspect $liveDb | ConvertFrom-Json)[0]
    foreach ($item in @($providerMeta,$databaseMeta)) {
        if ($item.Config.Labels.'com.docker.compose.project' -ne 'masd-c1-live-validation') { throw 'Wrong live project' }
    }
    if ($providerMeta.Image -ne $oldProviderId -or $databaseMeta.Image -ne $postgresId) { throw 'Live image mismatch' }
    if (@($providerMeta.Mounts | Where-Object { $_.Type -eq 'volume' -and $_.Name -eq $providerVolume -and $_.Destination -eq '/opt/keycloak/data' }).Count -ne 1) { throw 'Provider mount mismatch' }
    if (@($databaseMeta.Mounts | Where-Object { $_.Type -eq 'volume' -and $_.Name -eq $dbVolume -and $_.Destination -eq '/var/lib/postgresql/data' }).Count -ne 1) { throw 'Database mount mismatch' }
    if ($null -ne $providerMeta.HostConfig.Tmpfs -and @($providerMeta.HostConfig.Tmpfs.PSObject.Properties).Count) { throw 'Provider tmpfs rejected' }
    $nativeBefore = @(Get-CimInstance Win32_Process | Where-Object { $_.ProcessId -in @(52456,29828,39208) } | Sort-Object ProcessId | Select-Object ProcessId,ParentProcessId,CreationDate,ExecutablePath,CommandLine)
    if ($nativeBefore.Count -ne 3) { throw 'Original native process missing' }
    foreach ($process in $nativeBefore) {
        if ($process.ProcessId -in @(52456,29828) -and ($process.CommandLine -notlike '*scripts.auth_live_server*' -or $process.CommandLine -notlike '*auth-live-proposal*bff.json*')) { throw 'BFF process mismatch' }
        if ($process.ProcessId -eq 39208 -and ($process.CommandLine -notlike '*ng.js*serve*' -or $process.CommandLine -notlike '*4214*')) { throw 'Web process mismatch' }
    }
    if ((Get-NetTCPConnection -State Listen -LocalPort 18453).OwningProcess -ne 52456) { throw 'BFF listener mismatch' }
    if ((Get-NetTCPConnection -State Listen -LocalPort 4214).OwningProcess -ne 39208) { throw 'Web listener mismatch' }
    $allNames = @(docker ps -a --format '{{.Names}}')
    $allVolumes = @(docker volume ls --format '{{.Name}}')
    $allNetworks = @(docker network ls --format '{{.Name}}')
    foreach ($lane in @('old','new','rollback')) {
        $prefix = "masd-c1-maint-r1-$lane"
        if ($allNetworks -contains "$prefix-net" -or $allVolumes -contains "$prefix-provider" -or $allVolumes -contains "$prefix-db") { throw 'Existing rehearsal resources preserved' }
        foreach ($name in @("$prefix-provider","$prefix-db","$prefix-bff")) {
            if ($allNames -contains $name) { throw 'Existing rehearsal container preserved' }
        }
    }

Native-image revision checks use filtered docker image inspect above; compare each
expected ID/revision before entering the outage. Reparse-point and Git-root path
checks and owner ACL confirmation apply to every component of backupRoot, not just
the final directory. Neither command text nor a placeholder counts as a passed check.

Quiesce ALL controlled sign-in/registration/recovery/admin and application writes;
confirm no in-flight requests/background operations and no pending email delivery.
Do not discard queued mail. If quiescence cannot be established, postpone maintenance.
BFF expiry/retention can continue; no identity rebinding, enrollment or workspace writes
are allowed. The pg_dump is its own consistent transaction snapshot; natural expiry
does not establish cross-service session continuity. Do not promise browser-flow survival.

Approved cold preservation/resumption is ONE try/finally block. The original
provider volume is never restored, replaced or reimported by this maintenance.
Require no active controlled operations and zero active application DB transactions
(excluding the inspection query) before the first stop. If quiescence is uncertain,
abort before outage; do not kill transactions.

    $activeTransactions = docker exec $liveDb psql -X -U masd_c1_live -d masd_c1_live -Atqc "SELECT count(*) FROM pg_stat_activity WHERE datname=current_database() AND state='active' AND pid<>pg_backend_pid()"
    if ([int]$activeTransactions -ne 0) { throw 'Application writes not quiescent' }
    $snapshotValid = $false
    try {
        docker stop --time 30 $liveEdge
        docker stop --time 60 $liveProvider
        $stopped = @(docker inspect $liveProvider | ConvertFrom-Json)[0]
        if ($stopped.State.Running -or $stopped.State.OOMKilled -or $stopped.State.ExitCode -notin @(0,143)) { throw 'No clean provider shutdown' }
        docker run --rm --network none --user 0 --entrypoint tar --mount "type=volume,src=$providerVolume,dst=/source,readonly" --mount "type=bind,src=$run,dst=/backup" $postgresId -C /source -cpf /backup/provider.tar .
        & "$service/.venv/Scripts/python.exe" -c "import subprocess,sys; from pathlib import Path; p=Path(sys.argv[1]); f=p.joinpath('bff.dump').open('xb'); subprocess.run(['docker','exec','masd-c1-live-validation-postgres-1','pg_dump','-U','masd_c1_live','-d','masd_c1_live','-Fc'],stdout=f,stderr=subprocess.DEVNULL,check=True); f.close()" $run
        & "$service/.venv/Scripts/python.exe" -c "import sys,tarfile; from pathlib import PurePosixPath; a=tarfile.open(sys.argv[1]); m=a.getmembers(); assert all(not PurePosixPath(x.name).is_absolute() and '..' not in PurePosixPath(x.name).parts and not x.issym() and not x.islnk() and not x.isdev() for x in m); assert any(x.name.endswith('.mv.db') for x in m)" "$run/provider.tar"
        docker run --rm --network none --entrypoint pg_restore --mount "type=bind,src=$run,dst=/backup,readonly" $postgresId --list /backup/bff.dump | Out-Null
        Get-FileHash -Algorithm SHA256 -LiteralPath "$run/provider.tar","$run/bff.dump","$run/source-old.tar","$run/source-new.tar" | Export-Csv -LiteralPath "$run/checksums.csv" -NoTypeInformation
        $snapshotValid = $true
    } finally {
        try {
            docker start $liveProvider
            docker start $liveEdge
            & "$service/.venv/Scripts/python.exe" "$run/wait.py" issuer http://127.0.0.1:18450/auth/realms/masd-c1-live/.well-known/openid-configuration
            & "$service/.venv/Scripts/python.exe" "$run/wait.py" http http://127.0.0.1:18453/api/v1/ready
            & "$service/.venv/Scripts/python.exe" "$run/wait.py" http http://127.0.0.1:4214/signin
            & "$service/.venv/Scripts/python.exe" "$run/wait.py" config http://127.0.0.1:4214/api/v1/auth/config
            & "$service/.venv/Scripts/python.exe" "$run/verify.py" $run provider http://127.0.0.1:18450 provider-resumed.json
            Assert-PrivateEqual "$run/provider-before.json" "$run/provider-resumed.json"
            $nativeAfter = @(Get-CimInstance Win32_Process | Where-Object { $_.ProcessId -in @(52456,29828,39208) } | Sort-Object ProcessId | Select-Object ProcessId,ParentProcessId,CreationDate,ExecutablePath,CommandLine)
            if (($nativeBefore | ConvertTo-Json -Compress) -cne ($nativeAfter | ConvertTo-Json -Compress)) { throw 'Original native process changed; emergency decision required' }
            $providerAfter = @(docker inspect $liveProvider | ConvertFrom-Json)[0]
            if ($providerAfter.Image -ne $oldProviderId) { throw 'Original provider image changed' }
            if (($providerMeta.Mounts | ConvertTo-Json -Depth 8 -Compress) -cne ($providerAfter.Mounts | ConvertTo-Json -Depth 8 -Compress)) { throw 'Original provider mounts changed' }
        } catch {
            docker stop --time 30 $liveEdge
            throw 'Original service resumption BLOCKED; preserve provider/BFF/data; no retry/reset'
        }
    }
    if (-not $snapshotValid) { throw 'Partial backup INVALID; no rehearsal' }

This finally path runs on snapshot validation failure too. Do not close the shell
while an original service awaits resumption. Reject forced kill/unclean backup; start
the same provider for diagnosis without claiming that a valid snapshot exists. On
failed readiness/identity comparison close only the edge; preserve the original
provider and database, with no reset/import/recreate/automatic retries. If BFF vanished,
leave edge closed and use only the explicitly authorized emergency route below, or
report BLOCKED. Do not stop the original BFF to force that fallback. All partial
files remain INVALID and are never overwritten or used for rehearsal.

Save the next block as rehearsal-start.py in the protected directory. This is a
clone-only startup adapter, not a live implementation/config change or live launcher.
It retains development ownership guards, uses already-restored schema and applies
no migration. The two source snapshots have identical launcher/dependency/migration
bytes; only the accepted P1 application delta differs. No guard is disabled.

    import json
    from pathlib import Path
    import uvicorn
    from pydantic import SecretStr
    from sqlalchemy import URL
    from scripts.auth_live_server import live_settings
    from project_service.main import create_app

    profile = json.loads(Path("/private/bff.json").read_text())
    config = live_settings(profile).model_copy(update={
        "database_url": SecretStr(URL.create(
            "postgresql+psycopg", username="masd_c1_live",
            password=profile["database_password"], host="db", port=5432,
            database="masd_c1_live",
        ).render_as_string(hide_password=False)),
        "oidc_backchannel_url": "http://provider:8080/auth/realms/masd-c1-live",
    })
    uvicorn.run(create_app(config), host="0.0.0.0", port=8000, access_log=False, log_level="critical")

Prepare clone-only PostgreSQL environment file without exposing the password:

    & "$service/.venv/Scripts/python.exe" -c "import json,sys; from pathlib import Path; p=Path(sys.argv[1]); v=json.loads(p.joinpath('bff.json').read_text())['database_password']; assert '\n' not in v and '\r' not in v; p.joinpath('postgres.env').open('x').write('POSTGRES_USER=masd_c1_live\nPOSTGRES_DB=masd_c1_live\nPOSTGRES_PASSWORD='+v+'\n')" $run

Exact per-lane restore/start commands; run old, then new, then rollback, separately.
The rollback lane restores the ORIGINAL archives afresh, not new-lane modified volumes.
Set lane to old/new/rollback; provider image/source selection below is fixed:

    try {
    foreach ($lane in @('old','new','rollback')) {
        $prefix = "masd-c1-maint-r1-$lane"
        $laneProvider = if ($lane -eq 'new') { $providerId } else { $oldProviderId }
        $sourceFolder = if ($lane -eq 'new') { "$run/source-new" } else { "$run/source-old" }
        docker network create --internal --label masd.task=auth-maint-r1 "$prefix-net"
        docker volume create --label masd.task=auth-maint-r1 "$prefix-provider"
        docker volume create --label masd.task=auth-maint-r1 "$prefix-db"
        docker run --rm --network none --user 0 --entrypoint sh --mount "type=volume,src=$prefix-provider,dst=/target" --mount "type=bind,src=$run,dst=/backup,readonly" $postgresId -c 'test -z "$(ls -A /target)" && tar -xpf /backup/provider.tar -C /target'
        docker run --rm --network none --user 0 --entrypoint tar --mount "type=volume,src=$prefix-provider,dst=/target,readonly" --mount "type=bind,src=$run,dst=/backup,readonly" $postgresId -C /target -df /backup/provider.tar
        docker run -d --name "$prefix-db" --network "$prefix-net" --network-alias db --label masd.task=auth-maint-r1 --env-file "$run/postgres.env" --mount "type=volume,src=$prefix-db,dst=/var/lib/postgresql/data" --mount "type=bind,src=$run,dst=/private,readonly" $postgresId
        # Wait at most 60 seconds for pg_isready, then restore once, error on any failure.
        Wait-Pg "$prefix-db"
        docker exec "$prefix-db" pg_restore --exit-on-error --no-owner -U masd_c1_live -d masd_c1_live /private/bff.dump
        docker run -d --name "$prefix-provider" --network "$prefix-net" --network-alias provider --label masd.task=auth-maint-r1 --mount "type=volume,src=$prefix-provider,dst=/opt/keycloak/data" $laneProvider start-dev --http-relative-path=/auth --hostname=http://127.0.0.1:18450/auth --log-level=error
        docker run -d --name "$prefix-bff" --network "$prefix-net" --label masd.task=auth-maint-r1 --mount "type=bind,src=$sourceFolder,dst=/source,readonly" --mount "type=bind,src=$run,dst=/private,readonly" --mount "type=bind,src=$run/reports,dst=/reports" --workdir /source --env PYTHONPATH=/source --entrypoint python $bffId -c 'import time; time.sleep(14400)'
        Assert-Isolation $prefix
        docker exec "$prefix-bff" python /private/verify.py /private db db "/reports/$lane-db-before.json"
        docker exec "$prefix-bff" python /private/wait.py issuer http://provider:8080/auth/realms/masd-c1-live/.well-known/openid-configuration
        docker exec "$prefix-bff" python /private/verify.py /private provider http://provider:8080 "/reports/$lane-provider.json"
        docker exec -d "$prefix-bff" sh -c 'exec python /private/rehearsal-start.py >/dev/null 2>&1'
        # Bounded GET readiness and public config from localhost:8000 INSIDE this BFF.
        docker exec "$prefix-bff" python /private/wait.py http http://127.0.0.1:8000/api/v1/ready
        docker exec "$prefix-bff" python /private/wait.py config http://127.0.0.1:8000/api/v1/auth/config
        docker exec "$prefix-bff" python /private/verify.py /private db db "/reports/$lane-db-after.json"
        Assert-PrivateEqual "$run/provider-before.json" "$run/reports/$lane-provider.json"
        if ($lane -ne 'old') {
            Assert-PrivateEqual "$run/reports/old-db-before.json" "$run/reports/$lane-db-before.json"
        }
        Assert-PrivateEqual "$run/reports/$lane-db-before.json" "$run/reports/$lane-db-after.json"
        docker stop --time 30 "$prefix-bff" "$prefix-provider" "$prefix-db"
    }
    } finally {
        $PSNativeCommandUseErrorActionPreference = $false
        foreach ($lane in @('old','new','rollback')) {
            $prefix = "masd-c1-maint-r1-$lane"
            foreach ($name in @("$prefix-bff","$prefix-provider","$prefix-db")) {
                if (@(docker ps -a --format '{{.Names}}') -notcontains $name) { continue }
                $object = @(docker inspect $name | ConvertFrom-Json)[0]
                if ($object.Config.Labels.'masd.task' -ne 'auth-maint-r1') { throw 'Foreign container preserved' }
                & docker stop --time 30 $name *> $null
                if ($LASTEXITCODE -ne 0) { throw 'Rehearsal stop failed; report exact named resource' }
            }
        }
        $PSNativeCommandUseErrorActionPreference = $true
    }

Any native failure/comparison mismatch terminates the loop; finally stops only
already-created, correctly labelled rehearsal containers and retains volumes,
networks, backups and reports. No later lane runs after failure. Do not print private
JSON, loosen equality, or rerun unchanged failures. Startup expiry/recovery differences
remain BLOCKED until their specific cause is established.

A provider boot may take time; bounded polling replaces the one-shot readiness lines
above, never the restore or snapshot commands. Do not retry a failed pg_restore.
Native failures must break the loop and stop only the started containers in that lane,
preserving files/volumes for diagnosis. No logs/inspect environment/HTTP bodies are
published. If a lane fails, do not proceed to later lanes unchanged.

Isolation assertions, required per lane before any inventory/startup:
docker network inspect must show Internal=true and exactly the three named containers;
each container has only that network, HostConfig.NetworkMode is that network, no
PortBindings, no privileged mode, and no host PID namespace. Inspect filtered mounts:
provider has only that lane's provider volume; database has only its lane DB volume
plus read-only protected directory; BFF has only source/private input mounts read-only and the reports directory writable. No live/retained volume or Docker socket. Verify exact
image IDs and archive source SHA selection. An internal network is the egress control;
do not probe external provider/SMTP endpoints, publish ports or attach another network.

Pass requires: tar compare exit=0 before every provider start; all three restored
database BEFORE inventories identical including alembic_version and every table;
all provider stable digests equal the pre-maintenance baseline; old/new/rollback
readiness/public-action shape passes; every DB AFTER inventory preserves all ownership/
binding/workspace/credential data. BFF startup legitimately purges expired human_sessions
and can recover stale operations: list table-level differences privately, classify only
proven expiry with timestamps as expected, and leave any other mutation BLOCKED instead
of waiving it. Session continuity is NOT proven by metadata or readiness; record the
observed expiry/loss/unknown distinction. No password login, token reuse, email or external
provider test occurs in this authorization. Existing accepted functional evidence remains
reused. This rehearsal proves only snapshot/startup/rollback mechanics for these copies.

Emergency BFF resumption ONLY if the original process unexpectedly exits and the
approval explicitly supplies startup provenance or accepts the documented pre-P1
candidate for emergency rollback. Resolve the approved source archive/path, verify
the live database revision equals its migration head and its dependency lock matches
the existing venv; no database restore, migration or identity mutation is authorized.
The selected existing launcher invokes Alembic, so any revision mismatch blocks restart
rather than allowing an upgrade. Ensure no surviving listener/duplicate process first.

    $resumeSource = "$run/source-old"  # only for explicit pre-P1 emergency acceptance
    if (Get-NetTCPConnection -State Listen -LocalPort 18453 -ErrorAction SilentlyContinue) { throw 'Existing listener preserved' }
    if ((Get-FileHash -LiteralPath "$service/uv.lock").Hash -ne (Get-FileHash -LiteralPath "$resumeSource/uv.lock").Hash) { throw 'Emergency dependencies differ' }
    $databaseRevision = docker exec $liveDb psql -X -U masd_c1_live -d masd_c1_live -Atqc 'SELECT version_num FROM alembic_version'
    Push-Location -LiteralPath $resumeSource
    try { $sourceRevision = & "$service/.venv/Scripts/python.exe" -m alembic heads } finally { Pop-Location }
    if (@($sourceRevision).Count -ne 1 -or ($sourceRevision -split ' ')[0] -ne $databaseRevision) { throw 'No migration authorized' }
    $resumedPid = & "$service/.venv/Scripts/python.exe" -c "import subprocess,sys; child=subprocess.Popen([sys.executable,'-m','scripts.auth_live_server',sys.argv[2]],cwd=sys.argv[1],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,creationflags=subprocess.CREATE_NO_WINDOW); print(child.pid)" $resumeSource "$private/bff.json"
    Set-Content -LiteralPath "$private/bff.pid" -Value $resumedPid
    # Verify listener child/parent, command line/source SHA and readiness before reopening edge.

No raw emergency stdout/stderr is retained. Startup receipt contains only PID/source
and creation time, not credentials or action URLs.
Do not change source or
dependencies in the live worktree to manufacture provenance. If supplied startup
provenance points elsewhere, archive that exact source and substitute it explicitly
in the approval; the pre-P1 choice is not implied by the placeholder. If neither
route is approved, report the outage and preserve state; no BFF restart.

Maintenance completion: confirm original live provider image/mount, edge, Web and
BFF process continuity (or explicitly recorded emergency source), public health/config
and private stable-identity equality; hash backups and leave them under owner custody.
Stop all nine rehearsal containers, retain their six volumes/three networks and all
private reports; no pruning/deletion. Publish only pass/fail/blocked, versions/counts,
outage timing and session limits to this existing checkpoint. A failed rehearsal never
authorizes a live update. Corrected live deployment, retained ENV-AUTH-01 recovery,
external tests/emails and merges remain separate approvals.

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
in existing owning evidence files when supplied; no new manual/browser observation was supplied here.

Publication validation: mandatory central `uv run --frozen python -m scripts.check`
PASS (46 tests; governance/lint/format/types, scan zero, dependency audit clean).
Initial restricted attempts failed on cache/test-temp access; the same full command
passed with the required filesystem/network access. `git diff --check` PASS.
Maintenance R1 command blocks passed static Python/PowerShell AST parsing only;
none were executed. Final central publication checks PASS: 46 tests, zero scan
findings, clean audit. The digest-only documentation scan findings were corrected
using the existing chunked representation, without changing scanner rules.
No unchanged repository suites or browser suites were rerun. Final successor SHA/CI
belongs only in the stable PR checkpoint, avoiding a self-referential commit loop.
