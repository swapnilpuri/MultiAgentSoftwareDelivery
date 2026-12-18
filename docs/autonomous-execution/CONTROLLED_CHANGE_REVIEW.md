# Controlled-change engineering review

Scope: unpublished Source0.53/Web/Contracts/Infrastructure successors of
cc514f87,72b29073,809edb31,dfcdf051. This is engineering review, not formal
independent acceptance. Historical baseline, original evidence and quarantine
remain unchanged.

## Verified before integrated proof

Source focused SQLite/exporter60 and PostgreSQL44 passed. Web634 Angular plus41
Python/build/static/security/audits passed. Contracts159/full55 documents passed;
Infrastructure113/one retained skip/27 typed/full gate passed. Parent exact-head
CI remains separately verified and does not qualify these unpublished changes.

## Review findings to resolve before publication

1. `change_gate.py` initially orders approved changes by proposal creation time.
   Overlapping proposals approved in reverse order can incorrectly prefer the
   earlier human decision. The latest explicit approval must control overlapping
   replacement criteria. Add a real Source regression with reversed approvals.
2. The shared-category early exit can skip earlier approved exact task criteria
   when a later budget-only change is approved. Shared changes do not silently
   supersede unfulfilled human decisions. Preserve accumulated constraints and
   test that changing policy alone cannot bypass reviewed task criteria.
3. `DesignChangePanel` initially resets state on every grant input-object refresh,
   even if owner/tenant/project/grant/binding are unchanged. Its approval output
   refreshes authority, so preserved review/recovery history may disappear.
   Compare stable scope identity before resetting; retain all foreign-scope fences.
   Reproduce through a refreshed revoked grant and actual browser proof.

Source full gate14614 was intentionally stopped after these findings; no completed
full-gate claim. Both real PostgreSQL ordering regressions failed before correction,
then four new-authority/ordering checks passed in33.26s. Corrected gate uses approval
time and retains accumulated exact criteria across shared changes.

Actual78901 FAILED the expected UI decision-retention assertion after successful
commit/reload GET recovery. Owned cleanup complete, fixture
TEMP/masd-v106-delivery-2m5qcu7i retained; original failure-observation.json SHA256
e8f57aa86e195ed1db3563dd9f23f55c3af03b8a9e6bac306fb4d70ac1b6384a.
No final material-change browser acceptance. New revoked-grant refresh test
reproduced the disappearing selection; stable-scope comparison corrected it.
19 combined Web component checks passed. Corrected full/actual qualification next.

## Remaining scope

Named-case successor proof50594 also PASSED: Infrastructure/artifacts/
v106-delivery-runtime-f677e19bff70.json SHA256
ebe0d7cff7d03e8169037ce02563831d632abee9356c0c30f60e909fa33c6f72,
fixturefsxxzc5b. Current and historical individual observations survive owning
replacements; material approval removes current credit without deleting raw evidence.
This confirms custody and invalidation, not integrated artifact carry-forward.

### Artifact integration implementation boundary

The current private coding candidate and independent snapshot verifier require a
direct parent equal to the granted repository baseline. Each task artifact is
therefore an individually qualified candidate; unrelated successful tasks are not
automatically one assembled application. Preserve that existing verification rule
for legacy profiles rather than silently treating a different parent/tree as current.

An additive integration candidate must identify its exact approved base and every
input task/correction/coding profile/candidate/independent receipt. Obtain artifact
bytes through the existing operator-owned registration boundary, rehash all objects
and refuse symlinks, external Git configuration, overlapping/conflicting paths,
untracked files, stale/foreign evidence and changed scope. Requests/models cannot
choose host paths or supply their own acceptance verdicts. Original candidates,
branches, receipts and journals remain immutable.

Carry-forward requires current approved changed scope and an explicit evidence
disposition; retain_for_review is insufficient. The assembled bytes require fresh
independent checks against the exact integrated candidate. Individual task passes
cannot be copied as an integrated verification verdict. Tool reservation, expiry,
revocation, uncertainty and original cumulative budgets remain enforced. Any new
authorization must be separately bound to the new approved scope; do not renew or
reuse the revoked original grant or reset exhausted corrections. Assembly remains
private local engineering, with no protected merge, remote publication, release or
deployment implied. Qualify conflicts, tampering, restart/no replay and failed full
application checks before any integration completion credit.

Corrected actual19379 PASSED. Report Infrastructure/artifacts/
v106-delivery-runtime-df7de1dd2547.json SHA256
7d267433d61f665323907ae7f1daf1d927fb0c6724d82469caa5733a5745d379,
fixture TEMP/masd-v106-delivery-k2pp4sft. Exact lost-response GET recovery and
same immutable approved decision survived owned Source restart; unchanged
authority reissue denied. Original/tool journals/13 receipts/one grant retained,
actual partial history replay passed. Six runtime-file fingerprints matched.
Corrected Web full635/41/build/security/audits passed. Original Source full14840
then completed940/two retained skips/149 typed/security/audit. Current canonical
Source0.54 adds42 focused checks/152 typed and passed exact actual90245 after
reconciliation; see QUALITY_EVIDENCE_REVIEW.md. Its own full exact-head CI remains
pending. No complete product or integrated artifact reuse credit.

Preserved evidence is explicitly review metadata. Integrated artifact assembly,
selective carry-forward qualification, broader intervention classes, QA Studio,
consolidated acceptance/release and historical obligations remain open. No package
completion credit, new design authority, protected merge or deployment follows.

## Next executable integration slice

FPA-REQ-025/026/029/034 and the existing dependency roadmap require an assembled
candidate, beyond the individual task receipts already qualified. The next bounded
implementation will use an opt-in coding profile to consume Source-resolved verified
dependency artifacts within the same current grant. Existing profile hashes, legacy
instructions and direct-parent baseline verification must retain their meaning.

Source must resolve the approved task dependency set and exact coding attempt,
candidate, event/outcome hashes, coding/verifier profiles and independent receipt.
The application request cannot supply arbitrary artifact paths or select evidence
outside that set. The worker rehashes operator-registered private artifact bytes,
refuses overlapping/conflicting paths and records the complete input set before
assembly. Its original reserved calls, changed-byte ceiling, expiry and revocation
remain controlling; assembly consumes a reserved operation and cannot replay an
uncertain journal. The resulting single candidate still has the granted baseline
as direct parent. Original candidates and receipts remain untouched.

Fresh independent checks must target the assembled bytes and the bound input set;
individual dependency passes cannot supply an integrated verdict. A full-application
recipe is separate from earlier task recipes. Qualify conflicting changes, changed
private bytes/configuration, untracked payloads, missing/foreign/stale receipts,
withdrawn authority, budget ceilings and restart/no replay with actual native Git
and isolated QA. First establish assembly under one current grant. Cross-revision
carry-forward then additionally requires the approved material-change disposition,
new scope and fresh authority described above; retain_for_review is insufficient.
This records implementation sequencing, with no acceptance or completed integration
credit and no new architecture, service, repository or protected action.
